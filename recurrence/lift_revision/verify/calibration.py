"""Integrate the action excess past folds, against full branch minimization.
An autonomous kinetic Hamiltonian tests the calibration step in folds §11.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre


period = 2*np.pi
amp = .41
def s(x):
    return -amp*np.cos(x)
def vel(x):
    return amp*np.sin(x)


def endpoint(t, theta):
    # At fixed co-rotating endpoint, enumerate every stationary cost branch.
    lo, hi = theta-amp*t-.1, theta+amp*t+.1
    cut = [lo, hi]
    if amp*t > 1:
        a = np.arccos(-1./(amp*t))
        for k in range(-4, 5):
            for x in (k*period+a, k*period-a):
                if lo < x < hi:
                    cut.append(x)
    cut.sort()
    f = lambda x: x+t*vel(x)-theta
    candidates = []
    for l, r in zip(cut[:-1], cut[1:]):
        if f(l)*f(r) <= 0:
            x = brentq(f, l, r, xtol=1.e-14)
            candidates.append((s(x)+(x-theta)**2/(2*t), x))
    cost, x = min(candidates)
    return cost, (theta-x)/t, len(candidates)


def check(x, end):
    v = vel(x)
    tt = [0., end]
    # Cost branch switch at odd pi, plus birth of stationary folds.
    for z in [1/amp]+[((2*k+1)*np.pi-x)/v for k in range(-3, 4)]:
        if 0 < z < end:
            tt.append(z)
    tt.sort()
    obs = s(x)+end*v*v/2-endpoint(end, x+end*v)[0]
    a, w = roots_legendre(240)
    count = 0
    good, bad = 0., 0.
    for l, r in zip(tt[:-1], tt[1:]):
        for t, wt in zip((l+r+(r-l)*a)/2, (r-l)*w/2):
            _, m, n = endpoint(t, x+t*v)
            count = max(count, n)
            good += wt*(v-m)**2/2
            bad += wt*(v*v-m*m)/2
    err = abs(good-obs)
    wrong = abs(bad-obs)
    print(f"x={x:.2f} branches={count} excess={obs:.6f} err={err:.2e}"
          f" kinetic-only error={wrong:.3f}")
    assert count >= 3 and obs > .1 and err < 3.e-10 and wrong > .1


for initial in (.94, 2.03, 3.14, 4.52):
    check(initial, 14.5)
