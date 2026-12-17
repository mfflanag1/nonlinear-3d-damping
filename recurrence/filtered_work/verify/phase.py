"""Phase selection in the histogram-preserving example.
The test uses a calibrated signed work profile, not a second Poisson solve.
Compute the translated oscillations directly without Fourier projection.
"""
import numpy as np
from orbits import Orbit

def shapes(u):
    a=np.maximum(0.,1.-u*u/4)
    return u*a**7, a**6*(a-3.5*u*u), -10.5*u*a**6+10.5*u**3*a**5

def one(k,lam):
    star=Orbit(k)
    d=.023
    E=star.u0+.48
    ell=d*d*.34
    x=star.freq(E,ell)
    step=.0002
    dx=(star.freq(E+step,ell)-star.freq(E-step,ell))/(2*step)
    J=x*abs(dx)
    assert dx<0 and 5*d<x and 5*x<2*np.pi-.1
    j=int(.72/(lam*d))
    # One complete pulse and no alias with neighboring centers. Resolve all
    # oscillations in this rescaled angular chart at each refinement.
    m=4096
    u=(np.arange(m)+.5)*6/m-3.
    theta=u*d-2*x
    scale=.04
    eps=.09
    high=x/(J*dx)
    def data(u,theta):
        p,der,d2=shapes(u)
        return eps*lam*p+scale*high*(der*np.cos(j*theta)+d2*np.sin(j*theta)/(j*d))
    p0=data(u,theta)
    _,gp,_=shapes(u)
    W=d*d*x*gp
    xi=.53/(lam*d*d)
    coeff=np.exp(-1j*(xi*x+j*theta))*(-np.expm1(-1j*xi*eps*lam*dx*W))
    target=eps*lam*xi*scale*.5*np.mean(x*gp*W/J)
    assert target>0
    def get(r,sgn):
        phase=(np.arange(r)+.5)*(2*np.pi/r)-np.pi
        phi=phase-xi*x
        off=phase.copy()
        # A smooth periodic transition, with a seam of angular length 2*lambda^2.
        t=np.clip((np.pi-np.abs(phase))/lam**2,0.,1.)
        off*=t**3*(10-15*t+6*t*t)
        delta=sgn*off/j
        perm=data(u[None,:]+delta[:,None]/d,theta[None,:]+delta[:,None])
        err=max(np.max(abs(np.mean(perm**p,axis=1)-np.mean(p0**p)))
                for p in (1,2,3))
        val=np.mean(np.exp(-1j*phi)*(perm@coeff)/m).imag
        return val/target,err
    good,err=get(256,1)
    control,_=get(256,-1)
    refine,_=get(128,1)
    print(f"k {k:.2f} lambda {lam:.5f} paired/linear {good:.7f}",
          f"reversed {control:+.7f} moment error {err:.2e} refine {abs(good-refine):.2e}")
    assert err<1.e-10 and good>5*abs(control) and abs(control)<.11
    assert abs(good-refine)<.01
    return abs(good-1)

for k in (1.25,2.65):
    errs=[one(k,lam) for lam in (.125,.0625,.03125,.015625,.0078125)]
    assert max(np.diff(errs))<0 and errs[-1]<.01
print("PASS angular translation, moment preservation, signed phase selection and reversed phase control")
