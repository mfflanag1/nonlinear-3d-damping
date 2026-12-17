"""Physical-time characteristic integration and free restarts on Lane-Emden ovals.

Use an imposed radial forcing. No calculation here models its self-consistency.
The free work estimates are tested against the change in stellar energy, and
the angular error against an independent period and two-turn inversion.
"""
import numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.interpolate import CubicSpline,RectBivariateSpline
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from orb import Model,torus

pi=np.pi
def check(k):
    M=Model(k,.008)
    ini=.135
    E0,omega,oe,xx,rr,wb,V=torus(M,ini,1.44,2048)
    j=2*E0*ini-M.B(ini)
    # Tabulate the free orbit for a continuum of energies at this j.
    # Quadrature in eccentric anomaly avoids the square-root turns.
    base=np.linspace(0,pi,2049)
    grid=np.linspace(E0-.039,E0+.039,43)
    lookup=np.linspace(0,pi,1025)
    def sheet(e):
        eq=lambda y:2*e*y-M.B(y)-j
        a=brentq(eq,.015,.43,xtol=1.e-14)
        c=brentq(eq,.43,3.,xtol=1.e-14)
        r2=a+(c-a)*np.sin(base/2)**2
        y=r2[1:-1]
        f=np.sqrt((c-y)*(y-a)/eq(y))
        v=np.r_[(4*f[0]-f[1])/3,f,(4*f[-1]-f[-2])/3]
        t=.5*cumulative_simpson(v,x=base,initial=0)
        x=pi/t[-1]
        return x,CubicSpline(x*t,np.sqrt(r2))(lookup),a,c,CubicSpline(base,x*t)(lookup)
    collection=[sheet(e) for e in grid]
    X,R,A,C,Q=[np.array(v) for v in zip(*collection)]
    om=CubicSpline(grid,X)
    rtab=RectBivariateSpline(grid,lookup,R)
    ang=RectBivariateSpline(grid,lookup,Q)
    turns=CubicSpline(grid,np.stack((A,C),axis=1))
    assert abs(om(E0)/omega-1)<1.e-7 and abs(om(E0,1)/oe-1)<1.e-5
    def oval(e,theta):
        u=(theta+pi)%(2*pi)-pi
        r=rtab.ev(e,np.abs(u))
        w=rtab.ev(e,np.abs(u),dy=1)*np.sign(u)*om(e)
        return r,w
    def inverse(r,w):
        e=.5*(w*w+(M.B(r*r)+j)/(r*r))
        assert np.all((e>grid.min())&(e<grid.max()))
        a,c=np.moveaxis(turns(e),-1,0)
        y=np.arccos(np.clip((a+c-2*r*r)/(c-a),-1,1))
        return e,np.sign(w)*ang.ev(e,y)
    # Many angles, different energies. Nonzero angular momentum throughout.
    n=36
    th=2*pi*(np.arange(n)+.175)/n
    e=E0+.012*np.cos(5*th)
    r0,w0=oval(e,th)
    T=48.
    def field(t,r,b):
        return b*(.7*np.sin(omega*t+.37)+.3*np.cos(2.04*omega*t))*(r-.13*r**3)
    def trajectory(b):
        # Cartesian radial acceleration from the stellar mass interpolant.
        def rhs(t,z):
            r,w=z.reshape(2,n)
            grav=M.B(r*r)/r**3-M.P(r*r)/r
            return np.r_[w,j/r**3+grav+field(t,r,b)]
        ans=solve_ivp(rhs,(0,T),np.r_[r0,w0],method="DOP853",rtol=1.e-11,
                      atol=4.e-13,dense_output=True,max_step=.12)
        assert ans.success
        return ans.sol
    def restart(b,sol,num,frozen=False):
        h=T/num
        # Use a fresh unperturbed oval at every true endpoint.
        r,w=sol(np.arange(num)*h).reshape(2,n,num)
        E,theta=inverse(r,w)
        if frozen: E,theta=e[:,None]+0*r,th[:,None]+np.arange(num)*h*om(e)[:,None]
        u,v=leggauss(max(18,round(6*h)))
        tau=.5*h*(1+u)
        t=np.arange(num)[:,None]*h+tau
        rf,wf=oval(E[:,:,None],theta[:,:,None]+tau*om(E)[:,:,None])
        work=wf*field(t,rf,b)*(.5*h*v)
        return work.sum((1,2)),(om(E,1)[:,:,None]*(T-t)*work).sum((1,2))
    def rms(x):
        return np.mean(x*x)**.5
    b=.00078
    sol=trajectory(b)
    e1,t1=inverse(*sol(T).reshape(2,n))
    e00,_=inverse(r0,w0)
    truth=e1-e00
    approx=[restart(b,sol,q)[0] for q in [1,2,8,32,128]]
    wrong=restart(b,sol,128,True)[0]
    err=np.array([rms(x-truth)/rms(truth) for x in approx])
    control=rms(wrong-truth)/rms(truth)
    # Independently read angular change and integrated work from the true path.
    time=np.linspace(0,T,2049)
    rt,wt=sol(time).reshape(2,n,len(time))
    Et,thetat=inverse(rt,wt)
    rate=wt*field(time,rt,b)
    work=cumulative_simpson(rate,x=time,axis=-1)[:,-1]
    direct=cumulative_simpson((T-time)*om(Et,1)*rate,x=time,axis=-1)[:,-1]
    freq=cumulative_simpson(om(Et)-om(e00)[:,None],x=time,axis=-1)[:,-1]
    moment=restart(b,sol,128)[1]
    new=rms(direct-freq)/rms(freq)
    omit=rms(T*om(E0,1)*truth-freq)/rms(freq)
    print(f"k={k:.2f} errors="+" ".join(f"{x:.4g}" for x in err)
          +f" frozen={control:.4g} energy={rms(truth-work):.3g} angle={new:.3g} "
          f"restart_angle={rms(moment-freq)/rms(freq):.3g} wrong_lag={omit:.3g}")
    assert err[-1]<.01 and err[0]>20*err[-1] and control>.018
    assert rms(truth-work)<5.e-8 and new<.0001 and omit>.3
    assert rms(moment-freq)/rms(freq)<.02
for k in (1.16,2.25,3.32):
    check(k)
print("PASS work on perturbed stellar ovals, true midpoint restarts and the time-weighted frequency change")

