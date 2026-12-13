"""Check short-time trace scaling in a model where the full six-variable
Gaussian pair integral can also be evaluated as a determinant.
"""
import numpy as np
from scipy.integrate import quad

def kernel(K,h):
    # At x=0 the two harmonic positions are (-sin(t)v,cos(t)v).
    # Rotate one back. No closed-form time kernel used in this calculation.
    I=np.eye(3)
    A=np.block([[np.zeros_like(I),np.sin(h)*I],[I,-np.cos(h)*I]])
    return np.linalg.det(np.eye(6)+K*K*(A.T@A))**(-.5)

def exact(K,h):
    return (1+2*K*K+(K*K*np.sin(h))**2)**(-1.5)

tau=.28
error=max(abs(kernel(K,h)/exact(K,h)-1.)
          for K in [2.,17.,137.] for h in [.0,.0131,.23,.2/K])
print("relative determinant error %.2e"%error)
assert error<1.e-10
def scaled(K):
    # Use u=K*h, then u=tan(y).
    def integrand(y):
        u=np.tan(y)
        return 2*(tau-u/K)*K**3*exact(K,u/K)*(1+u*u)
    return quad(integrand,0,np.arctan(K*tau),epsabs=1.e-12,epsrel=1.e-12)[0]
for j in [3,6,9,12,15]:
    K=2.**j
    total=scaled(K)
    frozen=K**4*tau**2*exact(K,0.)
    print("K %6d  K^4 pair %.7f  frozen-time %.5f"%(K,total,frozen))
assert abs(total-tau)<.0001 and frozen>500.
# Directly evaluate truncated convolution costs for nested scales.
# The control compares a single scale with the optimal many-scale choice.
for p in [0.,.5,.75]:
    costs=[]
    for N in [64,1024,16384]:
        b=(1+np.arange(7,N+1,dtype=float))**p
        a=b**-2/np.sum(b**-2)
        val=np.linalg.norm(b*a)
        assert abs(a.sum()-1)<1.e-12 and val<=b[0]
        costs.append(val)
    print("log power %.2f  weighted costs"%p,*(round(c,6) for c in costs))
print("PASS trace scale with time averaging and frozen-time control.")
