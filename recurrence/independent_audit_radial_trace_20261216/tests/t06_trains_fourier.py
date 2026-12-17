"""T06  Theorem 14 (signed averages on progressions) and Corollary 15 (temporal Fourier projection).
Synthetic single-mode fields b(t,r) = c(t) phi(r), ||phi||_X = 1, so ||b(t,d.)||_{L2(u^2du)} = d^{-3/2}|c(t)|.
 (a) alpha_N (measurable-set sup) vs beta_N (brute-force sup over tau, T in [3,6], m) for bursts at period 4:
     same-sign (coherent) -> beta ~ alpha;  alternating signs -> beta << alpha;  random signs in between;
     all obey beta <= sqrt(C4' ceil(2 C4')) alpha (Cauchy-Schwarz constant of the proof).
 (b) Cor15 multiplier: |(1/P) sum_{j<m} e^{ijx}| <= pi P^{-2/3} off the projection (dist(x,2piZ) > P^{-1/3}).
     NEG: inside the projection it is O(1); with threshold P^{-1} the bound fails.
 (c) Cor15 decomposition Z(tau,T,m) <= sqrt(m) P^-1 d^-3 ||Pi_T b_J|| + pi P^{-2/3} d^-3 D_J, exactly on a grid.
     NEG: the off-projection term alone does not bound a coherent train.
"""
import sys
import numpy as np

ok_all = True
def check(name, ok, detail=''):
    global ok_all
    ok_all &= bool(ok)
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + detail) if detail else ''), flush=True)
def nc(name, detected, detail=''):
    global ok_all
    ok_all &= bool(detected)
    print(('DETECTED ' if detected else 'MISSED   ') + name + (('  ' + detail) if detail else ''), flush=True)

rng = np.random.default_rng(5)
N = 400; d = N ** -0.5; dt = d / 10; P = 50
t = N + np.arange(0, int(round(N / dt))) * dt; nT = len(t)
Tmin, Tmax = 3.0, 6.0; C4 = 4 + 4 / Tmin
def bump(x): out = np.zeros_like(x); m = np.abs(x) < 1; out[m] = np.exp(-1 / (1 - x[m] ** 2)); return out
T0 = 4.0
tn = N + 1 + T0 * np.arange(int((N - 2) / T0))
def field(signs):
    c = np.zeros(nT)
    for s_, c0 in zip(signs, tn):
        i0 = int(round((c0 - N) / dt)); w = np.arange(i0 - 12, i0 + 13); w = w[(w >= 0) & (w < nT)]
        c[w] += s_ * bump((t[w] - c0) / d)
    return c
nb = len(tn)
cases = {'coherent': np.ones(nb), 'alternating': (-1.0) ** np.arange(nb), 'random': rng.choice([-1.0, 1.0], nb)}
def alpha(c):
    k = int(round(N * d / dt)); return np.sqrt(np.sort(c ** 2)[-k:].sum() * dt) / d ** 2
blocks = [(N + i * P, N + (i + 1) * P) for i in range(int(N / P))]
s_off = np.arange(-10, 11)                       # |s|<=1 on the grid (ds = dt/d = 0.1)
Ts = np.sort(np.append(Tmin + 0.05 * np.arange(61), 16 / 3))
def beta(c, Ts=Ts):
    tot = 0.0
    for (a0, b0) in blocks:
        i_a, i_b = int(round((a0 - N) / dt)), int(round((b0 - N) / dt))
        cJ = np.zeros(nT + 4000); cJ[i_a:i_b] = c[i_a:i_b]
        taus = np.arange(i_a - 10, i_b, 10)
        best = 0.0
        for T in Ts:
            jmax = int(P / T) + 2
            jT = np.round(np.arange(jmax) * T / dt).astype(int)
            idx = taus[:, None, None] + jT[None, :, None] + s_off[None, None, :]
            vals = cJ[np.clip(idx, 0, len(cJ) - 1)]
            part = np.cumsum(vals, axis=1)                     # all m at once
            z2 = (part ** 2).sum(axis=2) * (dt / d)            # int_{|s|<=1} ds
            best = max(best, z2.max())
        Z2 = best / (P * d) ** 2 * d ** -3
        tot += Z2
    return np.sqrt(P / N * tot)
res = {}
for k_, sg in cases.items():
    c = field(sg); a_, b_ = alpha(c), beta(c); res[k_] = (a_, b_)
    print(f'  {k_:11s}: alpha_N = {a_:.4e}  beta_N = {b_:.4e}  beta/alpha = {b_ / a_:.4f}', flush=True)
Cbound = np.sqrt(C4 * np.ceil(2 * C4))
check('Thm14 beta_N <= sqrt(C4\' ceil(2C4\')) alpha_N in all three cases', all(b <= Cbound * a for a, b in res.values()), f'bound constant {Cbound:.2f}')
rc = res['coherent'][1] / res['coherent'][0]
check('Thm14 a period-locked same-sign train has beta comparable to alpha (no free cancellation)', rc > 0.2, f'beta/alpha = {rc:.3f}')
ra = res['alternating'][1] / res['alternating'][0]; rr = res['random'][1] / res['random'][0]
# Run 1 demanded alternating <= coherent/5 over all T in [3,6] and got 3.5x only.  Cause (a finding, not a
# test bug): T = 16/3 is in the period range and hits every 4th burst, all of the same sign, so the sup over T
# finds a coherent sub-progression.  Revised checks separate the resonant period from the subharmonic.
c_alt = field(cases['alternating']); a_alt = res['alternating'][0]
b_res = beta(c_alt, Ts[np.abs(Ts - T0) <= 0.2]); b_sub = beta(c_alt, np.array([16 / 3]))
print(f'  alternating: beta restricted to |T-4|<=0.2: {b_res / a_alt:.4f} alpha;  beta at T=16/3 only: {b_sub / a_alt:.4f} alpha', flush=True)
check('Thm14 signed averaging on the resonant period: alternating beta(|T-4|<=0.2) <= coherent/8', b_res / a_alt < rc / 8, f'{b_res / a_alt:.4f} vs {rc:.4f}')
check('Thm14 the residual alternating beta is the same-sign subharmonic T=16/3 (>= 90% of the full sup)', b_sub >= 0.9 * res['alternating'][1], f'{b_sub / res["alternating"][1]:.3f}')
check('Thm14 full-sup alternating beta still well below coherent (< coherent/2.5)', ra < rc / 2.5, f'{ra:.4f} vs {rc:.4f}')
check('Thm14 random signs lie between alternating and coherent', ra <= rr <= rc, f'{rr:.4f}')

# ---------------- (b) multiplier ----------------
worst_off = 0.0; worst_bad = 0.0; best_on = 0.0
for _ in range(20000):
    m = rng.integers(1, int(C4 * P) + 1)
    x_off = rng.uniform(P ** (-1 / 3), np.pi) * rng.choice([-1, 1]) + 2 * np.pi * rng.integers(-3, 4)
    Mx = abs(np.exp(1j * x_off * np.arange(m)).sum()) / P
    worst_off = max(worst_off, Mx / P ** (-2 / 3))
    x_bad = rng.uniform(1 / P, P ** (-1 / 3))
    worst_bad = max(worst_bad, abs(np.exp(1j * x_bad * np.arange(m)).sum()) / P / P ** (-2 / 3))
    x_on = rng.uniform(0, 1 / (C4 * P))
    best_on = max(best_on, abs(np.exp(1j * x_on * np.arange(m)).sum()) / P)
check('Cor15 off-projection multiplier <= pi P^{-2/3} for all m <= C4\' P', worst_off <= np.pi, f'max ratio {worst_off:.3f}')
nc('Cor15 inside the projection the multiplier is O(1) (no smallness)', best_on > 1.0, f'max {best_on:.2f}')
nc('Cor15 with projection width P^-1 instead of P^-1/3 the off bound pi P^{-2/3} fails', worst_bad > np.pi, f'max ratio {worst_bad:.1f}')

# ---------------- (c) decomposition ----------------
# Run 1 used P=50 here: then P^{-1/3}=0.27 is narrower than the spectral main lobe 2 pi T/P of a block-long
# train, so the projection did not capture the train and the negative control was not discriminating.  The
# corollary is asymptotic (P = d^{-1/10}); use P=1000 (P^{-1/3}=0.1 >> 2 pi T/P ~ 0.025) on a coarser grid.
Pc = 1000; dtc = d / 5; s_offc = np.arange(-5, 6)
Lg = 2 ** 18; tg = np.arange(Lg) * dtc; om = 2 * np.pi * np.fft.fftfreq(Lg, dtc)
def geom(x, m):   # sum_{j<m} e^{ijx}, closed form
    z = np.exp(1j * x); out = np.full(x.shape, float(m), dtype=complex); g_ = np.abs(1 - z) > 1e-12
    out[g_] = (1 - z[g_] ** m) / (1 - z[g_]); return out
viol = 0.0; neg_viol = 0.0
for trial in range(30):
    kind = trial % 3
    cJ = np.zeros(Lg); nJ = int(Pc / dtc)
    if kind == 0: cJ[:nJ] = rng.normal(size=nJ)
    elif kind == 1:
        T_ = rng.choice(Ts)
        for c0 in np.arange(1, Pc - 1, T_):
            i0 = int(round(c0 / dtc)); w = np.arange(i0 - 6, i0 + 7); cJ[w] += bump((tg[w] - c0) / d)
    else:
        cJ[:nJ] = np.sin(2 * np.pi * tg[:nJ] / rng.uniform(3, 6)) * rng.uniform(0.5, 2)
    F = np.fft.fft(cJ); DJ = np.sqrt((cJ ** 2).sum() * dtc)
    for _ in range(6):
        T = Ts[rng.integers(len(Ts))] if kind != 1 else T_
        iT = int(round(T / dtc)); Tq = iT * dtc
        m = int(rng.integers(1, int(Pc / Tq) + 3))
        dist = np.abs((om * Tq + np.pi) % (2 * np.pi) - np.pi)
        on = dist <= Pc ** (-1 / 3)
        S = np.fft.ifft(F * geom(om * Tq, m)).real
        tau_i = int(rng.integers(0, nJ)) if kind != 1 else int(round(1 / dtc))
        win = (tau_i + s_offc) % Lg
        Z = np.sqrt((S[win] ** 2).sum() * (dtc / d)) / (Pc * d) * d ** -1.5
        nPi = np.sqrt((np.abs(F[on]) ** 2).sum() / Lg * dtc)
        bnd = np.sqrt(m) / Pc * d ** -3 * nPi + np.pi * Pc ** (-2 / 3) * d ** -3 * DJ
        viol = max(viol, Z / bnd)
        if kind == 1: neg_viol = max(neg_viol, Z / (np.pi * Pc ** (-2 / 3) * d ** -3 * np.sqrt((np.abs(F[~on]) ** 2).sum() / Lg * dtc)))
check('Cor15 Z(tau,T,m) <= sqrt(m) P^-1 d^-3 ||Pi_T b_J|| + pi P^-2/3 d^-3 D_J (all trials)', viol <= 1 + 1e-9, f'max ratio {viol:.3f}')
nc('Cor15 the off-projection part alone does not bound a coherent train (projection term needed)', neg_viol > 1, f'max ratio {neg_viol:.2f}')
# budget arithmetic of Cor15: beta_off^2 <= pi^2 P^{-1/3} N^{-1} d^{-6} sum D_J^2 = pi^2 C0^2 P^{-1/3} when sum D_J^2 = C0^2/N^2
for Nn in (1e4, 1e8, 1e16):
    dd = Nn ** -0.5; PP = dd ** -0.1
    val = np.pi ** 2 * PP ** (-1 / 3) * Nn ** -1 * dd ** -6 * Nn ** -2
    check(f'Cor15 budget gives beta_off^2 = pi^2 C0^2 P^-1/3 = pi^2 C0^2 N^(-1/60) (N={Nn:.0e})', abs(val / (np.pi ** 2 * Nn ** (-1 / 60)) - 1) < 1e-9)

print('\nRESULT', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
