"""Worst modulus for the derivative of a period after a turn change of
variables. Integrate a half-Hoelder cusp against the shifted Abel kernel."""
import numpy as np
from scipy.integrate import quad
def increment(d):
    # f(y)=sqrt(-y) for -1<y<0. Compute I(0)-I(d) on a logarithmic mesh
    # and independently by shifting away the square-root singularity.
    val=quad(lambda x:1-np.sqrt(x)/np.sqrt(x+d),0,1,points=np.geomspace(d,.1,12),
                    epsabs=1.e-13,epsrel=1.e-10)[0]
    z=np.arcsinh(1/np.sqrt(d))
    other=d*z-d/(np.sqrt(1+d)+1)
    assert abs(val-other)<2.e-14
    return val/d
x=10.**(-np.arange(2.,10.))
out=np.array([increment(d) for d in x])
coef=np.polyfit(-np.log(x[-4:]),out[-4:],1)[0]
print(f"increment/d from {out[0]:.5f} to {out[-1]:.5f} log slope={coef:.7f}")
assert .499<coef<.501 and out[-1]>4*out[0]
print("PASS Abel log modulus. A bounded slope shortcut fails on the cusp model.")
