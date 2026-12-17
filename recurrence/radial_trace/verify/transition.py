"""Stress the transition, and measure the order of the spatial subtraction."""
import numpy as np
from scipy.special import roots_legendre
from fractions import Fraction as F
from math import log

for a in (1,.2,1e-3,1e-6,1e-11,1e-18):
    totals=[]
    for phase in np.linspace(0,1,129):
        x=2.**((np.arange(-1200,1100)+phase)*.5)
        costs=np.minimum(a, np.minimum(x**.2,x**(-.25)))
        totals.append(costs.sum()/(a*log(2/a)))
    print(f"cap {a:.1e}   supremum over offsets / (cap log(2/cap)) {max(totals):.5f}")
    upper=(1+1/(1-2**(-.1))+1/(1-2**(-.125))+18*log(1/a)/log(2))/log(2/a)
    assert max(totals)<upper<41
assert (np.minimum(.01,2.**(-np.arange(-800.,0.)/8))).sum()>7
# Independent convolution test at unit radius against uniform spherical
# displacement, followed by moment cancellation for a signed radial filter.
# A discrete radial measure tests the same position derivatives as a smooth kernel.
z,w=roots_legendre(256)
r=np.array([1.,.79,.54,.28])
coef=np.linalg.solve(np.stack([r**(2*k) for k in range(4)]),np.array([1.,0.,0.,0.]))
def read(h):
    # First component of (e1+h n)/|e1+h n|^2.
    return (w@((1+h*z)/(1+2*h*z+h*h)))/2
errs=[]
for width in (.44,.33,.2475,.185625):
    filtered=abs(1-coef@np.array([read(width*q) for q in r]))
    raw=abs(1-read(width))
    errs.append([filtered,raw])
ab=np.array(errs)
rates=np.log(ab[:-1]/ab[1:])/np.log(4/3)
print(f"order of spatial remainder {rates[-1,0]:.3f}  positive kernel {rates[-1,1]:.3f}")
assert abs(rates[-1,0]-8)<.25 and abs(rates[-1,1]-2)<.08
S,D,P=F(24,25),F(49,50),F(1,10)
costs=[1-D,(1-S)/4,2*S-P,2*S-2+2*P,2*S-2+P,S-2+F(26,15),
       4*S-2,F(2,3)*(2*S+F(5,2))-2,2*S-2+8*(D-S)]
assert min(costs)==F(1,100) and 2*S-2+2*(D-S)<0
print("PASS transition cap, spatial moments, all passage powers and lost-moment control")
