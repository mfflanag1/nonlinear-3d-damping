"""Count all resonant phases rather than one per rational, test perturbed
recursions at stellar shear, and check how the error exponents sum.
"""
import numpy as np
from math import gcd,ceil,floor
from fractions import Fraction as F
from orbits import Orbit
star=Orbit(1.5)
center=star.u0+.42
T=.78
e=.0001
ell=1.e-9
x=star.freq(center,ell)
slope=(star.freq(center+e,ell)-star.freq(center-e,ell))/(2*e)
kappa=-slope*2*(center-star.u0)/x
assert kappa>0
print("frequency %.6f derivative %.6f kappa %.6f"%(x,slope,kappa))
lo=star.freq(center+.08,ell)*T/(2*np.pi)
hi=star.freq(center-.08,ell)*T/(2*np.pi)
rho=.20
previous=None
for scale in (2000,4000,8000,16000):
    d=1./scale
    pairs=[(m,n) for n in range(ceil(rho*scale),floor(2*rho*scale)+1)
               for m in range(ceil(n*lo),floor(n*hi)+1) if gcd(m,n)==1]
    centers=sorted(2*np.pi*m/(n*T) for m,n in pairs)
    gap=min(np.diff(centers))/d**2
    count=sum(n for m,n in pairs)
    print("scale %d rationals %d boxes %d gap/d^2 %.5f"%(scale,len(centers),count,gap))
    assert gap>2*np.pi/(4*rho*rho*T)-1.e-6
    if previous:
        assert 7.5<count/previous[1]<8.6 and len(pairs)/previous[0]<4.5
    previous=(len(pairs),count)
a=.07
lam=.3*T
K=np.array([[1.,0.],[-np.sqrt(a)*kappa,1.]])
S=np.array([[1.,np.sqrt(a)*lam],[0.,1.]])
H=np.array([[kappa,-.5*np.sqrt(a)*kappa*lam],[-.5*np.sqrt(a)*kappa*lam,lam]])
M=S@K
assert min(np.linalg.eigvalsh(H))>0.
err=np.max(abs(M.T@H@M-H))
largest=max(np.linalg.norm(np.linalg.matrix_power(M,n)) for n in range(0,30001,53))
unstable=np.linalg.norm(np.linalg.matrix_power(S@np.linalg.inv(K),90))
print("metric residual %.2g max power %.4f opposite sign %.3g"%(err,largest,unstable))
assert err<1.e-13 and largest<8. and unstable>100.
# Carry out the power ledger, charging the error on every slab.
def ledger(alpha,beta,split):
    return [(3*alpha-1)/2,F(1,2)-alpha,F(1,2)-beta,
            beta-(1+split)*(1-beta)/2,split-F(1,2)]
assert min(ledger(F(2,5),F(12,25),F(3,4)))==F(1,50)
assert min(ledger(F(2,5),F(12,25),F(9,10)))<0
assert min(ledger(F(1,3),F(12,25),F(3,4)))==0
def lost(length):
    return min(F(7,2)-2-length,F(23,8)-1-length)
assert lost(F(6,5))==F(3,10) and lost(F(8,5))<0
print("PASS actual star shear, rational phases, bounded powers, reversed kick, level and duration ledgers")
