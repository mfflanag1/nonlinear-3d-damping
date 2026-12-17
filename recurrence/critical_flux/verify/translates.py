"""Exact integration on frequency cells for a normalized Fejer profile.
Suppressing the signed difference or resetting the law for each observation
destroys the estimate. This is an analytic kernel test, not a Poisson solution.
"""
import numpy as np

def run(k):
    d=1./k
    length=.265
    center=.72
    J=np.arange(-k+1,k)
    # Fejer/k, height one. Shift by 2d and take the normalized difference.
    b=(1-abs(J)/k)/k
    signed=b*b*(np.exp(2j*d*J)-1.)/d
    unsigned=b*b/d
    def response(freq,mode):
        mode_x=np.outer(freq,J)
        factors=length*np.sinc(mode_x*length/(2*np.pi))*np.exp(1j*mode_x*center)
        return (factors@mode).real
    n=k//3
    times=n+2*np.arange(n)+.12*np.sin(np.arange(n))
    beta=-times[n//2]
    p=times+beta
    vals=response(p,signed)
    altered=response(p,unsigned)
    resonant=abs(response(np.zeros_like(times),signed)).sum()
    # Direct bound from integrating the support of the angular primitive,
    # estimated by norm of translates of a Fejer/k profile.
    bound=np.minimum(2*length,4*d/np.maximum(abs(p),1.e-14))
    assert np.max(abs(vals)/bound)<1
    u=abs(p)>k/5
    control=np.max(abs(altered[u])/bound[u])
    print(f"k {k:3d} separate readings {n:3d} fixed slope sum {abs(vals).sum():.6f}",
          f"reset sum {resonant:.5f} unsigned/bound {control:.2f}")
    assert np.max(abs(vals[u])/bound[u])<.1
    assert resonant>n*.6*abs(vals).sum()
    if k>=256: assert control>1.5
    return abs(vals).sum()/n
result=np.array([run(k) for k in (64,128,256,512)])
assert np.all(result[1:]/result[:-1]<.65)
print("PASS affine translates with the same law at every reading and two failing controls")
