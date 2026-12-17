#!/usr/bin/env python3
"""Independent falsification checks for slow_band (paper/main.tex).

Covers the mechanisms that carry the unconditional results:
  Thm 1   : frozen-potential ramp response (Lemma 4), central passage (Lemma 5), d^{4/5} cutoff,
            measurement multiplier m(lambda), "QB=0 bounded => constant";
  Thm 6   : Lambda calculus, work estimate and sharpness of the logarithm, rigid alignment;
  Cor 7   : dyadic summability threshold p>3/2 and log endpoint b0>5/2;
  Thm 8   : sqrt(beta) vertical difference at the resonant apocenter, Lemma 10 sublevel,
            modulus nu>1/2 for the vacuum harmonics;
  Thm 14/15: averaging identities (diag)/(filter) and signs, exponent arithmetic, (narrow);
  Thm 16  : dyadic consequence and the test field L h# != 0;
  App A   : 4 pi rho <= 3 U'/r on Lane-Emden, -D^2 p1 identity.
Every check that can fail has a control that must fail.
"""
import math
import sys
import warnings
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
from scipy.integrate import IntegrationWarning, quad, solve_ivp

warnings.filterwarnings("ignore", category=IntegrationWarning)

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def slope(xs, ys):
    return float(np.polyfit(np.log(np.asarray(xs, float)), np.log(np.asarray(ys, float)), 1)[0])


def cquad(f, a, b, **kw):
    re = quad(lambda x: f(x).real, a, b, limit=500, **kw)[0]
    im = quad(lambda x: f(x).imag, a, b, limit=500, **kw)[0]
    return re + 1j * im


rng = np.random.default_rng(20261215)
print("slow_band independent checks; numpy", np.__version__)

# ---------------------------------------------------------------- Thm 1 / Lemma 4
print("\n== Lemma 4: frozen ramp response and the cutoff psi")
# scalar model of one orbital harmonic: S_U(v) = exp(i w v), K(v)b = -d/dv S(v) P V; ramp identity
# int_0^s u K(s-u) du = s PV - int_0^s S(v) PV dv, then pairing with -psi' gives PV - Pi PV.
psi_hat_support = 0.8          # psi_hat supported in (-0.8, 0.8), equal to one on [-0.4, 0.4]


def bump(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(-1.0 / (1 - x[m] ** 2))
    return out


def smooth_step(t):
    t = np.clip(np.asarray(t, float), 0.0, 1.0)
    a = np.where(t > 0, np.exp(-1.0 / np.maximum(t, 1e-300)), 0.0)
    b = np.where(t < 1, np.exp(-1.0 / np.maximum(1 - t, 1e-300)), 0.0)
    return a / (a + b)


def psi_hat(lam):
    # smooth, even, = 1 on [-0.4,0.4], 0 outside (-0.8,0.8)
    return smooth_step((0.8 - np.abs(np.asarray(lam, float))) / 0.4)


lam_grid = np.linspace(-0.8, 0.8, 801)
ph = psi_hat(lam_grid)
s_grid = np.linspace(-150, 150, 6001)
ds = s_grid[1] - s_grid[0]
dl = lam_grid[1] - lam_grid[0]
psi = (np.cos(np.outer(s_grid, lam_grid)) @ ph) * dl / (2 * np.pi)       # even real Schwartz
dpsi = np.gradient(psi, ds)


def ramp_pair(w):
    # -int psi'(s) [ s - int_0^s e^{i w v} dv ] ds ; for w=0 the bracket vanishes identically
    if w == 0:
        br = np.zeros_like(s_grid, dtype=complex)
    else:
        br = s_grid - (np.exp(1j * w * s_grid) - 1) / (1j * w)
    return -np.sum(dpsi * br) * ds


for w in (1.0, 2.3):
    val = ramp_pair(w)
    check(f"ramp response at harmonic frequency {w} (outside supp psi_hat) gives 1 - Pi = 1",
          abs(val - 1) < 2e-3, f"{val:.5f}")
val0 = ramp_pair(0.0)
check("ramp response on the orbital mean (w=0) is 0, so the operator is P(1-Pi)V", abs(val0) < 1e-12)
for w in (0.6,):
    val = ramp_pair(w)
    pred = 1 - float(psi_hat(np.array([w]))[0])
    check(f"control: harmonic {w} inside supp psi_hat leaks (1 - psi_hat(w) != 1)",
          abs(val - pred) < 5e-3 and abs(val - 1) > 0.05, f"{val:.4f} vs 1-psi_hat={pred:.4f}")
fe = -np.sum(dpsi * np.exp(1j * 1.0 * s_grid)) * ds
check("free term: -int psi'(s) e^{i w s} ds = 0 for |w| beyond the band (truncated-grid accuracy 1e-5)",
      abs(fe) < 1e-5, f"{abs(fe):.2e}")

print("\n== Lemma 5 (central passage): int_S r^{-1/2} <= C sigma^{-1/2} |S|^{1/2}")
# 3D harmonic-like flow x'' = -x (|xdd| <= |x|), unit time window, S = {r < y} (worst sets are sublevels)
from scipy.optimize import brentq as _brentq


def passage_ratio(x0, v0):
    # exact sublevel integrals for x(t) = x0 cos t + v0 sin t on [0,1]; S = {r < y} is the worst set of its size
    rf = lambda t: float(np.linalg.norm(x0 * math.cos(t) + v0 * math.sin(t)))
    a_, b_, c_ = x0 @ x0, x0 @ v0, v0 @ v0
    # r^2 = (a+c)/2 + (a-c)/2 cos2t + b sin2t ; critical points where tan 2t = 2b/(a-c)
    t0 = 0.5 * math.atan2(2 * b_, a_ - c_)
    crit = sorted({t for t in (t0 + j * math.pi / 2 for j in range(-4, 5)) if 0 < t < 1})
    brk = [0.0] + crit + [1.0]
    sig = math.sqrt(a_ + c_)                      # conserved, and <= |x|+|v| at every time
    rmin = min(rf(t) for t in brk)
    worst_ = 0.0
    for y in rmin * np.geomspace(1.0001, 1e6, 25):
        pieces = []
        for lo_, hi_ in zip(brk[:-1], brk[1:]):
            flo, fhi = rf(lo_) - y, rf(hi_) - y
            if flo < 0 and fhi < 0:
                pieces.append((lo_, hi_))
            elif flo < 0 <= fhi:
                pieces.append((lo_, _brentq(lambda t: rf(t) - y, lo_, hi_, xtol=1e-15)))
            elif fhi < 0 <= flo:
                pieces.append((_brentq(lambda t: rf(t) - y, lo_, hi_, xtol=1e-15), hi_))
        meas = sum(b - a for a, b in pieces)
        if meas <= 0:
            continue
        integ = sum(quad(lambda t: rf(t) ** -0.5, a, b, limit=200, epsrel=1e-10)[0] for a, b in pieces)
        worst_ = max(worst_, integ / (sig ** -0.5 * math.sqrt(meas)))
    return worst_


worst = 0.0
for _ in range(300):
    sig = 10 ** rng.uniform(-4, 0)
    x0 = rng.normal(size=3)
    v0 = rng.normal(size=3)
    scale = sig / (np.linalg.norm(x0) + np.linalg.norm(v0))
    x0 *= scale * 10 ** rng.uniform(-9, 0)
    v0 *= scale
    worst = max(worst, passage_ratio(x0, v0))
check("ratio int_S r^{-1/2} / (sigma^{-1/2}|S|^{1/2}) uniformly bounded over 300 random passages",
      worst < 10, f"max ratio {worst:.3f}")
# path reaching the central phase point: x = t^2 e, v = 2t e (|xdd| = 2 is not <= C|x|): int_eps^1 t^{-1} dt
ctrl = [quad(lambda t: (t * t) ** -0.5, 10.0 ** -j, 1)[0] for j in (3, 6, 9)]
check("control: a path into the central phase point (sigma=0) has int r^{-1/2} unbounded (log)",
      ctrl[2] - ctrl[1] > 6 and ctrl[1] - ctrl[0] > 6, f"{np.round(ctrl, 2)}")

ds_ = np.logspace(-8, -2, 13)
opt = [min(b + b ** -0.25 * d for b in np.logspace(-12, 0, 6001)) for d in ds_]
check("central cutoff: min_b (b + b^{-1/4} d) ~ d^{4/5}", abs(slope(ds_, opt) - 0.8) < 0.01,
      f"slope {slope(ds_, opt):.4f}")

print("\n== measurement multiplier m = (1 - chi_hat(lam/h))/(1 - rho_hat(lam))")
tg = np.linspace(-1, 1, 2001)
rho_t = bump(tg)
rho_t /= np.sum(rho_t) * (tg[1] - tg[0])
lams = np.linspace(0.05, 60, 6000)
rho_hat = (np.cos(np.outer(lams, tg)) @ rho_t) * (tg[1] - tg[0])
check("smooth even positive-near-zero rho: 1 - rho_hat(lam) > 0 off zero",
      np.min(1 - rho_hat) > 0, f"min over [0.05,60] {np.min(1-rho_hat):.3e}")
check("1 - rho_hat ~ lam^2 * (second moment)/2 near zero",
      abs((1 - rho_hat[0]) / (0.05 ** 2 / 2) - np.sum(rho_t * tg ** 2) * (tg[1] - tg[0])) < 1e-3)
rho_ctrl_hat = np.cos(lams)       # rho = (delta_1 + delta_{-1})/2 is not positive near zero
check("control: two-point rho has 1 - rho_hat = 0 at lam = 2 pi, the multiplier is unbounded and "
      "QB=0 admits the nonconstant bounded solution cos(2 pi t)",
      np.min(1 - rho_ctrl_hat) < 1e-4)
Bt = lambda t: np.cos(2 * np.pi * t)
qb = Bt(0.3) - 0.5 * (Bt(1.3) + Bt(-0.7))
check("  (control verified directly: Q cos(2 pi t) = 0)", abs(qb) < 1e-12)
lam0 = 2 * np.pi
qbs = 1 - (np.cos(lam0 * tg) @ rho_t) * (tg[1] - tg[0])
check("smooth rho: Q cos(2 pi t) = (1 - rho_hat(2pi)) cos != 0, so bounded QB=0 forces B const",
      qbs > 0.05, f"1 - rho_hat(2 pi) = {qbs:.4f}")

# ---------------------------------------------------------------- Thm 6
print("\n== Thm 6: Lambda(m) = [m log(e/m)]^{2/3}")
def Lam(m):
    m = np.asarray(m, float)
    assert np.all((m >= 0) & (m <= 1))
    out = np.zeros_like(m)
    pos = m > 0
    out[pos] = (m[pos] * np.log(math.e / m[pos])) ** (2 / 3)
    return out


mm = np.logspace(-12, 0, 2000)
L = Lam(mm)
check("Lambda increasing on (0,1]", np.all(np.diff(L) > 0))
check("Lambda concave on (0,1] (second differences, log grid)",
      np.all(np.diff(L) / np.diff(mm) >= 0) and np.all(np.diff(np.diff(L) / np.diff(mm)) <= 1e-12))
a_ = rng.uniform(0, 1, 20000) * rng.uniform(0, 1, 20000)
b_ = rng.uniform(0, 1, 20000) * (1 - a_)
check("Lambda subadditive for sums <= 1", np.all(Lam(a_ + b_) <= Lam(a_) + Lam(b_) + 1e-14))
x_ = rng.uniform(0, 1, 20000) ** 3
check("Lambda(a x) <= Lambda(a) Lambda(x) on [0,1]^2", np.all(Lam(a_ * x_) <= Lam(a_) * Lam(x_) * (1 + 1e-12)))
check("m <= Lambda(m)^{3/2} on [0,1] (so sum m_j <= (sum Lambda)^{3/2})", np.all(mm <= L ** 1.5 * (1 + 1e-12)))
def conv_sum(N, J):
    j = np.arange(-J, J + 1)
    return float(np.sum(Lam(0.1 * (1.0 + np.abs(j)) ** (-N))))


for N in (2, 4):
    s = [conv_sum(N, J) for J in (10 ** 4, 10 ** 5, 10 ** 6)]
    q = (s[2] - s[1]) / (s[1] - s[0])
    check(f"convolution sum_j Lambda(c(1+|j|)^-N) converges for N={N} (>3/2): decade increments shrink",
          q < 0.7, f"{np.round(s, 4)}, increment ratio {q:.3f} (predicted ~10^(1-2N/3))")
s1 = [conv_sum(1.2, J) for J in (10 ** 4, 10 ** 5, 10 ** 6)]
q1 = (s1[2] - s1[1]) / (s1[1] - s1[0])
check("control: N=1.2 < 3/2 makes the convolved Lambda-sum diverge (decade increments grow)", q1 > 1.2,
      f"{np.round(s1, 2)}, increment ratio {q1:.3f}")

# work estimate with the cut y = m^{1/3}
ms = np.logspace(-15, -1, 15)
work = ms ** (2 / 3) + ms ** (2 / 3) * (1 + np.abs(np.log(ms ** (1 / 3)))) ** (2 / 3)
rat = work / Lam(ms)
check("work bound y^2 + m^{2/3}(1+|log y|)^{2/3} at y=m^{1/3} is O(Lambda(m))", np.max(rat) < 3,
      f"max ratio {np.max(rat):.3f}")

print("\n== Thm 6 logarithm is attained by the synthetic test field (height=width=d^2/r_t on an outward leg)")


def phi_b(s):
    return np.exp(-1.0 / np.maximum(1 - 4 * s ** 2, 1e-300)) * (np.abs(s) < 0.5) * math.e


nphi2 = quad(lambda s: phi_b(np.array([s]))[0] ** 2, -0.5, 0.5)[0]
res = []
for d in (1e-2, 3e-3, 1e-3, 3e-4, 1e-4, 3e-5):
    # leg r_t = t on [2d, 1]; ||B(t)||_X^2 = int (d^2/t)^2 phi((r-t) t/d^2)^2 r^2 dr
    def Xnorm2(t):
        wdt = d * d / t
        return quad(lambda r: (wdt * phi_b(np.array([(r - t) / wdt]))[0]) ** 2 * r * r,
                    t - wdt / 2, t + wdt / 2, epsabs=0, epsrel=1e-10)[0]
    ts = np.geomspace(2 * d, 1, 400)
    vals = np.array([Xnorm2(t) for t in ts])
    L2 = np.trapezoid(vals, ts)
    m = math.sqrt(L2)
    wk = d * d * math.log(1 / (2 * d))         # int_{2d}^1 (d^2/t) dt (unit speed, phi(0)=1)
    res.append((d, L2 / (d ** 6 * nphi2 * math.log(1 / (2 * d))), wk / float(Lam(np.array([m]))[0]),
                wk / m ** (2 / 3)))
for d, a1, a2, a3 in res:
    print(f"   d={d:.0e}: L2_tX^2/(d^6 log)={a1:.4f}  work/Lambda(m)={a2:.4f}  work/m^(2/3)={a3:.4f}")
r2 = np.array([x[2] for x in res])
r3 = np.array([x[3] for x in res])
check("squared L^2_t X norm ~ d^6 log(1/d)", all(abs(x[1] - 1) < 0.02 for x in res))
check("work / Lambda(m) stays bounded above and below (log order attained)",
      r2.max() / r2.min() < 1.25 and r2.min() > 0.2, f"range [{r2.min():.3f},{r2.max():.3f}]")
check("control: work / m^{2/3} grows (Lambda cannot drop its logarithm)",
      np.all(np.diff(r3) > 0) and r3[-1] / r3[0] > 1.4, f"{r3[0]:.3f} -> {r3[-1]:.3f}")

print("\n== rigid alignment: angular average of the translated cross term")
sgrid = np.linspace(1e-9, 200, 2_000_001)
sinc_min = float(np.min(np.sin(sgrid) / sgrid))
check("sin(s)/s >= -1/pi", sinc_min >= -1 / math.pi, f"min {sinc_min:.5f} vs -1/pi={-1/math.pi:.5f}")
cst = (1 - 1 / math.pi) / 2
worst = np.inf
kk = np.linspace(0.01, 20, 3000)
dk = kk[1] - kk[0]
for _ in range(400):
    a1 = rng.normal(size=kk.size) * np.exp(-kk * rng.uniform(0.1, 1))
    a2 = rng.normal(size=kk.size) * np.exp(-kk * rng.uniform(0.1, 1)) + rng.uniform(-1, 1) * a1
    base = np.sum((a1 - a2) ** 2 * kk ** 2) * dk
    for y in (0.1, 0.7, 2.0, 5.0, 30.0):
        sc = np.sin(kk * y) / (kk * y)
        tr = np.sum((a1 ** 2 + a2 ** 2 - 2 * a1 * a2 * sc) * kk ** 2) * dk
        worst = min(worst, tr / base)
check("||f1 - tau_y f2||^2 >= (1-1/pi)/2 ||f1-f2||^2 for centred radial fields (random)",
      worst >= cst, f"min ratio {worst:.4f} >= {cst:.4f}")
check("control: the constant cannot be 1 (translation can reduce the distance)", worst < 0.999,
      f"min ratio {worst:.4f}")

# ---------------------------------------------------------------- Cor 7
print("\n== Cor 7: block cost N Lambda(C0 N^-p) summable iff p>3/2; log endpoint b0>5/2")


def lamf(x):
    return (x * math.log(math.e / x)) ** (2 / 3)


for p, expect in ((1.6, True), (1.5, False), (1.4, False)):
    terms = [2.0 ** i * lamf(2.0 ** (-i * p)) for i in range(1, 600)]
    q = terms[-1] / terms[-2]
    ok = (q < 1 and abs(q - 2 ** (1 - 2 * p / 3)) < 2e-3) if expect else (terms[-1] >= terms[300])
    check(f"p={p}: dyadic terms {'decay geometrically (ratio 2^(1-2p/3))' if expect else 'do not decay (control)'}",
          ok, f"last ratio {q:.5f}, 2^(1-2p/3)={2 ** (1 - 2 * p / 3):.5f}")
for b0, expect in ((3.0, True), (2.5, False), (2.0, False)):
    # asymptotic power of i in the i-th dyadic term, computed in logs to avoid underflow
    ii = np.geomspace(1e3, 1e7, 9)
    lx = -1.5 * ii * math.log(2) - b0 * np.log(1 + ii * math.log(2))
    lterm = ii * math.log(2) + (2 / 3) * (lx + np.log(1 - lx))
    pw = slope(ii, np.exp(lterm - lterm.min()))
    pred = -2 * (b0 - 1) / 3
    ok = (pw < -1 - 0.1) if expect else (pw >= -1 - 1e-3)
    check(f"p=3/2, b0={b0}: dyadic terms ~ i^{pred:.3f} ({'summable' if expect else 'not summable, control'})",
          ok and abs(pw - pred) < 0.02, f"fitted {pw:.4f}")

# ---------------------------------------------------------------- Thm 8 / Lemma 10
print("\n== Thm 8: the sqrt(beta) density difference at the resonant radial apocenter")
I_exact = math.pi * (math.sqrt(2) - 1) * complex(math.cos(math.pi / 4), math.sin(math.pi / 4))
I_num = cquad(lambda x: math.sqrt(x) * (1 / (x + 1j) - 1 / (x + 2j)), 0, np.inf)
check("int_0^inf x^{1/2}(1/(x+i) - 1/(x+2i)) dx = pi(sqrt2-1)e^{i pi/4}", abs(I_num - I_exact) < 1e-7,
      f"num {I_num:.8f}")
xs = np.logspace(-6, 6, 20001)
check("real part of the integrand 3x^{3/2}/((x^2+1)(x^2+4)) > 0",
      np.all((np.sqrt(xs) * (1 / (xs + 1j) - 1 / (xs + 2j))).real > 0))
check("control: equal shifts give zero", abs(cquad(lambda x: math.sqrt(x) * (1 / (x + 2j) - 1 / (x + 2j)), 0, 50)) == 0)

# model of the m=n term: y = n(omega0 - omega) = d(mu) u + e u^2, measure pi sqrt(u) du dmu,
# numerator N(u) at the apocenter u=0; density difference rho(lambda+i beta) - rho(lambda+2 i beta)
dmu = lambda mu: 1.0 + 0.4 * mu ** 2
e2 = 0.3
U = 0.5


def u_of_y(y, d):
    return (-d + np.sqrt(d * d + 4 * e2 * y)) / (2 * e2)


def density_diff(beta, Nfun):
    # -int dmu int_0^U N(u) pi sqrt(u) du [1/(y+i beta) - 1/(y+2 i beta)], substitute y = beta x
    def inner(mu):
        d = dmu(mu)
        Y = d * U + e2 * U * U

        def f(x):
            y = beta * x
            u = u_of_y(y, d)
            dudy = 1.0 / (d + 2 * e2 * u)
            return Nfun(u) * math.pi * math.sqrt(u) * dudy * beta * (1 / (y + 1j * beta) - 1 / (y + 2j * beta))
        Xm = Y / beta
        pts = [0.0] + list(np.geomspace(1e-3, Xm, 30))
        tot = 0
        for a, b in zip(pts[:-1], pts[1:]):
            tot += cquad(f, a, b, epsabs=1e-15, epsrel=1e-10)
        return tot
    nodes, wts = np.polynomial.legendre.leggauss(24)
    return -sum(w * inner(m) for m, w in zip(nodes, wts))


betas = np.array([1e-2, 1e-3, 1e-4, 1e-5, 1e-6])
N0 = 0.5 - 0.2j
dd = np.array([density_diff(b, lambda u: N0 + 0.0 * u) for b in betas])
pred = -math.pi * N0 * quad(lambda m: dmu(m) ** -1.5, -1, 1)[0] * I_exact
print("   Delta/sqrt(beta):", np.round(dd / np.sqrt(betas), 5), " predicted limit", np.round(pred, 5))
check("|Delta| ~ beta^{1/2} (nonzero N at the apocenter)", abs(slope(betas, np.abs(dd)) - 0.5) < 0.03,
      f"slope {slope(betas, np.abs(dd)):.4f}")
check("Delta/sqrt(beta) -> -pi N int d^{-3/2} * pi(sqrt2-1)e^{i pi/4}", abs(dd[-1] / math.sqrt(betas[-1]) - pred) < 0.01 * abs(pred),
      f"rel err {abs(dd[-1]/math.sqrt(betas[-1]) - pred)/abs(pred):.2e}")
ddc = np.array([density_diff(b, lambda u: u) for b in betas])
check("control: numerator vanishing at the apocenter (N ~ u) gives o(sqrt beta), no obstruction",
      slope(betas, np.abs(ddc)) > 0.9, f"slope {slope(betas, np.abs(ddc)):.4f}")

print("\n== Lemma 10: sublevel sets of the vacuum mismatch D_m(mu)")
mu = np.linspace(-1, 1, 4_000_001)
dmu_ = mu[1] - mu[0]
ys = np.logspace(-5, -1.5, 8)
for name, D, expect in (("tangency A0+A1=0: D = A1 mu^2 (worst case of the lemma)", 0.7 * mu ** 2, 0.5),
                        ("transversal zero", 0.9 * (mu - 0.3), 1.0),
                        ("control: flat zero D = mu^4 (second derivative vanishes)", mu ** 4, 0.25)):
    meas = [np.count_nonzero(np.abs(D) < y) * dmu_ for y in ys]
    sl = slope(ys, meas)
    good = sl >= 0.5 - 0.02
    if "control" in name:
        check(name + ": exponent < 1/2", sl < 0.4, f"exponent {sl:.3f}")
    else:
        check(name + ": |{|D|<y}| <= C sqrt(y)", good and abs(sl - expect) < 0.03, f"exponent {sl:.3f}")

print("\n== Thm 8, m>n vacuum harmonics: modulus of int (x - D(mu))_+^{k-1} dmu is |x|^nu with nu>1/2")
xs_ = np.logspace(-6, -2, 9)
nodes, wts = np.polynomial.legendre.leggauss(400)


def Gint(x, k, D):
    # integrate over mu in [-1,1] by splitting at the roots of x = D(mu) (symmetric D)
    tot = 0.0
    for a, b in ((-1, 0), (0, 1)):
        f = lambda m: max(x - D(m), 0.0) ** (k - 1)
        brk = []
        if x > 0:
            if D is Dq:
                rr = math.sqrt(x / 0.7)
            else:
                rr = x ** 0.25
            if a < (rr if b > 0 else -rr) < b:
                brk.append(rr if b > 0 else -rr)
        pts = [a] + brk + [b]
        for p0, p1 in zip(pts[:-1], pts[1:]):
            tot += quad(f, p0, p1, limit=200, epsabs=1e-16, epsrel=1e-11)[0]
    return tot


Dq = lambda m: 0.7 * m * m - 0.0      # tangent to the vacuum at mu=0
Dc = lambda m: m ** 4
for k in (1.1, 1.5, 2.5):
    g0 = Gint(0.0, k, Dq)
    mod = [abs(Gint(x, k, Dq) - g0) for x in xs_]
    nu = slope(xs_, mod)
    nu_pred = min(1.0, k - 0.5)
    check(f"k={k}: modulus exponent {nu:.3f} >= min(1, alpha+1/2)-eps > 1/2", nu > 0.5 and nu > nu_pred - 0.05,
          f"predicted {nu_pred:.2f}")
    # Cauchy kernel difference cost O(beta^nu) = o(sqrt beta)
k = 1.1
g0 = Gint(0.0, k, Dc)
modc = [abs(Gint(x, k, Dc) - g0) for x in xs_]
nuc = slope(xs_, modc)
check("control k=1.1 with a flat vacuum contact D=mu^4: modulus exponent < 1/2 (Lemma 10 is needed)",
      nuc < 0.45, f"exponent {nuc:.3f} (predicted k-1+1/4 = 0.35)")

# ---------------------------------------------------------------- Thm 14/15 averaging identities
print("\n== Thm 14 (diag) and Thm 15 (filter): angle/phase averaging identities and signs")
Om, OmE = 1.3, -0.7
Acoef = {1: 0.8, 2: 0.5, 3: -0.3, 4: 0.2, 6: 0.15, 8: -0.1}
Vcoef = {m: -a / (m * Om) for m, a in Acoef.items()}
A = lambda th: sum(a * np.sin(m * th) for m, a in Acoef.items())
dA = lambda th: sum(m * a * np.cos(m * th) for m, a in Acoef.items())
Vb = lambda th: 0.37 + sum(v * np.cos(m * th) for m, v in Vcoef.items())
uu = np.linspace(-6, 6, 6001)
du = uu[1] - uu[0]
phi_odd = uu * np.exp(-uu ** 2)
Dphi = lambda xi: np.sum(phi_odd * np.sin(xi * uu)) * du
th = np.linspace(0, 2 * np.pi, 512, endpoint=False)
G = np.array([np.sum(phi_odd * A(t + Om * uu)) * du for t in th])
TH, LA = np.meshgrid(th, th, indexing="ij")
avg = np.mean(Vb(TH - LA) * dA(TH + LA) * G[:, None])
lhs = OmE * avg
rhs = 0.25 * OmE * sum(m * Vcoef[m] * Acoef[m] * Acoef.get(2 * m, 0.0) * Dphi(2 * m * Om) for m in Acoef)
check("I'(0) = (1/4) Omega_E sum m V_m A_m A_2m D_phi(2 m Omega)", abs(lhs - rhs) < 1e-10, f"{lhs:.6e} vs {rhs:.6e}")
phi_even = np.exp(-uu ** 2)
Ge = np.array([np.sum(phi_even * A(t + Om * uu)) * du for t in th])
avg_e = OmE * np.mean(Vb(TH - LA) * dA(TH + LA) * Ge[:, None])
check("control: even pulse profile gives I'(0)=0 (the oddness of phi is used)", abs(avg_e) < 1e-12, f"{avg_e:.1e}")
# sign: only m=1 term with A1,A2>=0, D_phi>=0 -> positive
term1 = 0.25 * OmE * 1 * (-(0.8 ** 2) / Om) * 0.5 * 1.0
check("single m=1 term with A1,A2>0, D_phi>0, Omega_E<0 is strictly positive", term1 > 0)
# (filter): average of sin(2m(theta - Omega t)) against cos-series V gives -sin(2 m Omega t) V_2m / 2
for m in (1, 2, 3):
    t0 = 0.37
    av = np.mean(np.sin(2 * m * (th - Om * t0)) * Vb(th))
    pr = -np.sin(2 * m * Om * t0) * Vcoef.get(2 * m, 0.0) / 2
    check(f"(filter) averaging sign/factor, m={m}", abs(av - pr) < 1e-12, f"{av:.3e} vs {pr:.3e}")

# ---------------------------------------------------------------- Thm 15 arithmetic
print("\n== Thm 15 exponent bookkeeping (exact rationals)")
th0 = Fr(41, 100)
Y = Fr(3, 50)
sigma = Fr(5, 4) * th0
check("sigma = 5 theta0/4 > 1/2 (needed for int (1+x^2)^-sigma < inf)", sigma > Fr(1, 2), f"sigma={sigma}")
e1 = Fr(1) + Fr(1, 2) - Y / 2
e2_ = Fr(1) + th0 + Y
check("T y^{1/2} sqrt T  and  T^{1+theta0} y^{-1} both equal T^{147/100}", e1 == Fr(147, 100) and e2_ == Fr(147, 100),
      f"{e1}, {e2_}")
check("sqrt T * sqrt T = T is dominated", Fr(1) < Fr(147, 100))
ratio_exp = Fr(147, 100) - 1 + Fr(1, 2)        # eps^2 T^147/100 / (eps T^-1/2) with eps = T^{-1-q}
check("relative cost eps T^{197/100} = T^{97/100 - q}", ratio_exp == Fr(97, 100), f"exponent before q: {ratio_exp}")
check("y = T^{-3/50} is the balancing cut (1-2 theta0)/3", Y == (1 - 2 * th0) / 3)
# Hoelder exponents in (outX)
check("Hoelder in time: weights (1-th0)/2 + th0/2 + 1/2 = 1", (1 - th0) / 2 + th0 / 2 + Fr(1, 2) == 1)
best = min(((Fr(1) + t + (1 - 2 * t) / 3 - Fr(1, 2)), t) for t in [Fr(2, 5) + Fr(j, 1000) for j in range(1, 100)])
check("optimising theta0 -> 2/5 only improves the threshold to 29/30 (no optimal claim made)",
      abs(float(Fr(1) + Fr(2, 5) + Fr(1, 15) - Fr(1, 2)) - 29 / 30) < 1e-15 and best[0] > Fr(29, 30),
      f"best on grid {float(best[0]):.5f}")
check("k-range where lost powers coexist with (kernelL2): min(1,k-1/2) > 97/100 iff k > 147/100",
      all((min(1, kk_ - 0.5) > 0.97) == (kk_ > 1.47) for kk_ in np.linspace(1.01, 3.49, 249)))
from scipy.special import gamma as Gam
sg = float(sigma)
full = math.sqrt(math.pi) * Gam(sg - 0.5) / (2 * Gam(sg))
part = quad(lambda t: math.cos(t) ** (2 * sg - 2), 0, math.atan(1e8), limit=500)[0]   # x = tan t
check("int_0^inf (1+x^2)^{-41/80} dx = sqrt(pi)Gamma(sigma-1/2)/(2Gamma(sigma)) finite",
      math.isfinite(full) and abs(part - full) < 0.05 * full, f"closed {full:.3f}, partial to 1e8 {part:.3f}")
check("control sigma=1/2: int_0^X (1+x^2)^{-1/2} = asinh X diverges",
      math.asinh(1e12) - math.asinh(1e6) > 13)
# (narrow): int_{a<=...} c a^{-1/2} da with c <= min(1, y^2/a)
yy = np.logspace(-6, -1, 11)
# substitute a = s^2:  int_0^1 min(1,y^2/a) a^{-1/2} da = 2 int_0^1 min(1, y^2/s^2) ds = 4y - 2y^2
# split at the kink s = y and use s = y e^u on the tail (plain quad on y^2/s^2 loses mass for y < 1e-4)
nar = np.array([2 * (y + quad(lambda u: y * math.exp(-u), 0, math.log(1 / y))[0]) for y in yy])
check("(narrow): int_0^1 min(1,y^2/a) a^{-1/2} da = 4y - 2y^2 <= 4y (current gains y^{1/2})",
      np.max(np.abs(nar - (4 * yy - 2 * yy ** 2)) / yy) < 1e-8 and abs(slope(yy, nar) - 1) < 0.03,
      f"slope {slope(yy, nar):.4f}")
check("control: without the small-angular-momentum constraint (c<=1 only) there is no gain in y",
      abs(quad(lambda a: a ** -0.5, 0, 1)[0] - 2) < 1e-10)

# ---------------------------------------------------------------- Thm 16
print("\n== Thm 16: delayed discrepancy and the dyadic consequence")
for p in (1.51, 1.6, 2.0):
    # c' delta1 N^{-3/2} > C0 N^{-p}  iff  log2 N > log2(C0/(c' delta1)) / (p - 3/2): finite crossover
    cross = math.log2(50.0 / 1e-3) / (p - 1.5)
    check(f"p={p}: lower bound c' delta1 N^-3/2 exceeds C0 N^-p beyond a finite dyadic scale",
          math.isfinite(cross), f"log2 N* = {cross:.1f} for C0/(c' delta1) = 5e4")
check("control p=3/2: N^-3/2 vs C0 N^-3/2 never crosses when C0 >= c' delta1 (only the log refinement matters)",
      all(1e-3 * N ** -1.5 <= 50.0 * N ** -1.5 for N in 2.0 ** np.arange(4, 60)))
# test field h# = beta(E,l) sin(theta): L h# > 0 on a real orbit (isochrone, b=1)


def isochrone_orbit(E, l2, n=20000):
    U = lambda r: -1.0 / (1 + np.sqrt(1 + r * r))
    from scipy.optimize import brentq, minimize_scalar
    W = lambda r: 2 * (E - U(r)) - l2 / r ** 2
    rm = minimize_scalar(lambda r: -W(r), bounds=(1e-6, 50), method="bounded").x
    rp = brentq(W, 1e-8, rm)
    ra = brentq(W, rm, 200)
    h = np.pi / n
    th_ = (np.arange(n) + 0.5) * h                    # midpoints: W > 0 strictly inside the turns
    r = rp + (ra - rp) * (1 - np.cos(th_)) / 2
    Wv = W(r)
    assert np.all(Wv > 0)
    dt = (ra - rp) / 2 * np.sin(th_) / np.sqrt(Wv) * h
    t = np.cumsum(dt) - dt / 2
    half = np.sum(dt)
    angle = np.pi * t / half
    return r, np.sqrt(Wv), angle


r, w, ang = isochrone_orbit(-0.3, 0.05)
prod = w * np.sin(ang)
check("w sin(theta) > 0 on the open outward leg (and by symmetry on the inward leg)",
      np.all(prod > 0) and 0 < ang.min() and ang.max() < np.pi, f"min {prod.min():.3e}")
prod_c = w * np.cos(ang)
check("control: w cos(theta) changes sign on the leg (a cos-test can make L h cancel)",
      prod_c.min() < 0 < prod_c.max())

# ---------------------------------------------------------------- App A
print("\n== App A: static inequality ingredients")
ca, cb, cc = sp.symbols("ca cb cc", real=True)
rsym = sp.Symbol("rs", positive=True)
Uexpr = ca * rsym ** 2 + cb * rsym ** 4 + cc / (1 + rsym ** 2)      # generic smooth radial potential
x1, x2, x3, v1, v2, v3 = sp.symbols("x1 x2 x3 v1 v2 v3", real=True)
R = sp.sqrt(x1 ** 2 + x2 ** 2 + x3 ** 2)
Upot = Uexpr.subs(rsym, R)
X = [x1, x2, x3]
V = [v1, v2, v3]


def Dop(g):
    return sum(V[i] * sp.diff(g, X[i]) - sp.diff(Upot, X[i]) * sp.diff(g, V[i]) for i in range(3))


p1 = sum(X[i] * V[i] for i in range(3))
lhs = -Dop(Dop(p1))
Up = sp.diff(Uexpr, rsym).subs(rsym, R)
Upp = sp.diff(Uexpr, rsym, 2).subs(rsym, R)
fourpirho = Upp + 2 * Up / R          # Poisson: Delta U = 4 pi rho
rhs = (fourpirho + Up / R) * p1
check("-D^2 p1 = (4 pi rho + U'/r) p1 (symbolic, generic radial U)", sp.simplify(sp.expand(lhs - rhs)) == 0)
check("control: the coefficient (4 pi rho + 2U'/r) is rejected",
      sp.simplify(sp.expand(lhs - (fourpirho + 2 * Up / R) * p1)) != 0)
# 4 pi rho <= 3 U'/r on Lane-Emden (decreasing density); ratio 4 pi rho/(4 pi rho + U'/r) <= 3/4


def lane_emden(n):
    def f(xi, y):
        th, dth = y
        return [dth, -max(th, 0) ** n - 2 * dth / xi]
    xi0 = 1e-6
    y0 = [1 - xi0 ** 2 / 6, -xi0 / 3]
    ev = lambda xi, y: y[0]
    ev.terminal = True
    sol = solve_ivp(f, (xi0, 50), y0, rtol=1e-12, atol=1e-14, events=ev, dense_output=True)
    xs = np.linspace(xi0, sol.t[-1] * 0.999999, 20000)
    th, dth = sol.sol(xs)
    rho = np.maximum(th, 0) ** n
    Uprime = -dth                    # m/xi^2 in units 4 pi G rho_c = 1
    return xs, rho, Uprime


for kk_ in (1.1, 1.5, 2.5, 3.4):
    xs, rho, Up_ = lane_emden(kk_ + 1.5)
    ratio = rho / (rho + Up_ / xs)
    check(f"k={kk_}: 4 pi rho/(4 pi rho + U'/r) <= 3/4 (max {ratio.max():.6f} at centre)",
          ratio.max() <= 0.75 + 1e-6 and abs(ratio[0] - 0.75) < 1e-4)
xs = np.linspace(1e-3, 3, 3000)
rho_shell = np.exp(-((xs - 1.5) / 0.2) ** 2)
mshell = np.concatenate([[0], np.cumsum(0.5 * (rho_shell[1:] * xs[1:] ** 2 + rho_shell[:-1] * xs[:-1] ** 2) * np.diff(xs))])
ratio_c = rho_shell / (rho_shell + mshell / xs ** 3)
check("control: an outward-increasing shell density violates the 3/4 bound", ratio_c.max() > 0.9,
      f"max {ratio_c.max():.3f}")

print()
if FAIL:
    print(f"SUMMARY: {len(FAIL)} FAILED: " + "; ".join(FAIL))
    sys.exit(1)
print("SUMMARY: all checks passed (controls behave as predicted)")
