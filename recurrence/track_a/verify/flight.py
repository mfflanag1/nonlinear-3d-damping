"""Cartesian Lane--Emden flights versus a separate one-turn azimuthal solve."""
from lane_emden import Star,np,pi,quad
from scipy.integrate import solve_ivp
from numpy.polynomial import polynomial as poly
def orbit(star,frac):
    R=star.R
    y,w=quad(0,1,180)
    T0=4*R*np.dot(w,y/np.sqrt(2*star.y(R*(1-y*y))))
    L=frac*np.sqrt(star.mass*R)
    vt=2*L/R
    vr=np.sqrt(2*star.y(R/2)-vt*vt)
    # Cartesian plane with the radial case continued through x=0
    def force(t,z):
        r=np.hypot(z[0],z[1])
        a=star.yp(r)/r if r>1.e-6 else -1/3
        return np.r_[z[2:],a*z[:2]]
    def outgoing(t,z):return z[0]**2+z[1]**2-(R/2)**2
    outgoing.direction=1
    sol=solve_ivp(force,(0,6.45*T0),[R*.5,0.,vr,vt],events=outgoing,method='DOP853',
                  rtol=3e-12,atol=8e-14,max_step=T0/130,dense_output=True)
    assert sol.success
    ev=sol.t_events[0]
    T=ev[1]
    section=sol.sol(T)[:2]
    delta=np.arctan2(section[1],section[0])
    c=np.cos(delta)
    drift=max(abs(ev[:7]/T-np.arange(7)))
    assert drift<2.e-7
    p=np.array([-1.,1.])
    for m in (1,2):
        p=poly.polymul(p,[1.,-2*np.cos(m*delta),1.])
    # Integrate a compact interior bump times several real harmonics.
    # Dense composites allow an independent refinement check.
    def integrals(n,shift):
        u,w=quad(0,1,n)
        z=((np.arange(96)[:,None]+u)/96+shift).ravel()
        weight=np.tile(w/96,96)*T
        t=T*(z[None,:]+np.arange(5)[:,None])
        x,y=sol.sol(t.ravel())[:2].reshape((2,)+t.shape)
        rad=np.hypot(x,y)
        a=(rad/R-.947)/.047
        gate=np.exp(4.-1./np.maximum(a*(1-a),1.e-6))
        unit=(x+1j*y)/rad
        terms=np.array([.23*unit**-2,(.45+.1j)/unit,0*unit+.12,
                        (.45-.1j)*unit,.23*unit**2])*gate[None,:,:]
        values=terms.sum(axis=0).real
        omega=np.arange(1.,4)*pi/(4*T0)
        wt=np.exp(1j*omega[:,None,None]*(t[None,:,:]-shift*T))*weight
        out=np.cumsum(np.sum(wt*values,axis=-1),axis=-1)
        w0=np.exp(-1j*omega*T)
        den=poly.polyval(w0,p)
        gains=[]
        for i,k in enumerate(omega):
            # Independent single-return boundary conditions for all five modes
            co=terms[:,0,:]@wt[i,0,:]
            single=np.sum(co/(np.exp(1j*(k*T+np.arange(-2,3)*delta))-1.))
            many=-np.dot(out[i],p[1:]*w0[i]**np.arange(1,6))/den[i]
            dropped=out[i,0]/(np.exp(1j*k*T)-1.)
            gains.append([many,single,dropped])
        resonant=abs(np.sum(gate[0]*np.exp(2j*pi*t[0]/T0)*weight))/np.dot(gate[0],weight)
        return np.array(gains)/T, resonant, np.min(abs(den))
    g,res,den=integrals(16,0.)
    finer,_,_=integrals(30,0.)
    moved,_,_=integrals(27,.31)
    sols=np.vstack([finer,moved])
    err=max(abs(sols[:,0]-sols[:,1]))
    wrong=max(abs(sols[:,2]-sols[:,1]))
    refine=np.max(abs(g-finer))
    assert err<3.e-7 and refine<5.e-6 and wrong>.01 and den>.01
    if frac==0.:
        assert res>.6 and abs(c+1)<1.e-12 and abs(T/T0-1)<1.e-8
    print(f'k={star.k:g} jhat={frac:g} cos={c:+.7f} T/T0={T/T0:.8f}',
          f'min_den={den:.4f} solve_error={err:.2e} refine={refine:.2e} dropped={wrong:.3g}',
          f'resonant={res:.4f}' if frac==0. else '')
if __name__=='__main__':
    for k in (1.05,1.5,2.8,3.25):
        s=Star(k)
        for j in (0.,.001,.045):
            orbit(s,j)
    print('PASS Cartesian returns and angular solve. Dropping the rotation and the radial resonance fail.')
