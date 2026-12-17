"""A two-dimensional field with two simultaneous embedded eigenvectors.
Integrate the continuum pencil directly and compare to its predicted
generalized eigenvalue shifts, including at height epsilon cubed."""
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad_vec
x0=1.3
def field(t):
    return np.array([1.,.6+.45*t])
def W(t): return np.outer(field(t),field(t))
def integrate(f):
    return quad_vec(f,1.,3.,epsabs=2e-11,epsrel=2e-11)[0]/2
# Use a positive field metric H making the entire block singular at x0.
H=integrate(lambda t:t*(t-x0)*W(t))
B=H-integrate(lambda t:(t-x0)**2*W(t))
D=B/x0**2+integrate(W)
C=integrate(lambda t:(t-.1)*(t-x0)*W(t))/x0
assert np.linalg.eigvalsh(B)[0]>0
shapes=eigh(C,D)
print("generalized shifts",*["%.8f"%v for v in shapes[0]])
for eps in [.04,.02,.01,.005]:
    errors=[]
    controls=[]
    for shift,a in zip(*[shapes[0],shapes[1].T]):
        z=x0+eps*shift+1j*eps**3
        cuts=[z.real+i*z.imag*10**n for n in range(9) for i in [-1,0,1]]
        def pencil(sign):
            def integrand(t):
                return (t-sign*eps*(t-.1))*(t-x0)**2*W(t)/(t-z)
            return H-quad_vec(integrand,1,3,epsabs=1e-11,epsrel=1e-11,
                              points=[c for c in cuts if 1<c<3])[0]/2
        errors.append(np.linalg.norm(pencil(1)@a)/eps)
        controls.append(np.linalg.norm(pencil(-1)@a)/eps)
    print("eps %.3f scaled residual %.5g opposite stream %.5g"%(eps,max(errors),min(controls)))
    if eps==.04: first=max(errors)
assert max(errors)<first/5 and min(controls)>max(errors)*3
print("PASS two first-order shifts from direct Cauchy integrals, reversed sign rejected")
