"""Direct rotation followed by compact smoothing, compared with an exact integral.
Use a signed angular harmonic and a nonconstant bounded transverse profile.
The control gives each time an independent phase preparation.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

def kernel(p):
    return np.exp(-1/(1-p*p))

def test(n,side):
    d=1./n
    lam=.625
    j=side*n
    width=lam*d*d
    def profile(x):
        return (.9+.07*np.sin(9*x))*np.exp(1j*(x-.39)*(2.3/width))
    p,w=leggauss(256)
    mass=kernel(p)@w
    mult=np.sum(w*kernel(p)*np.cos(p*j*lam*d))/mass
    tau=np.linspace(-128,128,2049)
    times=tau/(abs(j)*width)
    # Direct physical convolution in x on a patch centered at x=.39.
    # The global carrier at the observed point is a phase of modulus one.
    y=.39-width*p
    val=np.exp(-1j*j*np.outer(times,y-.39))@((kernel(p)/mass)*w*profile(y))
    reset=np.dot(kernel(p)*w/mass,abs(profile(y)))
    # Independent, finer integral of the squared physical kernel.
    z,v=leggauss(384)
    exact=2*np.pi*(v@((kernel(z)/mass)**2*abs(profile(.39-width*z))**2))
    exact/=abs(j)*width
    measured=np.sum(abs(val)**2)*(times[1]-times[0])
    err=abs(measured/exact-1)
    wrong=reset**2*(times[-1]-times[0])/exact
    values=[d*measured*abs(mult*(lam*d*j)**b)**2 for b in (1,2)]
    print(f"n {n:3d} side {side:+d} scaled {values[0]:.6f} {values[1]:.6f}",
          f"error {err:.2e} reset ratio {wrong:.2f}")
    assert wrong>20 and err<1.e-8
    return values
for side in (-1,1):
    out=np.array([test(n,side) for n in (16,64,256)])
    assert np.max(abs(out/out[0]-1))<.001
print("PASS direct smoothing after free rotation, both signs and phase reset control")
