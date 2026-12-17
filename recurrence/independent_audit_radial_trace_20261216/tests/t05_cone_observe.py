"""T05  Theorem 10 / Lemma 11 / Lemma 12 ingredients, independent implementation.
 (1) (rearrange)/(readavg): int W g <= (C + int W/(Nd)) sup_{|S|<=Nd} int_S g, sup over MEASURABLE S.
     NEG: with the sup over connected intervals only, the inequality fails (spread spikes).
 (2) Lem12 window Phi_K: Fourier support radius, |1-Phi_K|<=C delta^2|y|^2, tail <= exp(-2 B1 K log K)
     for m = ceil(B1 K).  NEG: fixed m gives only a polynomial tail.
 (3) free-transport symbol |omega + v.k| >= delta/2 under 4a(1+V0)<1.  NEG: a too large.
 (4) Lagrange extrapolation from p=ceil(C2 K) nodes on [-a delta, a delta] to |xi|<=2K (mpmath):
     remainder <= ||g||_1 (9 M0 K)^p/p! <= e^-K ; sum |l_j| <= p(3Kp/(a delta))^(p-1) = exp(O(K log K)).
     NEG: too few nodes (p=K) leaves an O(1) remainder.
 (5) K = c L/log(2+L) makes exp(C' K log K) <= e^{L/2}; NEG: K = c L does not.
 (6) Lem11 translation layer: sym. diff. of {|Y+a|<=r} and {|Y|+a.n<=r} has volume ~ r|a|^2 (slope 2 in |a|).
     NEG: without the a.n correction the layer is first order (slope 1).
 (7) Thm10 annular split: sum over dyadic L of min(L^-1/4, alpha^3/4 L^1/8) ~ alpha^1/2.
"""
import sys
import numpy as np
import mpmath as mp

ok_all = True
def check(name, ok, detail=''):
    global ok_all
    ok_all &= bool(ok)
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + detail) if detail else ''), flush=True)
def nc(name, detected, detail=''):
    global ok_all
    ok_all &= bool(detected)
    print(('DETECTED ' if detected else 'MISSED   ') + name + (('  ' + detail) if detail else ''), flush=True)

rng = np.random.default_rng(20261216)
# ---------------- (1) rearrange ----------------
N = 2000; d = N ** -0.5; Nd = N * d; dt = 0.01
t = np.arange(0, N, dt); nT = len(t); k_top = int(round(Nd / dt))
def S_meas(g): return np.sort(g)[-k_top:].sum() * dt
def S_conn(g):
    c = np.concatenate([[0.0], np.cumsum(g) * dt]); return (c[k_top:] - c[:-k_top]).max()
worst = 0.0
for trial in range(40):
    kind = trial % 4
    if kind == 0: g = rng.exponential(1.0, nT) ** 3
    elif kind == 1:
        g = np.zeros(nT); idx = rng.choice(nT, 400, replace=False); g[idx] = rng.exponential(50.0, 400)
    elif kind == 2: g = (1 + np.sin(t / rng.uniform(0.05, 5))) ** 4 * rng.uniform(0.5, 1.5, nT)
    else:
        g = np.zeros(nT); centers = rng.uniform(0, N, 60)
        for c0 in centers: g += np.exp(-((t - c0) / rng.uniform(0.02, 0.5)) ** 2) * rng.exponential(5)
    S = S_meas(g)
    for wk in range(6):
        if wk == 0:   # adversarial: W=1 on the largest values, total mass H
            H = Nd * rng.uniform(1, 20); W = np.zeros(nT); W[np.argsort(g)[-int(H / dt):]] = 1.0
        elif wk == 1:  # readavg weight: bounded count per unit time
            ti = np.sort(rng.uniform(0, N, N)); W = np.zeros(nT)
            for c0 in ti:
                lo, hi = int(max(0, (c0 - 40 * d) / dt)), int(min(nT, (c0 + 40 * d) / dt))
                W[lo:hi] += (1 + np.abs(t[lo:hi] - c0) / d) ** -4
        else:
            W = np.clip(rng.uniform(0, 1, nT) ** rng.uniform(1, 30), 0, 1)
        Wmax = W.max(); H = max(Nd, W.sum() * dt)
        lhs = (W * g).sum() * dt
        bound = (Wmax + W.sum() * dt / Nd) * S
        worst = max(worst, lhs / bound)
        if wk == 1: Hread, Wread = H / Nd, Wmax
check('(rearrange) int W g <= (sup W + int W/(Nd)) sup_{|S|<=Nd} int_S g  (all 240 random/adversarial cases)', worst <= 1 + 1e-9, f'max ratio {worst:.4f}')
check('(readavg) weight sum_i (1+|t-t_i|/d)^-4: bounded, with H = O(Nd)', Wread < 3 and Hread < 2, f'sup W {Wread:.3f}, H/(Nd) {Hread:.3f}')
g = np.zeros(nT); spikes = np.arange(10, N - 10, 2 * Nd); w_ = 0.05
for c0 in spikes: g[int(c0 / dt):int((c0 + w_) / dt)] = 1.0 / w_
W = (g > 0).astype(float); lhs = (W * g).sum() * dt
r_conn = lhs / ((1 + W.sum() * dt / Nd) * S_conn(g)); r_meas = lhs / ((1 + W.sum() * dt / Nd) * S_meas(g))
nc('(rearrange) FAILS if alpha_N used only connected time intervals (spread spikes)', r_conn > 10 and r_meas <= 1, f'ratio with intervals {r_conn:.1f}, with measurable sets {r_meas:.3f}')

# ---------------- (2) window Phi_K ----------------
check('Lem12 product factor support: corner of [-a d/5, a d/5]^3 lies in ball a d/2 (sqrt3/5 < 1/2)', np.sqrt(3) / 5 < 0.5)
check('Lem12 total Fourier support <= a delta (1/2 + sqrt3/5 <= 1); Z has |k| <= 2 a delta after shift |xi|<=a delta', 0.5 + np.sqrt(3) / 5 <= 1)
# |1 - Phi_K(y)| <= C delta^2 |y|^2 : Phi_0 = transform of a product bump density in the ball a/2
a = 0.1
def bump_ft(x, half):   # transform of normalised bump on [-half, half], evaluated by quadrature
    s = np.linspace(-half, half, 2001); w = np.exp(-1 / np.maximum(1 - (s / half) ** 2, 1e-300)); w /= np.trapezoid(w, s)
    return np.array([np.trapezoid(w * np.cos(s * xx), s) for xx in np.atleast_1d(x)])
def sinc(x): return np.sinc(x / np.pi)
worst = 0.0
for K in (4, 8, 16):
    delta = K ** -3.0; m = int(np.ceil(3 * K))
    for _ in range(60):
        y = rng.normal(size=3); y *= rng.uniform(0.1, 30) / delta / np.linalg.norm(y)
        Phi = np.prod(bump_ft(delta * y, a / (2 * np.sqrt(3)))) * np.prod(sinc(a * delta * y / (10 * m)) ** (2 * m))
        worst = max(worst, abs(1 - Phi) / (delta ** 2 * np.dot(y, y)))
check('Lem12 |1 - Phi_K(y)| <= C delta^2 |y|^2 with C = O(a^2) independent of K', worst < a ** 2, f'max ratio {worst:.2e} (a^2={a**2})')
# tail: for |y| >= K^6 some coordinate >= K^6/sqrt3; |sinc(x)| <= 1/x
def log_tail(K, B1, m=None):
    m = int(np.ceil(B1 * K)) if m is None else m
    x0 = a * K ** -3.0 * K ** 6 / np.sqrt(3) / (10 * m)
    return -2 * m * np.log(x0) if x0 > 1 else 0.0
for B1 in (2.0, 10.0):
    Ks = np.logspace(1, 7, 400)
    good = np.array([log_tail(K, B1) <= -2 * B1 * K * np.log(K) for K in Ks])
    K0 = Ks[np.argmax(good)] if good.any() else np.inf
    check(f'Lem12 tail sinc^(2m) <= exp(-2 B1 K log K) for all K >= K0(B1,a) (B1={B1})', good.any() and good[np.argmax(good):].all(), f'K0 ~ {K0:.3g} (~17.3 B1/a = {17.3 * B1 / a:.3g}); "for large K" is genuinely needed')
    bad = np.array([log_tail(K, B1, m=10) <= -2 * B1 * K * np.log(K) for K in Ks[Ks > 10 * K0]])
    nc(f'Lem12 with m fixed (=10, not ~B1 K) the tail is only polynomial and the bound fails (B1={B1})', not bad.any())

# ---------------- (3) symbol ----------------
def min_symbol(a_, V0, K, n=200000):
    delta = K ** -3.0; Hh = K ** 3.0
    om = np.sign(rng.uniform(-1, 1, n)) * np.exp(rng.uniform(np.log(delta), np.log(2 * Hh), n))
    om[: n // 4] = np.sign(om[: n // 4]) * delta
    kd = rng.normal(size=(n, 3)); kd /= np.linalg.norm(kd, axis=1)[:, None]
    kv = kd * (2 * a_ * delta * rng.uniform(0.9, 1.0, n))[:, None]
    vv = -np.sign(om)[:, None] * kd * ((1 + V0) * rng.uniform(0.95, 1.0, n))[:, None]   # worst alignment, enlarged speeds
    return (np.abs(om + np.sum(vv * kv, axis=1)) / delta).min()
V0 = 2.0
ms = min_symbol(0.24 / (1 + V0), V0, 6)
check('Lem12 |omega + v.k| >= delta/2 on supp Z for |v| <= 1+V0 when 4a(1+V0) < 1', ms >= 0.5, f'min/delta {ms:.3f}')
ms_bad = min_symbol(0.6 / (1 + V0), V0, 6)
nc('Lem12 with 4a(1+V0) = 2.4 the symbol bound fails (division not controlled)', ms_bad < 0.5, f'min/delta {ms_bad:.3f}')

# ---------------- (4) Lagrange extrapolation ----------------
mp.mp.dps = 2500
def fex(xi):   # transform of g(y) = (1 - y^2/9)_+ on [-3,3] (M0 = 1), ||g||_1 = 4
    xi = mp.mpf(xi)
    if xi == 0: return mp.mpf(4)
    return mp.mpf(4) / 9 * (mp.sin(3 * xi) - 3 * xi * mp.cos(3 * xi)) / xi ** 3
def lagr(K, C2, a_=mp.mpf('0.1')):
    delta = mp.mpf(K) ** -3; p = int(np.ceil(C2 * K)); p += p % 2
    nodes = [-a_ * delta + 2 * a_ * delta * j / (p - 1) for j in range(p)]
    vals = [fex(x) for x in nodes]
    xi = mp.mpf(2 * K)
    L = []
    for j in range(p):
        num = mp.mpf(1)
        for k_ in range(p):
            if k_ != j: num *= (xi - nodes[k_]) / (nodes[j] - nodes[k_])
        L.append(num)
    interp = mp.fsum(L[j] * vals[j] for j in range(p))
    err = abs(interp - fex(xi))
    rem_bound = 4 * (mp.mpf(9) * K) ** p / mp.factorial(p)
    lsum = mp.fsum(abs(x) for x in L)
    coeff_bound = p * (3 * K * p / (a_ * delta)) ** (p - 1)
    return p, err, rem_bound, lsum, coeff_bound
logs = []
for K in (3, 4, 5, 6):
    p, err, rb, ls_, cb = lagr(K, 30)
    print(f'  K={K} p={p}: |f - I_p f|(2K) = {mp.nstr(err, 3)}  bound (9K)^p/p!*4 = {mp.nstr(rb, 3)}  e^-K = {mp.nstr(mp.e ** -K, 3)};  sum|l_j| = {mp.nstr(ls_, 3)} <= {mp.nstr(cb, 3)}', flush=True)
    check(f'Lem12 interpolation remainder <= ||g||_1 (9 M0 K)^p/p! <= e^-K (K={K}, C2=30)', err <= rb and rb <= mp.e ** -K)
    check(f'Lem12 sum of |Lagrange coefficients| <= p (3Kp/(a delta))^(p-1) (K={K})', ls_ <= cb)
    logs.append(float(mp.log(ls_)) / (K * np.log(K)))
print('  log(sum|l_j|)/(K log K):', ', '.join(f'{v:.1f}' for v in logs))
check('Lem12 amplification is exp(C3 K log K): log(sum|l_j|)/(K log K) does not grow (C3 independent of B1)', logs[-1] <= 1.05 * max(logs[:-1]))
p, err, rb, _, _ = lagr(6, 1)
nc('Lem12 with too few nodes (p ~ K) the extrapolation to |xi| = 2K is O(1) wrong', err > mp.e ** -6, f'p={p} err={mp.nstr(err, 3)}')

# ---------------- (5) choice of K ----------------
Ls = np.logspace(1, 8, 300)
for Cp in (5.0, 50.0):
    c = 1 / (2 * Cp)
    Kg = c * Ls / np.log(2 + Ls)
    ok = np.all(Cp * Kg * np.log(np.maximum(Kg, 1.0)) <= Ls / 2)
    check(f'Thm10 K = c L/log(2+L), c=1/(2C\'), gives exp(C\' K log K) <= e^(L/2) for all L (C\'={Cp})', ok)
    Kb = c * Ls
    nc(f'Thm10 K = c L (no log) loses: C\' K log K > L/2 for large L (C\'={Cp})', np.any(Cp * Kb * np.log(np.maximum(Kb, 1.0)) > Ls / 2))
qn = (np.log(2 + Ls) / (1 + Ls)) ** 1.5; Kq = (1 / 10) * Ls / np.log(2 + Ls)
rat = Kq ** -1.5 / qn
check('Thm10 K^{-3/2} is comparable to q_N (ratio bounded above and below)', rat.max() / rat.min() < 3, f'ratio range {rat.min():.2f}..{rat.max():.2f}')

# ---------------- (6) Lemma 11 translation layer ----------------
th = np.linspace(0, np.pi, 4001)
def symdiff(r, A, corrected=True):
    s = np.sin(th); c = np.cos(th)
    rho1 = -A * c + np.sqrt(r * r - A * A * s * s)          # boundary of |Y + a| <= r, a along the axis
    rho2 = r - A * c if corrected else r * np.ones_like(th)
    return 2 * np.pi * np.trapezoid(np.abs(rho1 ** 3 - rho2 ** 3) / 3 * s, th)
r0 = 1.0; As = np.array([1e-3, 2e-3, 4e-3, 8e-3, 0.016, 0.032, 0.064, 0.1])
v1 = np.array([symdiff(r0, A) for A in As]); v0 = np.array([symdiff(r0, A, False) for A in As])
s1 = np.polyfit(np.log(As), np.log(v1), 1)[0]; s0 = np.polyfit(np.log(As), np.log(v0), 1)[0]
check('Lem11 layer between |Y+a|<=r and |Y|+a.n<=r has volume O(r|a|^2) (slope 2), ratio to r|a|^2 bounded', abs(s1 - 2) < 0.05 and (v1 / (r0 * As ** 2)).max() < 4 * np.pi / 3 * 1.2, f'slope {s1:.3f}, max ratio {(v1 / As**2).max():.3f} vs 4pi/3={4 * np.pi / 3:.3f}')
nc('Lem11 without the a.n correction the layer is first order (slope 1)', abs(s0 - 1) < 0.05, f'slope {s0:.3f}')

# ---------------- (7) annular split ----------------
res = []
for al in (1e-2, 1e-4, 1e-6, 1e-8):
    Lg = 2.0 ** np.arange(0, 200)
    tot = np.minimum(Lg ** -0.25, al ** 0.75 * Lg ** 0.125).sum()
    res.append(tot / al ** 0.5)
check('Thm10 sum over dyadic shells of min(L^-1/4, alpha^3/4 L^1/8) = Theta(alpha^1/2)', max(res) / min(res) < 1.5 and max(res) < 20, ', '.join(f'{v:.2f}' for v in res))
# run 1 varied alpha at fixed shell range (mis-specified: that ratio decreases like alpha^1/4).  The correct
# control fixes alpha and enlarges the shell range: without the L^-1/4 cap the sum grows like L_max^1/8.
res_bad = [(1e-4) ** 0.75 * ((2.0 ** np.arange(0, Lm)) ** 0.125).sum() / (1e-4) ** 0.5 for Lm in (60, 200)]
nc('Thm10 without the L^-1/4 cap the shell sum is not O(alpha^1/2) uniformly in the shell range', res_bad[1] > 10 * res_bad[0], f'alpha=1e-4: L_max 2^60 -> 2^200 gives {res_bad[0]:.1f} -> {res_bad[1]:.1f}')

print('\nRESULT', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
