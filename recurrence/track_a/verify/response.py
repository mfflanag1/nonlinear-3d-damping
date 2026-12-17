"""A time-domain adjoint check versus Floquet coefficients on true stellar flights.
Checks the orbital contributions. Does not bound the full operator inverse.
"""
from lane_emden import Star,np,pi,quad
from scipy.integrate import solve_ivp
if not __debug__:raise RuntimeError("enable checks")
def run(star,ratio):
    x=min(1.,.22*star.R)
    vt=ratio*np.sqrt(2*star.y(x))
    vr=.35*np.sqrt(2*star.y(x))
    def val(z):
        x,y,a,b=z[:4]
        rad=x*x+y*y
        v=x*a+y*b
        h=(x+1j*y)*np.exp(-rad/9)
        dh=(a+1j*b)*np.exp(-rad/9)-2*v*h/9
        r=np.exp(-rad/7)
        return np.array([h,h.conjugate(),r]),np.array([dh,dh.conjugate(),-2*v*r/7])
    def field(t,z):
        x,y,a,b=z[:4]
        r=np.hypot(x,y)
        f=star.yp(r)/r
        return np.array([a,b,f*x,f*y])
    def crossing(t,z):return np.linalg.norm(z[:2])-x
    crossing.terminal=2
    crossing.direction=1
    z0=np.array([x,0.,vr,vt])
    sol=solve_ivp(field,(0,120.),z0,events=crossing,rtol=5e-13,atol=1e-14,
                  method='DOP853',dense_output=True,max_step=.055)
    assert sol.status==1
    T=sol.t[-1]
    final=sol.y[:,-1]
    delta=np.arctan2(final[1],final[0])
    modes=np.array([delta,-delta,0.])
    omega=.48*abs(delta)/T
    assert omega>1.e-5
    # Direct real-time inhomogeneous transport and its angular boundary condition
    def source(t,z):
        h=np.exp(1j*omega*t)*val(z)[0]
        return np.r_[field(t,z),h.real,h.imag]
    rhs=solve_ivp(source,(0,T),np.r_[z0,np.zeros(6)],rtol=5.e-13,atol=1.e-14,
                  method='DOP853',dense_output=True,max_step=.045)
    assert rhs.success
    def prim(t):
        a=rhs.sol(t)
        return a[4:7]+1j*a[7:10]
    H0=prim(T)/(np.exp(1j*(omega*T+modes))-1)
    bad=prim(T)/(np.exp(1j*omega*T)-1)
    t,w=quad(0,T,184)
    h,dh=val(rhs.sol(t))
    def pair(start):
        H=(prim(t)+start[:,None])*np.exp(-1j*omega*t)
        return -(np.conj(dh)*H)@w/T,(np.conj(h)*(h-1j*omega*H))@w/T
    adj,force=pair(H0)
    # Independent orbit with different integration state and sample locations
    n=2048
    y=np.arange(n)/n
    g=val(sol.sol(y*T))[0]
    hat=np.fft.fft(g*np.exp(-1j*modes[:,None]*y),axis=-1)/n
    freq=(np.fft.fftfreq(n)*n*2*pi+modes[:,None])/T
    target=np.sum(abs(hat)**2*freq/(freq+omega),axis=1)
    err=max(abs(target-adj).max(),abs(target-force).max())
    wrong=abs(pair(bad)[0]-target).max()
    mean=abs(hat[2,0])**2
    gain=(target[:2].sum()/np.sum(abs(hat[:2])**2)-1)
    assert err<2.e-8 and wrong>1.e-3 and mean>1.e-3 and gain>.003
    assert np.min(abs(adj+target))>1.e-4
    print(f'k={star.k:g} vt={ratio:g} orbit_gain={gain:.5f} adjoint_err={err:.2e}',
          f'wrong_boundary={wrong:.5f} radial_mean_sq={mean:.5f}')
if __name__=='__main__':
    for k in (1.05,1.5,2.8,3.25):
        star=Star(k)
        for w in (.15,.53):
            run(star,w)
    print('PASS direct transport, velocity pairing and shifted angular spectra. Wrong sign and dropped rotation fail.')
