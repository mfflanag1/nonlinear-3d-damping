"""Check time-averaged core filling in a prescribed nonstatic well.
The sample has an empty center at launch. Crossings are located by
integrating in Cartesian coordinates, without an effective 1/r^3 force.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre
from scattering import star

def passages(k):
    U,f=star(k)
    gp,gw=roots_legendre(4)
    ga,gb=roots_legendre(6)
    # Distinct points of a filled radial rectangle, all with inward speeds.
    R=.54+.06*gp
    W=-.32+.04*gp
    weights=gw[:,None,None]*gw[None,:,None]*gb[None,None,:]/8
    radii=np.array([.04,.02,.01,.005])
    ell=.04*(ga[None,:]+1)/2*radii[:,None]**2
    ell=np.vstack([ell,.06*(ga+1)/2+.003])
    r,w,l=np.broadcast_arrays(R[:,None,None,None],W[None,:,None,None],ell)
    shape=r.shape
    n=r.size
    initial=np.array([r,0*r,w,np.sqrt(l)/r]).reshape(4*n)
    def rhs(t,z):
        x,y,u,v=z.reshape(4,n)
        p=f(np.hypot(x,y))*(1+.012*np.cos(1.7*t))
        return np.concatenate([u,v,-p*x,-p*y])
    tr=solve_ivp(rhs,(0,2.),initial,dense_output=True,method="DOP853",
                 max_step=.025,rtol=3.e-12,atol=1.e-13)
    assert tr.success
    def rad2(t):
        x,y,_,_=tr.sol(t).reshape(4,*shape)
        return x*x+y*y
    assert rad2(.32).min()>.04
    assert np.max(U(r)+.5*(w*w+l/r**2))<1
    # Find closest approach and integrate exact residence between crossings
    # using the dense ODE interpolant for each launch.
    points=np.arange(0,2,.005)
    height=np.stack([rad2(t) for t in points])
    assert height[:,:,:,-1].min()>.04**2
    iz=height.argmin(0)
    ratios=[]
    for j,h in enumerate(radii):
        tau=[]
        for i1,i2,i3 in np.ndindex(4,4,6):
            c=(i1,i2,j,i3)
            def eq(t):
                return rad2(t)[c]-h*h
            t0=points[iz[c]]
            assert eq(t0)<0 and eq(0)>0 and eq(2)>0
            t1=brentq(eq,0.,t0)
            t2=brentq(eq,t0,2.)
            tau.append(t2-t1)
        ratios.append(.04*np.sum(weights*np.array(tau).reshape(4,4,6))/h)
    assert min(ratios)>.08 and max(ratios)/min(ratios)<1.01
    print("k=%.2f normalized residence/r^3 "%k+
          " ".join("%.5f"%x for x in ratios)+
          "; short window and fixed large ell both empty")

def scalar():
    x,w=roots_legendre(80)
    w*=np.exp(-1/(1-x*x))
    w/=w.sum()
    def q(t):
        return np.sin(np.log(2+t))-w@np.sin(np.log(2+t-x))
    t=np.exp(np.pi/2+np.pi*np.arange(5))-2
    assert t[0]>1 and abs(np.sin(np.log(t[0]+2))-np.sin(np.log(t[1]+2)))>1.99
    scaled=np.abs([q(y) for y in t])*(2+t)**2
    assert np.max(abs(scaled[1:3]-.5*(w@x**2)))<.001
    print(f"logarithmic drift, t^2 scale {scaled[2]:.5f}, raw change 2")
for k in (1.05,2.,3.45):
    passages(k)
scalar()
