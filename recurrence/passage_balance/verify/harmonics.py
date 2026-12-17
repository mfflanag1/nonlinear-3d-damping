"""Evaluate the signed clock formula by two independent summations."""
import numpy as np
from scipy.special import roots_legendre
gx,gw=roots_legendre(180)
P=2.7
omega=2*np.pi/P
v=1.4
width=.027
phase=1.926
sigma=.038
# A nonperiodic superposition of Gaussian sources on the time line.
t0=(phase+np.arange(11)*2*np.pi)/omega
amplitude=np.linspace(1.,.7,len(t0))
centers=t0+.064+np.sin(np.arange(len(t0)))*.021
total=np.hypot(width,sigma)
for a in [0.,.029,.063]:
    # Integrate with z=sqrt(r^2-a^2), away from the square-root edge.
    hi=.19
    z=(gx+1.)*np.sqrt(hi**2-a*a)/2.
    r=np.hypot(z,a)
    W=gw*np.sqrt(hi**2-a*a)*z/(2*r)*r*np.exp(-((r-.09)/.044)**2)
    def values(t):
        return width/total*(np.exp(-.5*((t[...,None]-centers)/total)**2)@amplitude)
    clock=(phase+np.arange(-2,14)*2*np.pi)/omega
    direct=np.sum((values(clock[:,None]+z/v)-values(clock[:,None]-z/v))@W)
    k=np.arange(1,260)
    xi=omega*k
    raw=np.sqrt(2*np.pi)*width*np.exp(-.5*(width*xi)**2)*(
        np.exp(-1j*xi[:,None]*centers)@amplitude)
    filt=np.exp(-.5*(sigma*xi)**2)
    def score(delay,ph):
        coef=raw*filt*(np.sin(xi[:,None]*delay)@W)
        return -4/P*np.sum((np.exp(1j*k*ph)*coef).imag)
    measured=score(z/v,phase)
    badphase=score(z/v,-phase)
    badimpact=score(r/v,phase)
    print(f"a {a:.3f}  direct {direct:.9f}  spectral {measured:.9f}  reverse phase {badphase:.8f}  ignore impact {badimpact:.9f}")
    assert direct>.01 and abs(direct-measured)<1.e-12
    assert abs(badphase-direct)>.01
    if a: assert abs(badimpact-direct)>.0001
print("PASS direct and spectral work agree, the phase and impact controls fail")
