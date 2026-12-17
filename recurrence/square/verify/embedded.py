"""A scalar field coupled to a genuine continuous frequency spectrum.
Fit the static normalization at ONE zero and test the other independently."""
import numpy as np
from scipy.integrate import quad
a=1.4
def integrate(f):
    return quad(f,1.,4.,epsabs=1e-12,epsrel=1e-12,points=[a])[0]/3.
b=integrate(lambda u:u**2*(u-a))/integrate(lambda u:u*(u-a))
assert 1<a<b<4
def t(u):
    return (u-a)*(u-b)
k=1/np.sqrt(integrate(lambda u:u*t(u)*(u-b)))
B=1-integrate(lambda u:(k*t(u))**2)
assert B>0
def pencil(x,y,shift):
    # evaluate 1 - T* A/(A-z) T rather than the static decomposition
    def integrand(u):
        return u*(k*(t(u)+shift))**2/(u-x-1j*y)
    cuts=sorted({u for power in range(6) for sign in [-1,1]
                 for u in [x,x+sign*y*10**power] if 1<u<4})
    def part(fun):
        return quad(lambda u:fun(integrand(u)),1.,4.,points=cuts,epsabs=2e-10,
                    epsrel=2.e-10,limit=300)[0]/3.
    return 1-part(np.real)-1j*part(np.imag)
print("poles %.7f  %.7f, static margin %.8f"%(a,b,B))
for x in [a,b]:
    errors=np.array([abs(pencil(x,y,0.)) for y in [1.e-2,1.e-3,1.e-4]])
    bad=abs(pencil(x,1.e-4,.1))
    print("x %.6f errors %.4g %.4g %.4g  shifted %.4g"%(x,*errors,bad))
    assert errors[-1]<.002 and errors[0]>75*errors[-1] and bad>.02
pair=integrate(lambda u:k**2*(u-a)*(u-b))
print("orthogonality %.3g  wrong sign %.3g"%(abs(B/a/b+pair),abs(B/a/b-pair)))
assert abs(B/a/b+pair)<1e-12 and abs(B/a/b-pair)>1e-2
print("PASS two embedded modes, normalized pencil and orthogonality sign")
