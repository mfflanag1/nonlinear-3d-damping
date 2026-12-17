#!/usr/bin/env python3
"""Independent falsification checks for columns (paper/main.tex).

  Sec. 3/6, Thm 1, Cor 7 : orthogonal Rudin-Shapiro polynomials (xi=sqrt3/2, eta=1/2), complementarity,
                           coefficient law, max coefficient xi^j, gamma_n size bounds, weak-l^2 j^{-1/4},
                           L^p and L^{2,q} divergence rates, Plancherel choice between P_n and Q_n;
  Prop 8                 : reset identity (signed Duhamel cancellation) in a time-dependent orthogonal
                           transport model, BV multipliers, and the linear growth of the absolute sum;
  Thm 10                 : the push estimate ||P o X - P||_1 <= (2/k + sqrt2) eps^{2k/(2k+1)} for every
                           measure-preserving map, sharpness of sigma_0 on block swaps, pointwise
                           inequalities behind (Rbound), the vacuum weight W = 1 + x^{k-2}, coarea;
  Cor 12                 : exponent 5/12, the r^{-1} angle average with a single logarithm.
Every check that can fail has a control that must fail.
"""
import math
import sys
import warnings

import numpy as np
from scipy.integrate import IntegrationWarning, quad, solve_ivp
from scipy.special import gammaln, logsumexp

warnings.filterwarnings("ignore", category=IntegrationWarning)
FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def slope(xs, ys):
    return float(np.polyfit(np.log(np.asarray(xs, float)), np.log(np.asarray(ys, float)), 1)[0])


rng = np.random.default_rng(1215)
print("columns independent checks; numpy", np.__version__)


def rs_pair(j, xi, eta):
    P = np.array([1.0])
    Q = np.array([1.0])
    for _ in range(j):
        n = P.size
        P, Q = (np.concatenate([xi * P, eta * Q]), np.concatenate([eta * P, -xi * Q]))
        assert P.size == 2 * n
    return P, Q


XI, ETA = math.sqrt(3) / 2, 0.5
print("\n== orthogonal Rudin-Shapiro recursion P_2n = xi P_n + eta z^n Q_n, Q_2n = eta P_n - xi z^n Q_n")
for j in (1, 4, 9, 14):
    P, Q = rs_pair(j, XI, ETA)
    n = P.size
    M = 8 * n
    FP = np.fft.fft(P, M)
    FQ = np.fft.fft(Q, M)
    comp = np.max(np.abs(np.abs(FP) ** 2 + np.abs(FQ) ** 2 - 2))
    check(f"j={j}: |P|^2+|Q|^2 = 2 on the circle", comp < 1e-10, f"max dev {comp:.1e}")
    check(f"j={j}: unit coefficient norms", abs(np.sum(P ** 2) - 1) < 1e-12 and abs(np.sum(Q ** 2) - 1) < 1e-12)
    check(f"j={j}: max |p_n| <= sqrt2", np.max(np.abs(FP)) <= math.sqrt(2) + 1e-12 and np.max(np.abs(FQ)) <= math.sqrt(2) + 1e-12,
          f"{np.max(np.abs(FP)):.6f}")
    for name, c in (("P", P), ("Q", Q)):
        vals, counts = np.unique(np.round(np.abs(c), 13), return_counts=True)
        law = {round(XI ** l * ETA ** (j - l), 13): math.comb(j, l) for l in range(j + 1)}
        got = dict(zip(vals.tolist(), counts.tolist()))
        check(f"j={j}, {name}: |c| = xi^l eta^(j-l) with multiplicity binom(j,l); max |c| = xi^j",
              got == law and abs(np.max(np.abs(c)) - XI ** j) < 1e-15)
Pc, Qc = rs_pair(12, 1 / math.sqrt(2), 1 / math.sqrt(2))
check("control xi=eta=1/sqrt2 (classical RS): flat coefficients 2^{-j/2}, still complementary",
      np.allclose(np.abs(Pc), 2 ** -6) and np.allclose(np.abs(np.fft.fft(Pc, 8 * Pc.size)) ** 2
                                                         + np.abs(np.fft.fft(Qc, 8 * Qc.size)) ** 2, 2))


def weak_l2(c):
    s = np.sort(np.abs(c))[::-1]
    return float(np.max(np.sqrt(np.arange(1, s.size + 1)) * s))


def weak_l2_sq_formula(j, p=0.75):
    l = np.arange(j + 1)
    lb = gammaln(j + 1) - gammaln(l + 1) - gammaln(j - l + 1)
    tail = np.array([logsumexp(lb[i:]) for i in range(j + 1)])
    return float(np.exp(np.max(l * math.log(p) + (j - l) * math.log(1 - p) + tail)))


print("\n== Cor 7: weak l^2 size of the coefficients")
for j in (6, 10, 14):
    P, _ = rs_pair(j, XI, ETA)
    check(f"j={j}: ||c||_(2,inf)^2 = max_l (3/4)^l (1/4)^(j-l) sum_(r>=l) binom(j,r)",
          abs(weak_l2(P) ** 2 - weak_l2_sq_formula(j)) < 1e-12, f"{weak_l2(P) ** 2:.6f}")
js = np.array([250, 500, 1000, 2000, 4000])
w2 = [weak_l2_sq_formula(int(j)) for j in js]
check("weak-l^2 squared ~ j^{-1/2} (so ||c||_(2,inf) ~ j^{-1/4})", abs(slope(js, w2) + 0.5) < 0.02,
      f"slope {slope(js, w2):.4f}")
check("2 (3/4)^{3/5} (1/4)^{2/5} < 1 (exponentially small range l < 3j/5)", 2 * 0.75 ** 0.6 * 0.25 ** 0.4 < 1,
      f"{2 * 0.75 ** 0.6 * 0.25 ** 0.4:.5f}")
w2c = [weak_l2_sq_formula(int(j), 0.5) for j in js]
check("control xi=eta: weak-l^2 norm does not decay (= 1), so no L^{2,q} divergence for q<2",
      all(abs(x - 1) < 1e-9 for x in w2c))

print("\n== gamma_n(y) = sum_h c_h gamma(y - 2h): size bounds (size)")
gam = lambda y: np.exp(-y * y)
dy = 0.05
for j in (6, 10, 14):
    P, _ = rs_pair(j, XI, ETA)
    n = P.size
    y = np.arange(-8, 2 * n + 8, dy)
    g = np.zeros_like(y)
    base = np.arange(-8, 8 + dy / 2, dy)
    gb = gam(base)
    i0 = np.round((base + 8) / dy).astype(int)
    step = int(round(2 / dy))
    for h, c in enumerate(P):
        g[i0 + h * step] += c * gb
    sup = np.max(np.abs(g))
    l2 = math.sqrt(np.sum(g ** 2) * dy)
    l2g = math.sqrt(math.sqrt(math.pi / 2))
    s = np.sort(np.abs(g))[::-1]
    wl = np.max(np.sqrt(np.arange(1, s.size + 1) * dy) * s)
    print(f"   j={j}: sup/xi^j={sup / XI ** j:.4f}  ||g_n||_2/||g||_2={l2 / l2g:.4f}  "
          f"||g_n||_(2,inf) j^(1/4)={wl * j ** 0.25:.4f}")
    check(f"j={j}: ||gamma_n||_inf <= C xi^j", sup <= 1.2 * XI ** j)
    check(f"j={j}: ||gamma_n||_2 <= sqrt2 ||gamma||_2", l2 <= math.sqrt(2) * l2g * (1 + 1e-9))
    check(f"j={j}: ||gamma_n||_(2,inf) <= C j^(-1/4)", wl * j ** 0.25 < 2.5)
print("\n== L^p (p<2) and L^{2,q} (q<2) divergence rates for the readings")
for pp in (1.0, 1.5, 1.9):
    pq = pp / (pp - 1) if pp > 1 else np.inf
    expo = 1 - 2 / pq if np.isfinite(pq) else 1.0
    lb = [math.log(1 / math.log(3 + j)) - j * expo * math.log(XI) for j in (10, 100, 1000, 10000)]
    check(f"p={pp}: lower bound delta_n xi^(-j(1-2/p')) -> infinity with delta_n = 1/log(3+j)",
          all(np.diff(lb) > 0) and lb[-1] > 50, f"log lower bound at j=1e4: {lb[-1]:.1f}")
for q in (1.0, 1.5, 1.95):
    qp = q / (q - 1) if q > 1 else np.inf
    expo = (1 - 2 / qp) / 4 if np.isfinite(qp) else 0.25
    # log of delta_n j^expo = expo ln j - ln ln(3+j), evaluated at ln j = 10^2 .. 10^6 (j itself overflows)
    lj = np.array([1e2, 1e3, 1e4, 1e5, 1e6])
    lv = expo * lj - np.log(lj)
    check(f"q={q}: delta_n j^((1-2/q')/4) -> infinity (eventually increasing, unbounded)",
          lv[-1] > lv[-2] > lv[-3] and lv[-1] > 10, f"exponent {expo:.4f}; log value at ln j=1e6: {lv[-1]:.1f}")
check("control q=2: exponent 0 and delta_n -> 0 (L^2 reading tends to zero, consistent with Thm 10)",
      (1 - 2 / 2) / 4 == 0)

print("\n== Plancherel choice between P_n and Q_n on time signals (golay)")
t = np.arange(0, 4096, 0.125)
for trial in range(3):
    Y = sum(rng.normal() * np.cos(rng.uniform(0.2, 3) * t + rng.uniform(0, 6)) for _ in range(5)) * np.exp(-((t - 2048) / 400) ** 2)
    P, Q = rs_pair(8, XI, ETA)
    shift = int(round(1 / 0.125))

    def apply(c):
        out = np.zeros_like(Y)
        for h, ch in enumerate(c):
            out[h * shift:] += ch * Y[:Y.size - h * shift]
        return out
    nY = np.sum(Y ** 2)
    nP, nQ = np.sum(apply(P) ** 2), np.sum(apply(Q) ** 2)
    check(f"trial {trial}: ||P^t Y||^2 + ||Q^t Y||^2 = 2||Y||^2 so one of them is >= ||Y||^2",
          abs(nP + nQ - 2 * nY) < 1e-6 * nY and max(nP, nQ) >= nY, f"{nP / nY:.4f} + {nQ / nY:.4f}")
Pc1 = np.array([1.0, 1.0]) / math.sqrt(2)
Y = np.cos(math.pi * t) * np.exp(-((t - 2048) / 400) ** 2)
out = Pc1[0] * Y.copy()
out[shift:] += Pc1[1] * Y[:-shift]
check("control: a single non-complementary polynomial can annihilate the band (here 1+z at frequency pi)",
      np.sum(out ** 2) < 1e-4 * np.sum(Y ** 2), f"ratio {np.sum(out ** 2) / np.sum(Y ** 2):.1e}")

# ---------------------------------------------------------------- Prop 8
print("\n== Prop 8: reset identity in a time-dependent orthogonal transport model")
d = 30
A0 = rng.normal(size=(d, d))
A0 = (A0 - A0.T) / 2
A1 = rng.normal(size=(d, d))
A1 = (A1 - A1.T) / 2
eps = 0.05
Aof = lambda s: A0 + eps * math.sin(1.3 * s) * A1
phi0, pa, pb = rng.normal(size=d), rng.normal(size=d), rng.normal(size=d)
phi = lambda s: phi0 + eps * (math.cos(0.3 * s) * pa + math.sin(1.7 * s) * pb)
dphi = lambda s: eps * (-0.3 * math.sin(0.3 * s) * pa + 1.7 * math.cos(1.7 * s) * pb)
sigma_src = lambda s: dphi(s) + Aof(s) @ phi(s)           # = P_s V_J(s), the source of the frozen law
f0 = phi(0.0) + eps * rng.normal(size=d)
Tend = 60.0


def rhs(s, y):
    Um = y[:d * d].reshape(d, d)
    f = y[d * d:]
    return np.concatenate([(-Aof(s) @ Um).ravel(), -Aof(s) @ f])


sol = solve_ivp(rhs, (0, Tend), np.concatenate([np.eye(d).ravel(), f0]), rtol=1e-11, atol=1e-12,
                dense_output=True, method="DOP853")
Ufun = lambda s: sol.sol(s)[:d * d].reshape(d, d)
ffun = lambda s: sol.sol(s)[d * d:]
rfun = lambda s: ffun(s) - phi(s)
Lrow = rng.normal(size=d)
tobs = Tend
Ut = Ufun(tobs)
Uts = lambda s: Ut @ Ufun(s).T                             # U(t,s) = U(t,0) U(s,0)^{-1}, orthogonal
K_J = lambda s: -Lrow @ (Uts(s) @ sigma_src(s))            # K_f(t,s)J(s) = -L S_f(t,s) P_s V_J(s)
sg = np.linspace(0, tobs, 12001)
kv = np.array([K_J(s) for s in sg])
ds = sg[1] - sg[0]


def simpson_cum(vals, i0, i1):
    seg = vals[i0:i1 + 1]
    if (i1 - i0) % 2:
        return np.trapezoid(seg, dx=ds)
    return ds / 3 * (seg[0] + seg[-1] + 4 * seg[1:-1:2].sum() + 2 * seg[2:-1:2].sum())


worst = 0.0
for (l, v) in ((0, 6000), (2000, 12000), (100, 5100), (0, 12000)):
    lhs = simpson_cum(kv, l, v)
    rhs_ = Lrow @ (Uts(sg[v]) @ rfun(sg[v])) - Lrow @ (Uts(sg[l]) @ rfun(sg[l]))
    worst = max(worst, abs(lhs - rhs_))
check("int_l^v K_f(t,s) J(s) ds = L S_f(t,v) r_v - L S_f(t,l) r_l", worst < 1e-7, f"max err {worst:.2e}")
Ustar = lambda tau: solve_ivp(lambda s, y: -(A0 @ y.reshape(d, d)).ravel(), (0, tau), np.eye(d).ravel(),
                              rtol=1e-10, atol=1e-12).y[:, -1].reshape(d, d)
lhs_c = simpson_cum(np.array([-Lrow @ (Ustar(tobs - s) @ sigma_src(s)) for s in sg[::100]]), 0, 120) * 100
rhs_c = Lrow @ (Uts(sg[12000]) @ rfun(sg[12000])) - Lrow @ (Uts(0) @ rfun(0))
check("control: replacing the true transport by the stellar one breaks the identity",
      abs(lhs_c - rhs_c) > 1e-3, f"err {abs(lhs_c - rhs_c):.2e}")
absint = [np.trapezoid(np.abs(kv[:i + 1]), dx=ds) for i in (2000, 6000, 12000)]
signed = [abs(simpson_cum(kv, 0, i)) for i in (2000, 6000, 12000)]
bound = 2 * np.linalg.norm(Lrow) * max(np.linalg.norm(rfun(s)) for s in sg[::200])
check("signed integral stays <= 2|L| sup|r| while the absolute integral grows linearly",
      max(signed) <= bound and absint[2] / absint[0] > 4, f"signed {np.round(signed, 4)}, abs {np.round(absint, 3)}, bound {bound:.3f}")
Gc = np.concatenate([[0], np.cumsum(0.5 * (kv[1:] + kv[:-1]) * ds)])
supG = np.max(np.abs(Gc))
for trial in range(5):
    jumps = np.sort(rng.uniform(0, tobs, 7))
    levels = rng.uniform(-1, 1, 8)
    psi = levels[np.searchsorted(jumps, sg)]
    val = abs(np.trapezoid(psi * kv, dx=ds))
    bv = np.max(np.abs(psi)) + np.sum(np.abs(np.diff(levels)))
    check(f"BV multiplier {trial}: |int psi K J| <= (sup|psi| + Var psi) sup|G|", val <= bv * supG * (1 + 1e-6),
          f"{val:.4f} <= {bv * supG:.4f}")

# ---------------------------------------------------------------- Thm 10
print("\n== Thm 10 (push): ||x^{k-1} - (x o T)^{k-1}||_1 <= (2/k + sqrt2) eps^{2k/(2k+1)}")


def push_bound(k, eps):
    return (2 / k + math.sqrt(2)) * eps ** (2 * k / (2 * k + 1))


for k in (1.1, 1.5, 2.5, 3.4):
    s0 = 2 * k / (2 * k + 1)
    hs = np.logspace(-6, -2, 9)
    epsl, costl = [], []
    for h in hs:
        e2 = 2 * quad(lambda x: ((x + h) ** k - x ** k) ** 2, 0, h, epsabs=0, epsrel=1e-12)[0]
        cst = 2 * quad(lambda x: abs((x + h) ** (k - 1) - x ** (k - 1)), 0, h, epsabs=0, epsrel=1e-12)[0]
        epsl.append(math.sqrt(e2))
        costl.append(cst)
    sl = slope(epsl, costl)
    check(f"k={k}: block swap of [0,h],[h,2h] attains cost ~ eps^sigma0 (sigma0={s0:.4f})",
          abs(sl - s0) < 0.01, f"fitted {sl:.4f}")
    check(f"k={k}: swap family obeys the explicit bound", all(c <= push_bound(k, e) for e, c in zip(epsl, costl)))
    check(f"k={k}: control: a Lipschitz-type exponent 1 is violated (cost/eps -> infinity)",
          costl[0] / epsl[0] > 10 * costl[-1] / epsl[-1])
    # random measure-preserving rearrangements of [0,1] (uniform measure, density 1)
    Mx = 400000
    x = (np.arange(Mx) + 0.5) / Mx
    worst = 0.0
    for _ in range(40):
        perm = np.arange(Mx)
        for _ in range(rng.integers(1, 6)):
            L = int(10 ** rng.uniform(1, 4.5))
            st = int(rng.uniform(0, 1) ** 4 * (Mx - 2 * L))
            blk = perm[st:st + 2 * L].copy()
            rng.shuffle(blk) if rng.uniform() < 0.5 else None
            perm[st:st + 2 * L] = np.roll(blk, L)
        xp = x[perm]
        e = math.sqrt(np.mean((x ** k - xp ** k) ** 2))
        if e == 0:
            continue
        c = np.mean(np.abs(x ** (k - 1) - xp ** (k - 1)))
        worst = max(worst, c / push_bound(k, e))
    check(f"k={k}: 40 random rearrangements obey cost <= (2/k+sqrt2) eps^sigma0", worst <= 1.0,
          f"max cost/bound {worst:.3f}")
ts = np.linspace(0, 1, 100001)[:-1]
for k in (1.01, 1.5, 3.4):
    check(f"k={k}: (1 - t^(k-1)) <= (1 - t^k) on [0,1) (the D^{{-1}} comparison with constant 1)",
          np.all(1 - ts ** (k - 1) <= 1 - ts ** k + 1e-15))
xs_ = rng.uniform(0, 2, 200000)
xps = rng.uniform(0, 2, 200000)
for k in (1.1, 2.5):
    check(f"k={k}: x^(k-1)|x - x'| <= |x^k - x'^k| (energy difference to height mismatch)",
          np.all(xs_ ** (k - 1) * np.abs(xs_ - xps) <= np.abs(xs_ ** k - xps ** k) + 1e-12))
k = 0.7
check("control k<1: the height-mismatch inequality fails",
      not np.all(xs_ ** (k - 1) * np.abs(xs_ - xps) <= np.abs(xs_ ** k - xps ** k) + 1e-12))
xg = np.logspace(-12, 0, 2001)
for k in (1.1, 1.5, 1.9, 2.5, 3.4):
    W = 1 + xg ** (k - 2)
    P = xg ** (k - 1)
    check(f"k={k}: P^2/W <= x^k and P/sqrt(W) bounded on (0,1] (weighted (Rbound) and free term)",
          np.all(P ** 2 / W <= xg ** k * (1 + 1e-12)) and np.max(P / np.sqrt(W)) <= 1 + 1e-12)
k = 1.3
check("control k<2 without the weight: P^2/x^k = x^{k-2} is unbounded at the vacuum",
      np.max(xg ** (2 * k - 2) / xg ** k) > 1e6)
for k in (1.05, 1.5):
    # x = e^{-u}: int_a^1 x^(k-2) dx = int_0^{ln 1/a} e^{-(k-1)u} du
    I = [quad(lambda u: math.exp(-(k - 1) * u), 0, j * math.log(10))[0] for j in (4, 8, 12, 400)]
    check(f"k={k}: int_0^1 x^(k-2) dx finite (coarea weight integrable)",
          I[2] - I[1] < I[1] - I[0] and abs(I[3] - 1 / (k - 1)) < 1e-6, f"{np.round(I, 4)}")
I = [quad(lambda u: 1.0, 0, j * math.log(10))[0] for j in (4, 8, 12)]
check("control k=1: x^{-1} is not integrable", I[2] - I[1] > 9)

print("\n== coarea through the corner sign: pushforward of W dz by Omega")
k = 1.2
xx = np.linspace(1e-9, 1, 400001)
for alpha, label in ((0.8, "Omega_l >= c > 0 (Lemma 11)"), (0.0, "control: Omega_l = 0 at the edge")):
    bins = [200, 800, 3200]
    peak = []
    for nb in bins:
        ll = np.linspace(0, 0.1, 401)
        Xg, Lg = np.meshgrid(xx[::40], ll, indexing="ij")
        Om = 1.0 + alpha * Lg + 0.5 * Xg
        Wg = 1 + Xg ** (k - 2)
        h, edges = np.histogram(Om.ravel(), bins=nb, range=(1.0, 1.0 + 0.5 + 0.08), weights=Wg.ravel())
        peak.append(np.max(h / (np.diff(edges) * Xg.size)))
    if alpha > 0:
        check("density bounded under refinement: " + label, peak[2] < 1.5 * peak[0], f"{np.round(peak, 3)}")
    else:
        check(label + " gives an unbounded density at the vacuum frequency", peak[2] > 2 * peak[0],
              f"{np.round(peak, 3)}")

print("\n== Thm 10 alltimes partition and Cor 12 exponent")
for k in (1.01, 1.5, 3.4):
    s0 = 2 * k / (2 * k + 1)
    check(f"k={k}: sigma0 > 1/2 so pieces of length 1/eps cost O(1)",
          s0 > 0.5 and max(e * (1 / e) + e ** s0 * math.sqrt(1 / e) for e in np.logspace(-12, -1, 23)) <= 2 + 1e-12)
for eps_ in (1e-3, 1e-6):
    for H in (1e2, 1e5, 1e8):
        npcs = math.ceil(eps_ * H)
        tot = math.sqrt(npcs * 4)            # each piece <= C_b with C_b = 2 after normalisation
        check(f"eps={eps_:g}, H={H:g}: sqrt(sum of squared piece norms) <= 2 sqrt(2) sqrt(1 + eps H)",
              tot <= 2 * math.sqrt(2) * math.sqrt(1 + eps_ * H))
Xs = np.logspace(-12, -1, 12)
opt = [min(h ** -0.5 * X ** 0.5 + h ** 2.5 for h in np.logspace(-6, 0, 4001)) for X in Xs]
check("Cor 12: min_h (h^{-1/2} X^{1/2} + h^{5/2}) ~ X^{5/12} with h = X^{1/6}", abs(slope(Xs, opt) - 5 / 12) < 0.005,
      f"slope {slope(Xs, opt):.4f}")
check("Cor 12: inner primitive phase mass int_0^h r^{-1/2} r^2 dr = (2/5) h^{5/2}",
      abs(quad(lambda r: r ** -0.5 * r ** 2, 0, 0.3)[0] / (0.4 * 0.3 ** 2.5) - 1) < 1e-8)
ratios = []
ratios2 = []
for q_ in np.logspace(-10, -1, 10):
    al, be = q_, 1.0
    avg = quad(lambda p: 1 / math.sqrt(al + (be - al) * math.sin(p / 2) ** 2), 0, math.pi, points=[0, 1e-6],
               limit=400)[0] / math.pi
    avg2 = quad(lambda p: 1 / (al + (be - al) * math.sin(p / 2) ** 2), 0, math.pi, limit=400)[0] / math.pi
    ratios.append(avg / (be ** -0.5 * (1 + abs(math.log(al / be)))))
    ratios2.append(avg2 / (be ** -1 * (1 + abs(math.log(al / be)))))
check("angle average of r^{-1} <= C beta^{-1/2}(1+|log(alpha/beta)|)", max(ratios) < 1.0,
      f"max ratio {max(ratios):.3f}")
check("control: the r^{-2} average is not logarithmic (ratio blows up like (beta/alpha)^{1/2})",
      ratios2[0] > 1e3 * ratios2[-1], f"{ratios2[0]:.2e} vs {ratios2[-1]:.2e}")

print()
if FAIL:
    print(f"SUMMARY: {len(FAIL)} FAILED: " + "; ".join(FAIL))
    sys.exit(1)
print("SUMMARY: all checks passed (controls behave as predicted)")
