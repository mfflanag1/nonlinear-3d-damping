"""Oscillatory operator in the fixed-star appendix. Stay off the turn and remove the
row phase analytically to compare fixed-frequency Gram singular values. The control
ignores the momentum dependence of the angle, keeping all shell and row weights.
"""
import numpy as np
from scipy.special import roots_legendre
from orbits import Orbit
def evaluate(k,n):
    star=Orbit(k)
    d=.032
    center=star.u0+.47
    x=star.freq(center,d*d)
    u,w=roots_legendre(n)
    z=1.55+1.45*u
    r=d*(3.35+1.05*u)
    iso=np.sqrt(w*1.05*d)/r
    E=np.array([star.fixed(x,d*d*b,center) for b in z])
    # Differences of phases can be integrated entirely on this transverse shell.
    a,wq=roots_legendre(44)
    base=r[0]
    t=base+.5*(a[None,:]+1)*(r-base)[:,None]
    data=[]
    for e,b in zip(E,z):
        vel=star.V(t,e,d*d*b)
        assert np.min(vel)>.3
        data.append(.5*(r-base)*x*((1./np.sqrt(vel))@wq))
    angles=np.array(data)
    # Independent integration from the inner turn.
    err=0.
    for i in (n//8,n//2,7*n//8):
        phi=star.phase(E[i],d*d*z[i],x,r)
        err=max(err,np.max(abs(phi-phi[0]-angles[i])))
    assert err<5.e-8
    weights=np.sqrt(1.45*w[:,None])*iso[None,:]
    singular=[]
    for j in [1000,2000,4000,8000,16000]:
        A=weights*np.exp(1j*j*angles)
        true=np.sqrt(np.linalg.eigvalsh(A@A.conj().T)[-1])
        false=np.linalg.norm(weights) # All rows collinear for the frozen phase.
        singular.append(true)
        print("k=%.2f n=%d j=%5d raw %.6f scaled %.6f frozen %.6f"%
              (k,n,j,true,d*np.sqrt(j)*true,d*np.sqrt(j)*false))
    print("radial phase discrepancy %.3g"%err)
    return np.array(singular)
for k in [1.5,3.23]:
    a=evaluate(k,96)
    b=evaluate(k,150)
    assert np.max(abs(a/b-1))<.005
    assert b[-1]<.5*b[0] and .6<2*b[-1]/b[-3]<1.5
print("PASS fixed-frequency shell, two radial phases, momentum-independent control")
