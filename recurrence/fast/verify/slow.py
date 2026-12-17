"""Resolve a near-real Cauchy transform by logarithmic quadrature.
Also test substitution of a signed diameter frequency in a growing band.
Controls drop the frequency factor, delete a frequency half and lose smoothness."""
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre

# Isolate the factor |zeta| in the forced bound. Test an independent
# direct calculation on a gapped channel with field coefficient 0.6.
for y in [1.e-2,1.e-5,1.e-8]:
    z=1j*y
    F=1-.36/(1-z)
    U=1/F
    Y=abs(.6*U/(1-z))
    left=-(np.conj(U)*F*U/z).imag
    intrinsic=y*((abs(U)**2-abs(.6*U)**2)/abs(z)**2+Y**2)
    right=abs(U)/abs(z)
    assert abs(left/intrinsic-1)<1.e-12 and left<=right*(1.+1.e-12)
    print("y %.0e corrected %.6f missing-factor ratio %.3g"%(y,left/right,left/abs(U)))
    assert left/abs(U)>.95/y

# Regular orbital model after changing to omega. The density has a
# one-sided zero of order k-1 in its nonsmooth contribution.
# With w=x +/- y sinh(t), integrate the two halves independently.
k=1.23
def half(sign,y):
    def f(t):
        q=y*np.sinh(t)
        rho=1.+(q**(k-1) if sign>0 else 0.)
        return sign*rho*np.tanh(t)
    return quad(f,0,np.arcsinh(1/y),epsabs=1.e-11,epsrel=1.e-12,limit=300)[0]
for exponent in [6,15,36,80,160]:
    y=10.**(-exponent)
    a,b=half(-1,y),half(1,y)
    print("height 1e-%d paired %.8f one-sided %.3f"%(exponent,a+b,b))
    assert abs(a+b)<1/(k-1)+1e-8 and b>2/(k-1)
assert abs(a+b-1/(k-1))<1.e-9 and b>350

# Fourier multiplier at a crossing. Direct quadrature in the apsidal
# phase of the m=2 position test (x+i*y)^2/r on a collapsing ellipse.
# The signed frequency relation is nonlinear. Inverse FFT evaluates
# the time kernel on two grids with different resolving scales.
def kernel(N,lam):
    u=np.fft.fftfreq(N,d=1/8)
    cutoff=np.maximum(1-u*u,0.)**4
    ii=np.where((u!=0)&(abs(u)<1))[0]
    j=np.sinh(np.arcsinh(3*lam*u[ii])/3.)
    x,w=roots_legendre(240)
    theta=(x+1)*np.pi/4
    X=np.cos(theta)
    Y=j[:,None]*np.sin(theta)
    h=(X**2-Y**2)/np.hypot(X,Y)
    value=np.zeros_like(u)
    value[ii]=.5*(h@w)-2/np.pi
    good=np.fft.ifft(cutoff*value)
    bad=np.fft.ifft((abs(u)<1)*value)
    return np.linalg.norm(good,1),np.linalg.norm(bad,1)
for lam in [.08,.04,.02,.01]:
    c,d=kernel(2048,lam)
    a,b=kernel(16384,lam)
    ratio=a/(lam**2*(1+abs(np.log(lam))))
    print("lambda %.3f norm %.6g scaled %.5f smooth growth %.4f sharp growth %.4f"%
          (lam,a,ratio,a/c,b/d))
    assert .005<ratio<3 and abs(a/c-1)<.01 and b/d>1.2
print("PASS small-frequency factor, paired Cauchy estimate and growing-band kernel controls")
