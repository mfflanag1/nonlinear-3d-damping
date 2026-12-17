"""Check the short-arc integration by parts against explicit nonautonomous transport."""
import numpy as np
from scipy.integrate import simpson
from numpy.polynomial.legendre import leggauss

# Two-angle phases, with a field in one of the modes.
r,w=leggauss(90)
S=.17
r=(1+r)*S/2
w=w*S/2
s=np.linspace(-6,6,4001)
v=np.array([8.,-3.])
j=np.array([1.,1.])
i=np.array([2.,-1.])
a=i+j
def force(t):return np.exp(-.4*t*t+.4j*t*t-3.1j*t)
U=np.exp(-s*s+.2j*s**2)
psi=np.exp(-.3*s*s-4.1j*s)
du=(-2+.4j)*s*U
dp=(-.6*s-4.1j)*psi
B=force(s[:,None]+r)*np.exp(1j*(j@v)*r)
P=B@(w*(1-r/S))
mean=B@w/S
direct=simpson((force(s)-mean)*U*np.conj(psi),x=s)
Dpsi=dp+1j*(a@v)*psi
Du=du+1j*(i@v)*U
rhs=simpson(P*(Du*psi.conj()+U*Dpsi.conj()),x=s)
wrong=simpson(P*(du*psi.conj()+U*dp.conj()),x=s)
print('arc %.8e   identity error %.4e   omitted rotation %.4e'%
      (abs(direct),abs(direct-rhs),abs(direct-wrong)))
assert abs(direct-rhs)<2e-11 and abs(direct-wrong)>.15

# Recover the sqrt(width) bound on the inverse time transform for
# phase-aligned dual inputs using an absolute pole kernel, integrated
# in v first. Compare to a fixed full-width family.
from scipy.integrate import quad
def mass(W,d):
    # g(eta) normalized in L2_eta on the interval.
    def integrand(v):
        return np.sqrt(d)*np.sqrt(d/W)/d*(np.arctan((W-v)/d)+np.arctan(v/d))
    return quad(integrand,-1.,1.,points=[0,W],epsabs=1e-11,limit=500)[0]
for m in (3,5,7):
    e=2.**-m
    W=e**(2+1/32)
    d=e**3
    val=mass(W,d)
    bad=mass(.25,d)
    print('eps 2^-%d   mass/width^.5 %.6f   broad %.6f'%(m,val/np.sqrt(W),bad/np.sqrt(W)))
    assert abs(val/np.sqrt(W)-np.pi)<.006 and bad>3*val
print('PASS integrated arc and narrow-frequency norm, broad packet rejected')
