"""Independent scaling tests for the turning point, the velocity factors
in the product estimate and the Hilbert-Schmidt tail at a terminal time."""
import numpy as np
from scipy.integrate import quad
from fractions import Fraction as F

print("d0      L2-gain      normalized     no angular width gain")
out=[]
for j in range(3,11):
    d=2.**-j
    # A tangency at W=0 of the cut radial dispersion. Pole at the endpoint.
    def fun(x):
        return 1/(1+abs(x*x+.3*x**4)/d**2)**2
    measured=np.sqrt(2*quad(fun,0.,2.,epsabs=1e-12,points=[d])[0])
    bad=np.sqrt(2*quad(lambda x:1/(1+abs(x*x+.3*x**4))**2,0.,2.)[0])
    out.append((d,measured,bad))
    print(f"{d:.7f} {measured:.7f} {measured/np.sqrt(d):.7f} {bad/np.sqrt(d):.4f}")
assert abs(np.polyfit(np.log(np.array(out)[:,0]),np.log(np.array(out)[:,1]),1)[0]-.5)<.01
# test interpolation ledger against separate radial and angular measures
a=F(1,8)
rad=F(1,2)+F(3,2)-a*F(3,2)-(1-a)*F(1,2)
ang=F(1,2)-a-(1-a)/3
assert rad==F(11,8) and ang==F(1,12)
assert F(1,2)-F(1,4)-F(3,4)/3==0
print(f"summability exponents radius {rad} angle {ang} (1/4 interpolation control is critical)")
# A tail saturating the virial decay and the spatial interpolation exponent.
print("T     weighted odd-part cost  critical interpolation control")
a=[]
for T in 2.**np.arange(2,19,4):
    v1=quad(lambda t:t*(t**-4)**(4/7),T,2*T)[0]
    v2=quad(lambda t:t*(t**-4)**.5,T,2*T)[0]
    print(f"{T:7.0f} {v1:.8f} {v2:.8f}")
    a.append((T,v1,v2))
ex=np.polyfit(np.log(np.array(a)[:,0]),np.log(np.array(a)[:,1:]),1)[0]
assert max(abs(ex-[-2/7,0.]))<1e-10
print("PASS quadratic pole, product and terminal exponents with marginal controls")
