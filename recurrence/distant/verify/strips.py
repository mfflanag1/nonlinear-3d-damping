"""Relative-velocity moving trace for an exact solution of free transport.
Use a packet with velocity width sqrt(strip width). Compare its moving trace
with an average, checking the integrated reciprocal derivative separately.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
def test(l):
    # Free transported Gaussian centered at r=2+.67t. Analytic velocity
    # integration against the transported two-variable Gaussian.
    a=np.sqrt(l)
    def exact(t):
        sigma=np.sqrt(l*l+a*a*t*t)
        rho=np.sqrt(2*np.pi)*l*a/sigma
        avg=rho*np.sqrt(np.pi/2)*sigma/l*erf(l/(np.sqrt(2)*sigma))
        return rho-avg
    cost=quad(exact,0.,1.,epsabs=1.e-14,epsrel=1.e-10)[0]
    # q/(epsilon^2+q^2) approximates the inverse of the relative speed.
    inv=quad(lambda q:abs(a*a-q*q)/(a*a+q*q)**2,0.,1.,points=[a])[0]*2
    return cost,inv
l=2.**(-np.arange(4.,19.,2))
v=np.asarray([test(x) for x in l])
gain=np.polyfit(np.log(l[-4:]),np.log(v[-4:,0]),1)[0]
power=np.polyfit(np.log(l[-4:]),np.log(v[-4:,1]),1)[0]
print(f"moving Gaussian average error slope={gain:.6f} integrated reciprocal derivative slope={power:.6f}")
assert np.max(v[:,0]/np.sqrt(l))<1
assert abs(power+.5)<.01 and abs(power+1)>.4
assert np.max(v[:,1]*np.sqrt(l))<2.01
print("PASS velocity integration saves one inverse width. The supremum derivative misses the gain.")
