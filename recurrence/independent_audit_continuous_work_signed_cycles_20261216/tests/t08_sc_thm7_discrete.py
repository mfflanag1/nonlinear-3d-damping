"""signed_cycles Theorem 7, discrete ingredients.
 (a) (ellipse): p'=p-sqrt(eps) kappa q, q'=q+sqrt(eps) lambda p' preserves
     kappa q^2 + lambda p^2 - sqrt(eps) lambda kappa q p  (control: q'=q+sqrt(eps) lambda p)
 (b) (rat): reduced m0/n with T x0 = 2 pi m0/n in a fixed x-interval and rho/d<=n<=2rho/d:
     count >= c d^-2, separation >= c d^2, boxes sum n >= c d^-3 (control: unreduced list)
 (c) Appendix A: |sum of repeated-index terms of tr(m^-1 sum H_i)^5| <=
     sum_r c_r m^-r Z1^{r/4} Z0^{1-r/4}, (c_r)=(10,35,50,24), for positive matrices
     (controls: c_1=9; coefficients of prod(1+i t) replaced by those of (1+t)^4 = (4,6,4,1))
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math, itertools
from fractions import Fraction
import numpy as np
import sympy as sp
from auditlib import claim, control, finish

# (a) ---------------------------------------------------------------------------
p, q, k, l, e = sp.symbols("p q kappa lambda epsilon", positive=True)
se = sp.sqrt(e)
form = lambda q_, p_: k * q_**2 + l * p_**2 - se * l * k * q_ * p_
p1 = p - se * k * q; q1 = q + se * l * p1
claim("(38) form invariant under the kick-then-shear map", sp.simplify(sp.expand(form(q1, p1) - form(q, p))) == 0)
q1b = q + se * l * p
control("(38) form invariant if the shear uses the old p", sp.simplify(sp.expand(form(q1b, p1) - form(q, p))) == 0)
det = sp.Matrix([[k, -se * l * k / 2], [-se * l * k / 2, l]]).det()
claim("(38) form positive definite iff eps*kappa*lambda < 4", sp.simplify(det - k * l * (1 - e * k * l / 4)) == 0)
# numerical: iterate with kappa=lambda=1, eps small; orbit stays on the ellipse, bounded
eps_ = 1e-3; kap, lam = 1.3, 0.8
z = np.array([0.1, 0.05]); f0 = kap * z[0]**2 + lam * z[1]**2 - math.sqrt(eps_) * lam * kap * z[0] * z[1]
for _ in range(200000):
    pp = z[1] - math.sqrt(eps_) * kap * z[0]; qq = z[0] + math.sqrt(eps_) * lam * pp; z = np.array([qq, pp])
f1 = kap * z[0]**2 + lam * z[1]**2 - math.sqrt(eps_) * lam * kap * z[0] * z[1]
claim("(38) 2e5 error-free steps keep the form to 1e-10", abs(f1 - f0) < 1e-10 * f0, f"drift={abs(f1-f0)/f0:.2e}")

# (b) ---------------------------------------------------------------------------
T, rho, xlo, xhi = 1.0, 0.1, 3.0, 4.0
rows = []
for d in (2e-3, 1e-3, 5e-4):
    nlo, nhi = math.ceil(rho / d), math.floor(2 * rho / d)
    fr, unred, boxes = [], [], 0
    for n in range(nlo, nhi + 1):
        mlo, mhi = math.ceil(T * xlo * n / (2 * math.pi)), math.floor(T * xhi * n / (2 * math.pi))
        for m0 in range(mlo, mhi + 1):
            unred.append(m0 / n)
            if math.gcd(m0, n) == 1:
                fr.append(Fraction(m0, n)); boxes += n
    fr.sort(); un = np.sort(np.array(unred))
    sep = min(float(b - a) for a, b in zip(fr[:-1], fr[1:])) * 2 * math.pi / T
    rows.append((d, len(fr) * d * d, sep / d**2, boxes * d**3, float(np.min(np.diff(un)))))
    print(f"d={d}: count*d^2={len(fr)*d*d:.4f} sep/d^2={sep/d**2:.4f} boxes*d^3={boxes*d**3:.5f} unreduced min gap={np.min(np.diff(un)):.2e}")
cnt = np.array([r[1] for r in rows]); seps = np.array([r[2] for r in rows]); bx = np.array([r[3] for r in rows])
pred = (T * (xhi - xlo) / (2 * math.pi)) * (6 / math.pi**2) * 1.5 * rho**2
claim("(37) reduced count ~ c d^-2 (matches (6/pi^2) area)", np.all(np.abs(cnt / pred - 1) < 0.05), f"count*d^2={cnt}, predicted {pred:.4f}")
claim("(37) separation >= (2pi/T) d^2/(4 rho^2) (integer determinant)", np.all(seps >= 2 * math.pi / T / (4 * rho**2) * (1 - 1e-12)), f"sep/d^2={seps}")
claim("(37) number of boxes sum n >= c d^-3", np.all(bx > 0.5 * bx[0]), f"boxes*d^3={bx}")
control("(37) separation >= c d^2 without coprimality (unreduced list)", min(r[4] for r in rows) > 0)

# (c) Appendix A ------------------------------------------------------------------
C_ok = (10, 35, 50, 24)
assert np.allclose(np.poly1d([1, 1]) * np.poly1d([2, 1]) * np.poly1d([3, 1]) * np.poly1d([4, 1]), np.poly1d([24, 50, 35, 10, 1]))


def repeated_and_bound(Hs, coeffs):
    m = len(Hs)
    H = sum(Hs) / m
    Z0 = np.trace(np.linalg.matrix_power(H, 5)).real
    Z1 = np.mean([np.trace(np.linalg.matrix_power(Hi, 5)).real for Hi in Hs])
    D = 0.0
    for tup in itertools.permutations(range(m), 5):
        Pm = Hs[tup[0]]
        for i in tup[1:]:
            Pm = Pm @ Hs[i]
        D += np.trace(Pm).real
    D /= m**5
    R = Z0 - D
    bound = sum(c * m**-(r + 1) * Z1**((r + 1) / 4) * Z0**(1 - (r + 1) / 4) for r, c in enumerate(coeffs))
    return R, bound, Z0, Z1


rg = np.random.default_rng(2026)
worst = 0.0; ntr = 0
for trial in range(400):
    m = int(rg.integers(5, 8)); dim = int(rg.integers(1, 5))
    Hs = []
    for i in range(m):
        G = rg.normal(size=(dim, int(rg.integers(1, dim + 1)))) + (1j * rg.normal(size=(dim, 1)) if trial % 3 == 0 else 0)
        G = G * math.exp(rg.normal() * (2.0 if trial % 2 else 0.3))
        Hs.append(G @ G.conj().T)
    if trial % 5 == 0:                                       # nearly aligned rank-one factors
        v = rg.normal(size=dim); Hs = [np.outer(v + 0.05 * rg.normal(size=dim), v + 0.05 * rg.normal(size=dim)) for _ in range(m)]
        Hs = [0.5 * (A + A.T) + 1e-9 * np.eye(dim) for A in Hs]
        Hs = [A if np.min(np.linalg.eigvalsh(A)) >= 0 else A - np.min(np.linalg.eigvalsh(A)) * np.eye(dim) for A in Hs]
    R, bound, Z0, Z1 = repeated_and_bound(Hs, C_ok)
    worst = max(worst, abs(R) / bound); ntr += 1
claim("App. A repeated-term bound with (10,35,50,24) on 400 random positive families", worst <= 1.0 + 1e-9, f"max |R|/bound={worst:.4f}")
# adversarial hill-climb on |R|/bound over positive families (Hs = G_i G_i^T)
best_all = 0.0
for restart in range(24):
    m = 5 + restart % 3; dim = 1 + restart % 3
    Gs = [rg.normal(size=(dim, dim)) for _ in range(m)]
    val = lambda Gs: (lambda R, B, *_: abs(R) / B)(*repeated_and_bound([G @ G.T for G in Gs], C_ok))
    cur = val(Gs); step = 0.3
    for it in range(150):
        i = int(rg.integers(m)); trialG = [G.copy() for G in Gs]
        trialG[i] = trialG[i] + step * rg.normal(size=(dim, dim))
        v = val(trialG)
        if v > cur:
            Gs, cur = trialG, v
        elif it % 30 == 29:
            step *= 0.6
    best_all = max(best_all, cur)
claim("App. A bound survives an adversarial hill-climb (24 restarts, m=5..7, dim 1..3)", best_all <= 1.0 + 1e-9, f"max |R|/bound found={best_all:.4f}")
# exact equal-rank-one family: R = 1 - prod(1-i/m), bound = prod(1+i/m)-1
for m in (5, 16, 1000):
    Rm = 1 - np.prod([1 - i / m for i in range(1, 5)])
    Bm = np.prod([1 + i / m for i in range(1, 5)]) - 1
    claim(f"App. A equal family m={m}: R <= bound", Rm <= Bm, f"R={Rm:.6f} bound={Bm:.6f}")
m = 1000
Rm = 1 - np.prod([1 - i / m for i in range(1, 5)])
control("App. A bound with c_1 = 9 (equal family, m=1000)", Rm <= 9 / m + 35 / m**2 + 50 / m**3 + 24 / m**4, f"R={Rm:.6e}")
control("App. A bound with (4,6,4,1) (equal family, m=1000)", Rm <= 4 / m + 6 / m**2 + 4 / m**3 + 1 / m**4)
# also check the brute-force routine on the equal family reproduces the closed form
Hs = [np.array([[1.0]])] * 7
R7, B7, *_ = repeated_and_bound(Hs, C_ok)
claim("brute-force distinct sum reproduces 1 - prod(1-i/m) (m=7)", abs(R7 - (1 - np.prod([1 - i / 7 for i in range(1, 5)]))) < 1e-12)
finish("t08 signed_cycles Theorem 7 discrete ingredients")
