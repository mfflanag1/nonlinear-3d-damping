"""Independent finite-channel test. Solve full coupled phase equations
directly, then compare the tested field to its spectral form. Includes an
undamped oscillator and a regime where the near-zero restriction matters."""
import numpy as np
rng=np.random.default_rng(20261213)
from numpy.linalg import norm, solve
n,d=24,5
S=rng.normal(size=(n,d))+1j*rng.normal(size=(n,d))
S*=.74/norm(S,2)
w=np.linspace(-1.5,1.5,n)
w[n//2]=0.
b=rng.uniform(-1.,1.,size=n)*(1.+abs(w))
b[n//2]=1.
L=np.diag(w)
eps=.002
maxerr=0.
bad=0.
sups=[]
for y in [.1,.01,.001,1e-5]:
    peak=0.
    for x in [*w[:8],.12,.5,3.,50.,1000.]:
        z=x+1j*y
        a=w-eps*b
        g=rng.normal(size=n)+1j*rng.normal(size=n)
        f=rng.normal(size=d)+1j*rng.normal(size=d)
        # (A-z)h = -a S U + i g, U = -S* h + f
        h=solve(L-z*np.eye(n)-a[:,None]*(S@S.conj().T),1j*g-a*(S@f))
        U=f-S.conj().T@h
        v=S@U
        defect=U-S.conj().T@(a*v/(w-z))
        assert norm(defect-(f-S.conj().T@(1j*g/(w-z))))<2.e-8*(1+norm(defect))
        x1=-(np.vdot(U,defect)/z).imag*abs(z)**2/y
        basis=norm(U)**2-norm(v)**2+abs(z)**2*norm(v/(w-z))**2
        corr=eps*np.sum(b*(2*x-w)*abs(v/(w-z))**2)
        scale=max(1.,basis)
        maxerr=max(maxerr,abs(x1-basis+corr)/scale)
        bad=max(bad,abs(x1-basis-corr)/scale)
        assert x1>.8*basis
        peak=max(peak,y*norm(U)/(norm(f)+norm(g)))
    sups.append(peak)
# A single channel with a real pole tests the order of the loss.
def pole(y):
    z=(1-.6**2)+1j*y
    return abs(.6/(1-z-.6**2))
assert abs(pole(.0001)/pole(.01)-100)<1.e-8
# Zero channel can have the wrong sign at the streaming scale.
z=.2*eps+1.e-4j
pencil=1-.6**2*(-eps)/(-z)
assert -(pencil/z).imag<0
print("largest scaled identity discrepancy %.2e wrong correction %.3e"%(maxerr,bad))
print("max forced ratios",*(("%.3g"%x) for x in sups))
print("oscillator gain ratio %.3f small-frequency sign %.3e"%(pole(.0001)/pole(.01),-(pencil/z).imag))
assert maxerr<2.e-7 and bad>1.e-4
print("PASS phase elimination, response sign, real pole and excluded-window control")
