"""Test differences of nonlinear shifts without assuming either map invertible."""
import numpy as np

def test(n):
    x=2*np.pi*np.arange(n)/n
    slow=1.+.19*np.cos(5*x+.82)
    slowx=-.95*np.sin(5*x+.82)
    # Put folds in both shifts, including at the same x.
    qm=.16*np.sin(11*x+.2)
    dm=.16*11*np.cos(11*x+.2)
    qp=qm+.065*np.cos(17*x-.4)+.011
    dp=dm-.065*17*np.sin(17*x-.4)
    assert (np.mean(1+dm<0)>.1 and np.mean(1+dp<0)>.1)
    def P(x): return np.cos(9*x+.38)+.2*np.sin(28*x+.91)
    def V(x): return np.sin(9*x+.38)/9-.2*np.cos(28*x+.91)/28
    minus=P(x+qm)
    plus=P(x+qp)
    lhs=np.mean(slow*(minus-plus))
    primitive=np.mean(slowx*(V(x+qp)-V(x+qm)))
    correction=np.mean(slow*(dp*plus-dm*minus))
    no_launch=np.mean(slow*(P(x)-P(x+qp-qm)))
    linear=np.mean(slow*(qp-qm)*(9*np.sin(9*x+.38)-5.6*np.cos(28*x+.91)))
    print(f"n {n:5d} paired {lhs:+.8f} primitive {primitive:+.8f}",
          f"derivatives {correction:+.8f} reset {no_launch:+.8f} linear {linear:+.8f}")
    assert abs(lhs-primitive-correction)<1.e-12
    assert abs(correction)>.001 and abs(lhs-no_launch)>.001 and abs(lhs-linear)>.001
    return lhs

a=test(1024)
b=test(4096)
assert abs(a-b)<1.e-12
# A small kick of rms sqrt(tau) is not generally linearizable after 1/tau steps.
for n in (50,5000,500000):
    t=np.array([-1.,1.])/np.sqrt(n)
    signed=n*np.mean(1.-np.exp(-1j*t))
    assert abs(signed.imag)<1.e-14 and .49<signed.real<.501
    print(f"steps {n:6d} exact {signed.real:.8f} first variation {n*np.mean(t):.1f}")
print("PASS folded shifts, launch and derivative controls, nonsummable Taylor remainder")
