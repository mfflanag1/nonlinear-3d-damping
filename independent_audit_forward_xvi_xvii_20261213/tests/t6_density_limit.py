"""T6. Operator-norm limit M_x -> M_0 of XVI Lemma 7 / "Boundary values".

Lemma 7 asserts ||M_tau - M_0|| <= C tau^xi on the potential space, with
   <V,M_0 V> = (3/8) int 8 pi^2 p T(E,0) / g(E,0)^2 |diameter mean|^2 dE.
Theorem 9 uses the norm continuity at zero.  On the multi-scale family of T5
(wave packets from r = 0.03 outwards, kappa*sigma up to 24) we compute
   d(x) = sup_V |<V,(M_x - M_0)V>| / ||V||^2
and fit the decay exponent.  Profiles concentrated at radius ~ sqrt(x) are in
the family for every rate used, since they are the natural obstruction: M_x
does not observe energies e < 4.35 x.
Control that must fail: M_0 with Jacobian 1/g instead of 1/g^2.
A finite family gives a lower bound for the true operator norm; this is
evidence for that calculation only.
"""
import sys
import time
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from lane import Star, coefficients

fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""), flush=True)
    if not ok:
        fails += 1


star = Star(1.5)
estar = star.e0 - star.U0
CENTRES = 0.03 * 1.6 ** np.arange(12)
MULTS = (0.0, 3.0, 6.0, 12.0, 24.0)
spec = []
for rc in CENTRES:
    sg = 0.4 * rc
    for lev, mu in enumerate(MULTS):
        if mu == 0.0:
            spec.append((rc, sg, 0.0, 0, lev))
        else:
            spec.append((rc, sg, mu / sg, 0, lev))
            spec.append((rc, sg, mu / sg, 1, lev))
RC, SG, KA, PH, LEV = np.array(spec).T


def funcs(r):
    d = r[None, :] - RC[:, None]
    env = np.exp(-0.5 * (d / SG[:, None]) ** 2)
    return env * np.where(PH[:, None] == 0, np.cos(KA[:, None] * d), np.sin(KA[:, None] * d))


def dfuncs(r):
    d = r[None, :] - RC[:, None]
    env = np.exp(-0.5 * (d / SG[:, None]) ** 2)
    c, s = np.cos(KA[:, None] * d), np.sin(KA[:, None] * d)
    a = -(d / SG[:, None] ** 2)
    return env * np.where(PH[:, None] == 0, a * c - KA[:, None] * s, a * s + KA[:, None] * c)


lr = np.linspace(np.log(1e-5), np.log(14.0), 120001)
rr = np.exp(lr)
wq = np.full_like(rr, lr[1] - lr[0]) * rr
wq[0] *= 0.5; wq[-1] *= 0.5
F, dF = funcs(rr), dfuncs(rr)
G = (dF * (wq * rr**2)) @ dF.T + 6 * (F * wq) @ F.T

gl, wl = np.polynomial.legendre.leggauss(16)
edges = estar * 2.0 ** (-0.5 * np.arange(0, 34))[::-1]
NODES = [(0.5 * (a + b) + 0.5 * (b - a) * s, 0.5 * (b - a) * ws)
         for a, b in zip(edges[:-1], edges[1:]) for s, ws in zip(gl, wl)]


def M0(power=2):
    M = np.zeros_like(G)
    for e, we in NODES:
        E = star.U0 + e
        o = star.orbit(E, 0.0)
        g = 2 * o["H"] / o["T"]
        # graded nodes GTH towards the centre passage at theta = 0
        mean, _ = coefficients(star, o, funcs, GTH, GWT)
        M += 0.375 * 8 * np.pi**2 * star.p(E) * o["T"] / g**power * we * np.outer(mean, mean)
    return M


def Mx(x):
    M = np.zeros_like(G)
    for e, we in NODES:
        E = star.U0 + e
        jc = star.jcirc(E)
        f = lambda j: star.omega_slow(E, j) - x
        if f(0.9 * jc) <= 0:
            continue
        jx = brentq(f, 1e-9 * jc, 0.9 * jc, xtol=1e-14, rtol=1e-12)
        hh = 1e-3 * jx
        slope = (star.omega_slow(E, jx + hh) - star.omega_slow(E, jx - hh)) / (2 * hh)
        o = star.orbit(E, jx)
        g = 2 * o["H"] / o["T"]
        _, slow = coefficients(star, o, funcs)
        M += 0.375 * 8 * np.pi**2 * star.p(E) * o["T"] / (g * slope) * we * np.outer(slow, slow)
    return M


def opnorm(A, sel):
    s = np.sqrt(np.diag(G))[sel]
    v = eigh(A[np.ix_(sel, sel)] / np.outer(s, s), G[np.ix_(sel, sel)] / np.outer(s, s), eigvals_only=True)
    return max(abs(v[0]), abs(v[-1]))


# graded Gauss nodes on [0, pi] for the radial orbit (centre passage at theta = 0)
x16, w16 = np.polynomial.legendre.leggauss(16)
ed = [0.0, 1e-7]
while ed[-1] * 1.4 < np.pi:
    ed.append(ed[-1] * 1.4)
ed.append(np.pi)
ed = np.array(ed)
GTH = (0.5 * (ed[:-1] + ed[1:])[:, None] + 0.5 * (ed[1:] - ed[:-1])[:, None] * x16[None, :]).ravel()
GWT = (0.5 * (ed[1:] - ed[:-1])[:, None] * w16[None, :]).ravel()

t0 = time.time()
A0 = M0(2)
A0bad = M0(1)
allsel = LEV <= 4
n0 = opnorm(A0, allsel)
print(f"||M_0|| on the family = {n0:.5f}   ({time.time()-t0:.0f} s)")
XS = np.array([0.04, 0.02, 0.01, 0.005, 0.0025, 0.0012, 0.0006, 0.0003, 0.00015, 0.000075])
d = np.zeros((len(XS), 2))
dbad = np.zeros(len(XS))
print("    x        d(x)/||M_0||  (levels<=3)   (levels<=4)   control with 1/g")
for i, x in enumerate(XS):
    A = Mx(x)
    d[i, 0] = opnorm(A - A0, LEV <= 3) / n0
    d[i, 1] = opnorm(A - A0, allsel) / n0
    dbad[i] = opnorm(A - A0bad, allsel) / opnorm(A0bad, allsel)
    print(f" {x:9.6f}      {d[i,0]:10.5f}      {d[i,1]:10.5f}      {dbad[i]:10.5f}   ({time.time()-t0:.0f} s)", flush=True)
slope = np.polyfit(np.log(XS), np.log(d[:, 1]), 1)[0]
local = np.diff(np.log(d[:, 1])) / np.diff(np.log(XS))
print("local exponents:", np.array2string(local, precision=3))
check("d(x) decreases monotonically to zero on the family", np.all(np.diff(d[:, 1]) < 0) and d[-1, 1] < 0.1,
      f"d from {d[0,1]:.4f} to {d[-1,1]:.4f}")
check("fitted Hoelder exponent is positive", slope > 0.2, f"xi ~ {slope:.3f}")
check("stable under the last frequency refinement", np.max(np.abs(d[:, 1] / d[:, 0] - 1)) < 0.1,
      f"largest change {np.max(np.abs(d[:,1]/d[:,0]-1)):.3e}")
check("control: Jacobian 1/g instead of 1/g^2 does not converge", dbad[-1] > 0.5,
      f"relative distance stays {dbad[-1]:.3f}")
print("FAILURES", fails)
sys.exit(1 if fails else 0)
