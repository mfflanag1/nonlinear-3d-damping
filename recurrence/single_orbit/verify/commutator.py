"""Check the action smoothing kernel on a family of compressed oscillations.
Independently difference translated integrals and integrate the proposed kernel.
"""
import numpy as np
from scipy.special import beta, roots_legendre


y, wt = roots_legendre(420)
norm = beta(.5, 6)
rho = wt*(1-y*y)**5/norm
new = wt*10*y*y*(1-y*y)**4/norm
assert abs(sum(new)-1) < 1.e-12
x = np.linspace(.45, 1.47, 73)[:, None]


def check(d, curve):
    def u(r):
        return r if not curve else (r+.4)**-3
    du = 1. if not curve else -3*(x[:, 0]+.4)**-4
    def s(r):
        return np.tanh(2.8*np.sin(3.7*r/d+.27))
    def avg(v, h):
        r = x+h+d*y
        return ((u(r)-u(x))*s(r))@v
    h = d*.000015
    ref = (avg(rho, h)-avg(rho, -h))/(2*h)
    lead = du*(s(x+d*y)@new)
    wrong = du*(s(x+d*y)@rho)
    err = np.linalg.norm(ref-lead)/np.linalg.norm(ref)
    bad = np.linalg.norm(ref-wrong)/np.linalg.norm(ref)
    print(f"curved={int(curve)} d={d:.5f} relative error={err:.3e}"
          f" original-kernel error={bad:.3f}")
    assert bad > .15
    return err


assert check(.037, False) < 2.e-8
a = check(.04, True)
b = check(.01, True)
c = check(.0025, True)
fine = check(.000625, True)
assert fine < c/2 < b/4 < a/8 and fine < .024
