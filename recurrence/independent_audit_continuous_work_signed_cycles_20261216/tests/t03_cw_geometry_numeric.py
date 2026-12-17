"""Numerical falsification of the geometric inputs of continuous_work Lemmas 3-5:
 (a) dY dV = 4 pi^2 dr dw dl  (Monte Carlo; controls 4 pi, 2 pi^2)
 (b) (15)/(unit): int|b| min(1,rho^2/s^2) drho <= sqrt(4/(3s)) ||b||_X, uniform in s
     (control: drop the z-capacity -> unbounded ratio for central spikes)
 (c) (12)=(slab): int_{r<=a}|w| dt <= C a on unit time for y''=-c(t)y, 0<=c<=C
     (control: c up to 1e4 -> ratio grows)
 (d) (20)=(inc) per-pair measure <= C lam s^2 (1+1/(a v^2)) with twist x_e=-v^2
     (control: no twist -> resonant lags violate by factor ~1/s)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math
import numpy as np
from auditlib import claim, control, finish

rng = np.random.default_rng(20261216)

# (a) Jacobian --------------------------------------------------------------
n, hits = 4_000_000, 0
box_vol = 2.0**6
for _ in range(4):
    Y = rng.uniform(-1, 1, (n // 4, 3)); V = rng.uniform(-1, 1, (n // 4, 3))
    r = np.linalg.norm(Y, axis=1)
    w = np.einsum("ij,ij->i", Y, V) / r
    l = np.sum(np.cross(Y, V)**2, axis=1)
    hits += np.count_nonzero((r > 0.3) & (r < 0.5) & (np.abs(w) < 0.3) & (l < 0.05))
region = 0.2 * 0.6 * 0.05
est = hits / n * box_vol / region
se = math.sqrt(hits) / n * box_vol / region
claim("(9)/L3 phase measure density = 4 pi^2", abs(est - 4 * math.pi**2) < 4 * se, f"est={est:.3f} +- {se:.3f}, 4pi^2={4*math.pi**2:.3f}")
control("measure density = 4 pi (wrong normalisation)", abs(est - 4 * math.pi) < 4 * se)
control("measure density = 2 pi^2", abs(est - 2 * math.pi**2) < 4 * se)

# (b) untruncated capacity --------------------------------------------------
rho = np.geomspace(1e-9, 1e3, 400_001)
drho = np.gradient(rho)


def ratio(b, s, capacity=True):
    cap = np.minimum(1.0, rho**2 / s**2) if capacity else 1.0
    num = np.sum(np.abs(b) * cap * drho)
    den = s**-0.5 * math.sqrt(np.sum(b**2 * rho**2 * drho))
    return num / den


worst, worst_nocap = 0.0, 0.0
for s in (1e-1, 1e-3, 1e-5):
    for _ in range(40):
        c0 = 10**rng.uniform(-8, 1); wd = c0 * 10**rng.uniform(-2, 0)
        b = np.exp(-((rho - c0) / wd)**2) * rng.uniform(0.1, 10)
        worst = max(worst, ratio(b, s))
        worst_nocap = max(worst_nocap, ratio(b, s, capacity=False))
    bopt = np.minimum(1.0, rho**2 / s**2) / rho**2
    worst = max(worst, ratio(bopt, s))
claim("(15) capacity ratio <= sqrt(4/3) uniformly in s (Cauchy-Schwarz extremal)", worst <= math.sqrt(4 / 3) * 1.01, f"worst={worst:.4f}, sqrt(4/3)={math.sqrt(4/3):.4f}")
control("(15) without z-capacity the ratio stays <= 10", worst_nocap <= 10, f"worst_nocap={worst_nocap:.3g}")


# (c) slab inequality --------------------------------------------------------
def slab_ratio(Cmax, trials=60):
    worst = 0.0
    dt = 2e-5 if Cmax < 100 else 2e-6
    t = np.arange(0.0, 1.0, dt)
    for k in range(trials):
        # piecewise-constant c(t) in [0,Cmax]
        knots = rng.uniform(0.5 * Cmax if k == 0 else 0, Cmax, 20)
        c = knots[np.minimum((t * 20).astype(int), 19)]
        Y = rng.normal(size=3) * rng.uniform(0.01, 1); V = rng.normal(size=3) * rng.uniform(0.01, 3)
        if k == 0:
            V = -2.0 * Y                      # radial orbit: passes through the centre
        ys = np.empty((t.size, 3)); vs = np.empty((t.size, 3))
        for i in range(t.size):          # symplectic Euler
            V = V - c[i] * Y * dt; Y = Y + V * dt
            ys[i] = Y; vs[i] = V
        r = np.linalg.norm(ys, axis=1); w = np.einsum("ij,ij->i", ys, vs) / np.maximum(r, 1e-300)
        for aa in (1e-3, 1e-2, 1e-1):
            val = np.sum(np.abs(w) * (r <= aa)) * dt / aa
            worst = max(worst, val)
    return worst


s1 = slab_ratio(25.0, trials=30)
claim("(12) slab: int_{r<=a}|w|dt <= C a with C=O(1) for 0<=c<=25", s1 < 12, f"max ratio={s1:.3f}")
s2 = slab_ratio(1.0e4, trials=6)
control("(12) slab with unbounded c (c<=1e4): ratio still < 12", s2 < 12, f"max ratio={s2:.3f}")


# (d) incidence with twist ---------------------------------------------------
def esetmeasure(th0, a, v):
    """measure of e in [0,1] with dist(th0 + a(1 - v^2 e), 2 pi Z) <= s ; vectorised over th0."""
    lo = th0 + a - a * v**2; hi = th0 + a          # phase range as e goes 1 -> 0
    def F(x):                                         # measure of [-inf,x] cap U_k [2pi k - s, 2pi k + s] relative
        k = np.floor((x + S) / (2 * math.pi))
        rem = np.clip(x + S - 2 * math.pi * k, 0, 2 * S)
        return k * 2 * S + rem
    if v == 0:
        return (np.abs((th0 + a + math.pi) % (2 * math.pi) - math.pi) <= S).astype(float)
    return (F(hi) - F(lo)) / (a * v**2)


worst_ratio, worst_ctrl = 0.0, 0.0
for v in (0.05, 0.2, 1.0):
    for S in (1e-2, 1e-3):
        for lamb in (0.3, 0.01):
            th0 = np.linspace(-lamb * S, lamb * S, 4001)
            for a in list(range(1, 60)) + list(np.geomspace(60, 3e4, 40)):
                M = np.mean(esetmeasure(th0, float(a), v)) * 2 * lamb * S
                pred = lamb * S**2 * (1 + 1 / (a * v**2))
                worst_ratio = max(worst_ratio, M / pred)
            # control: no twist, resonant lag a = 2 pi k
            for k in (1, 7, 50):
                a = 2 * math.pi * k
                M = np.mean(esetmeasure(th0, a, 0.0)) * 2 * lamb * S
                pred = lamb * S**2 * (1 + 1 / (a * v**2))
                worst_ctrl = max(worst_ctrl, M / pred)
# analytic: M <= 2 lam s (s/pi + 2 s/(a v^2)) <= 4 lam s^2 (1 + 1/(a v^2))
claim("(20) repeated-hit pair measure <= C lam s^2(1+1/(a v^2)), C=4 (derived)", worst_ratio <= 4.0, f"worst ratio={worst_ratio:.3f}")
control("(20) same bound (C=4) for a flow with x_e=0 (no twist)", worst_ctrl <= 4.0, f"worst ratio={worst_ctrl:.3g}")
finish("t03 continuous_work geometry numerics")
