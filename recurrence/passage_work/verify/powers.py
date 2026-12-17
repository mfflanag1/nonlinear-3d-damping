"""Adversarial concentration on the binary tree of time intervals.
These are consistency checks of upper estimates, not a model of a star.
"""
import numpy as np
from fractions import Fraction as F

def distribute(n,s):
    # u=1/d at root. Bias the entire force budget onto one subfamily
    # at every generation, including the limiting non-splitting case.
    d = 2.**-n
    u = 1./d
    v = np.array([d**5])
    costs = []
    for i in range(n+1):
        f = np.sqrt(v)
        mu = u*d**-1.5*f*(1.+np.sqrt(u)*f/d**2)
        charged = np.mean(np.sqrt(np.minimum(1.,mu)))*np.sqrt(u*d)/(u*d)
        costs.append(charged)
        assert charged <= np.sqrt(2.)*(u*d)**.25*(1+1.e-12)
        v = np.concatenate((s*v,(1-s)*v))
        u /= 2
    return np.array(costs)

for split in (.5,.125,.01,0.):
    y = distribute(16,split)
    print(f"split={split:.3f} total={sum(y):.6f} last={y[-1]:.7f}")
    if split==.5:
        # Allow every child test on a terminal bad label from the top.
        # The unrefined estimate diverges, while the refined sum is bounded.
        naive = (2**16)*min(1.,2.)
        assert naive/sum(y)>5000
        print(f"unrefined all-visits cost {naive:.0f}")
# Exact slopes for general observation length u=d^(-b).
for b in (F(0),F(1,3),F(1,2),F(2,3),F(1)):
    f = 3-b/2
    bad_linear = f-b-F(3,2)
    bad_quadratic = 2*f-3*b/2-F(7,2)
    count = (1-b)/2
    exponent = 1-2+b+count+min(bad_linear,bad_quadratic)/2
    assert exponent==(1-b)/4
    print("u exponent",b,"linear bad",bad_linear,"quadratic bad",bad_quadratic,
          "cost",exponent)
# Sum the two competing estimates for arbitrarily short levels, including
# very large angular bands and an extreme imbalance between the two terms.
for gap in (-80,-40,0,40,80):
    y = np.arange(0,300)
    a = np.exp2((y-gap)/2.)
    b = 1./a
    z = np.sum(np.minimum(a,b))
    assert z<6. and np.min((np.sum(a),np.sum(b)))>z*.99
    if gap==80:
        assert min(np.sum(a),np.sum(b))>1.e9*z
print("PASS split tree, terminal losses, exact exponents and short-time comparison")
