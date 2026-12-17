"""Sharpness of the work estimate from Lipschitz bounds alone.
Synthetic narrow fields on a reference outgoing leg, no VP claim."""
from osc import Model
from scipy.integrate import solve_ivp
import numpy as np
from numpy.polynomial.legendre import leggauss
from fractions import Fraction as Fr

x,w=leggauss(104)
def run(k):
    model=Model(k,.006)
    c=2.
    E=model.Eder(0.,c)[0]
    def rhs(t,z):
        s,p=z
        return (2*p,2*E-model.P(s))
    sol=solve_ivp(rhs,(0,1.),[0.,0.],rtol=3.e-12,atol=2.e-14,dense_output=True,method="DOP853")
    assert sol.success
    result,control=[],[]
    for scale in (3.,6.,12.,18.):
        d=np.exp(-scale)
        # Sample a real outbound path in logarithmic time on [4d,1].
        z=np.log(4*d)
        t=np.exp(.5*(1-x)*z)
        dt=-.5*w*z*t
        s,p=sol.sol(t)
        r=np.sqrt(s)
        assert np.all(r>1.2*d) and np.all(p>0)
        width=d*d/r
        rp=r[:,None]+width[:,None]*x
        field=width[:,None]*(1.-x**2)**2
        norm=np.sqrt(dt@(width*((rp**2*field**2)@w)))
        observed=dt@(p/r*width)
        # Independent check by integration in radius.
        predicted=d*d*np.log(np.sqrt(sol.sol(1.)[0]/sol.sol(4*d)[0]))
        assert abs(observed/predicted-1)<2.e-5
        result.append(observed/(norm*np.log(np.e/norm))**(2/3))
        control.append(observed/norm**(2/3))
    print(f"k={k:.1f} work/Lambda",*(f"{a:.4f}" for a in result),"no-log",*(f"{a:.4f}" for a in control))
    assert max(result)<1. and min(result)>.15
    assert control[-1]>4*control[0] and result[-1]/result[-2]<1.12

for k in (1.5,2.6,3.,3.3):
    run(k)
theta=Fr(41,100)
y=Fr(3,50)
assert theta*Fr(5,4)>Fr(1,2)
# Compute from the three contributions before dividing by eps / sqrt(T).
inner=1-y/2+Fr(1,2)
remainder=Fr(1,2)+Fr(1,2)
outer=1+theta+y
fail=lambda p,q:p+Fr(1,2)-(1+q)
q=Fr(49,50)
assert inner==outer==Fr(147,100) and remainder==1
assert max(fail(p,q) for p in (inner,remainder,outer))<0
assert fail(inner,Fr(97,100))==0 and fail(Fr(3,2),q)>0
assert fail(1+Fr(1,2)+y,q)>0
print("relative T powers at q=49/50",fail(inner,q),fail(remainder,q),fail(outer,q))
print("PASS weighted work on diameters and exponent arithmetic with log and smoothing controls")
