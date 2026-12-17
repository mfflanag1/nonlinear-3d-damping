"""T08  End-to-end passage work and Theorem 18 normalisation on real Lane-Emden polytropes.
 (A) G1'(E) 2/u(E,B) = sqrt((E-Uc)/(E-U*(B))) = 1 + g0 B^2/(4(E-Uc)) + ...  (k = 1.5, 2, 3).
     NEG: G1' without the 1/2;  reference potential U(R*) = e0 instead of Uc.
 (B) True first-order work on a probe crossing the centre of the n=3.5 star (curved probe, sources moving in
     U* on curved paths, spherical enclosed-mass field of each source):
       B = 0 : W == (2/u) sum X.v/|X|^2 at the passage time, relative error O(sigma^2);
               Delta G1 = G1'(E) W == sum X.v/|X|^2  (the current reading C_N without filter).
       B > 0 : W == sum [1/R(s_-) - 1/R(s_+)] with u, B at pericentre.
     NEG: the B=0 diameter reading applied to an orbit with B = sigma/2 is O(1) wrong.
 (C) Thm17 sum over windows of min(delta, x^{1/5}) (x<1) + min(delta, x^{-1/4}) (x>=1), x ratio sqrt2,
     is O(delta log(2/delta)) uniformly in l.  NEG: without the x^{1/5} smallness it is unbounded as l -> 0.
 (D) Thm18 linear phase on a block differs from an admissible phase by O(P^{5/3} N^{-2/3}) = O(d^{7/6}).
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline

ok_all = True
def check(name, ok, detail=''):
    global ok_all
    ok_all &= bool(ok)
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + detail) if detail else ''), flush=True)
def nc(name, detected, detail=''):
    global ok_all
    ok_all &= bool(detected)
    print(('DETECTED ' if detected else 'MISSED   ') + name + (('  ' + detail) if detail else ''), flush=True)

class Star:   # G=1, rho_c = 1/(4 pi): U = e0 - theta(r) inside, g(r) = M(r)/r^3, g(0) = 1/3
    def __init__(self, nn):
        x0 = 1e-4
        y0 = [1 - x0**2 / 6 + nn * x0**4 / 120, -x0 / 3 + nn * x0**3 / 30]
        f = lambda xx, yy: [yy[1], -max(yy[0], 0.0) ** nn - 2 * yy[1] / xx]
        ev = lambda xx, yy: yy[0]; ev.terminal = True; ev.direction = -1
        sol = solve_ivp(f, (x0, 200.0), y0, rtol=1e-12, atol=1e-14, events=ev, dense_output=True)
        self.R = sol.t_events[0][0]
        rg = np.concatenate([[0.0], np.linspace(x0, self.R, 40001)])
        th, dth = sol.sol(np.maximum(rg, x0)); th[0] = 1.0; dth[0] = 0.0
        gg = np.where(rg > 0, -dth / np.where(rg > 0, rg, 1), 1 / 3); gg[0] = 1 / 3
        self.th = CubicSpline(rg, th); self.gin = CubicSpline(rg, gg)
        self.M = -self.R**2 * dth[-1]; self.e0 = -self.M / self.R; self.Uc = self.e0 - 1.0
    def U(self, r):
        r = np.abs(r); return np.where(r <= self.R, self.e0 - self.th(np.minimum(r, self.R)), -self.M / np.maximum(r, 1e-300))
    def g(self, r):
        r = np.abs(r); return np.where(r <= self.R, self.gin(np.minimum(r, self.R)), self.M / np.maximum(r, self.R) ** 3)

# ---------------- (A) normalisation ----------------
for k in (1.5, 2.0, 3.0):
    st = Star(k + 1.5)
    # run 1 used only E-Uc in {0.3,0.6} (E < e0, below Thm 18's band e0/2 < a < b2 < 0), so the U(R*) control
    # was vacuous there (sqrt undefined).  Added a band energy E = e0/4, where that control is a real test.
    for dE in (0.3, 0.6, st.e0 / 4 - st.Uc):
        E = st.Uc + dE
        Bs = np.array([1e-3, 3e-3, 1e-2, 3e-2])
        G1p = np.sqrt(2 * (E - st.Uc)) / 2
        mult = np.array([G1p * 2 / np.sqrt(2 * (E - float(st.U(B)))) for B in Bs])
        sl = np.polyfit(np.log(Bs), np.log(mult - 1), 1)[0]; coef = (mult[0] - 1) / Bs[0] ** 2
        check(f'Thm18 k={k} E-Uc={dE:.3f}: G1\'(E) 2/u = 1 + c B^2 with c = g0/(4(E-Uc))', abs(sl - 2) < 0.02 and abs(coef / ((1 / 3) / (4 * dE)) - 1) < 1e-3, f'slope {sl:.4f}, c ratio {coef / ((1 / 3) / (4 * dE)):.5f}')
        nc(f'Thm18 k={k} E-Uc={dE:.3f}: G1\' without the 1/2 gives multiplier 2', abs(2 * G1p * 2 / np.sqrt(2 * (E - float(st.U(1e-3)))) - 2) < 1e-3)
        if E > st.e0:
            bad = np.sqrt(2 * (E - st.e0)) / 2 * 2 / np.sqrt(2 * (E - float(st.U(1e-3))))
            nc(f'Thm18 k={k} E-Uc={dE:.3f} (in band): reference U(R*) instead of U_c destroys the normalisation', abs(bad - 1) > 0.1, f'{bad:.3f}')

# ---------------- (B) end-to-end passage ----------------
st = Star(3.5)
def rhs(t, y):
    a = -float(st.g(np.linalg.norm(y[:3]))); return np.concatenate([y[3:], a * y[:3]])
def probe(E, B, Tw):
    if B == 0: up = np.sqrt(2 * (E - st.Uc)); y0 = np.array([0, 0, 0, up, 0, 0.0])
    else:
        up = np.sqrt(2 * (E - float(st.U(B)))); y0 = np.array([0, B, 0, up, 0, 0.0])
    f = solve_ivp(rhs, (0, Tw), y0, rtol=1e-12, atol=1e-14, method='DOP853', dense_output=True)
    b = solve_ivp(rhs, (0, -Tw), y0, rtol=1e-12, atol=1e-14, method='DOP853', dense_output=True)
    return (lambda t: f.sol(t) if t >= 0 else b.sol(t)), up
def source(x0, v0, Tw):
    y0 = np.concatenate([x0, v0])
    f = solve_ivp(rhs, (0, Tw), y0, rtol=1e-12, atol=1e-14, method='DOP853', dense_output=True)
    b = solve_ivp(rhs, (0, -Tw), y0, rtol=1e-12, atol=1e-14, method='DOP853', dense_output=True)
    return lambda t: f.sol(t) if t >= 0 else b.sol(t)
def true_work(pr, src, Tw, ngrid=4001):
    # W = int w (-1/r^2) 1{|X(t)|<=r(t)} dt = sum over indicator-one intervals of [1/r], since w = dr/dt.
    r = lambda t: np.linalg.norm(pr(t)[:3]); hX = lambda t: r(t) - np.linalg.norm(src(t)[:3])
    tg = np.linspace(-Tw, Tw, ngrid); hv = np.array([hX(t) for t in tg])
    cuts = [brentq(hX, tg[i], tg[i + 1], xtol=1e-14) for i in np.nonzero(np.sign(hv[:-1]) != np.sign(hv[1:]))[0]]
    edges = [-Tw] + cuts + [Tw]; W = 0.0
    for a_, b_ in zip(edges[:-1], edges[1:]):
        if hX((a_ + b_) / 2) >= 0: W += 1 / r(b_) - 1 / r(a_)
    return W
def root_pred(X, v, u, B):
    a2 = u * u - v @ v; b1 = -2 * (X @ v); c0 = B * B - X @ X; disc = b1 * b1 - 4 * a2 * c0
    if disc <= 0: return 0.0
    sm, sp = sorted([(-b1 - np.sqrt(disc)) / (2 * a2), (-b1 + np.sqrt(disc)) / (2 * a2)])
    R = lambda s: np.sqrt(B * B + u * u * s * s); return 1 / R(sm) - 1 / R(sp)
rng = np.random.default_rng(18)
E = st.Uc + 0.6; G1p = np.sqrt(2 * (E - st.Uc)) / 2
base_X = rng.normal(size=(12, 3)); base_X /= np.linalg.norm(base_X, axis=1)[:, None]
base_X *= rng.uniform(0.3, 1.0, 12)[:, None]
base_V = rng.normal(size=(12, 3)); base_V /= np.linalg.norm(base_V, axis=1)[:, None]
base_V *= rng.uniform(0.1, 0.5, 12)[:, None]
results = {}
for B_over in (0.0, 0.5):
    errs = []
    for sig in (0.4, 0.2, 0.1, 0.05):
        B = B_over * sig
        pr, u = probe(E, B, 8 * sig / np.sqrt(2 * (E - st.Uc)))
        Tw = 8 * sig / u
        W = 0.0; P0 = 0.0; Cr = 0.0
        for X0, V0 in zip(base_X * sig, base_V * u):
            src = source(X0, V0, Tw)
            W += true_work(pr, src, Tw)
            P0 += root_pred(X0, V0, u, B); Cr += X0 @ V0 / (X0 @ X0)
        errs.append((sig, W, P0, Cr, u))
        print(f'  B/sigma={B_over} sigma={sig}: true work {W:+.8f}  root reading {P0:+.8f}  (2/u) C {2 / u * Cr:+.8f}  G1\'W {G1p * W:+.8f}  C {Cr:+.8f}', flush=True)
    results[B_over] = errs
    rel = [abs(W - P0) / abs(P0) for (_, W, P0, _, _) in errs]
    sl = np.polyfit(np.log([e[0] for e in errs]), np.log(rel), 1)[0]
    check(f'Thm16 true curved passage work == root reading, error O(sigma^2) (B/sigma={B_over})', rel[-1] < 1e-2 and sl > 1.7, f'rel errs {", ".join(f"{x:.1e}" for x in rel)}; slope {sl:.2f}')
e0_ = results[0.0]
relG = [abs(G1p * W - Cr) / abs(Cr) for (_, W, _, Cr, _) in e0_]
check('Thm18 B=0: Delta G1 = G1\'(E) x work equals the unfiltered current reading sum X.v/|X|^2 (error -> 0 like sigma^2)', relG[-1] < 1e-2 and relG[-1] < relG[0] / 20, ', '.join(f'{x:.1e}' for x in relG))
e15 = results[0.5]
relB = [abs(W - 2 / u * Cr) / abs(W) for (_, W, _, Cr, u) in e15]
nc('Thm16 the B=0 diameter reading is wrong for a B = 0.5 sigma orbit (O(1), not -> 0)', min(relB) > 0.05, ', '.join(f'{x:.2f}' for x in relB))
nc('Thm18 normalisation with G1\' = sqrt(2(E-Uc)) (no 1/2) is off by a factor 2', abs(2 * G1p * e0_[-1][1] / e0_[-1][3] - 2) < 0.05)
# same end-to-end check at a Theorem 18 band energy E = e0/4 in (e0/2, 0) (probe leaves the star between passages)
Eb = st.e0 / 4; G1b = np.sqrt(2 * (Eb - st.Uc)) / 2; rb = []
for sig in (0.2, 0.1, 0.05):
    pr, u = probe(Eb, 0.0, 8 * sig / np.sqrt(2 * (Eb - st.Uc))); Tw = 8 * sig / u
    W = sum(true_work(pr, source(X0, V0, Tw), Tw) for X0, V0 in zip(base_X * sig, base_V * u))
    Cr = sum(X0 @ V0 / (X0 @ X0) for X0, V0 in zip(base_X * sig, base_V * u))
    rb.append(abs(G1b * W - Cr) / abs(Cr))
    print(f'  band E=e0/4 sigma={sig}: G1\'W {G1b * W:+.8f}  C {Cr:+.8f}', flush=True)
check('Thm18 band energy E=e0/4, B=0: Delta G1 equals the current reading, error O(sigma^2)', rb[-1] < 1e-2 and rb[-1] < rb[0] / 10, ', '.join(f'{x:.1e}' for x in rb))

# ---------------- (C) Thm17 window sum ----------------
def window_sum(delta, x0, cap_small=True):
    n = np.arange(-400, 400); x = x0 * np.sqrt(2.0) ** n
    lo = np.minimum(delta, x ** 0.2) if cap_small else np.full_like(x, delta)
    return np.where(x < 1, lo, np.minimum(delta, x ** -0.25)).sum()
worst = 0.0
for delta in np.geomspace(1e-8, 0.5, 30):
    for x0 in np.linspace(1, np.sqrt(2), 9)[:-1]:
        worst = max(worst, window_sum(delta, x0) / (delta * np.log(2 / delta)))
check('Thm17 sum_N min(delta,x^1/5)[x<1] + min(delta,x^-1/4)[x>=1] <= C delta log(2/delta) uniformly in l', worst < 60, f'max ratio {worst:.2f}')
# NEG: without the x^1/5 bound, windows from N = A (x = sqrt(A l)) up to x = 1 each cost delta: unbounded as l -> 0
grow = [np.where((lambda x: (x < 1) & (x >= xA))(np.sqrt(2.0) ** np.arange(-400, 400)), 0.01, 0).sum() for xA in (1e-2, 1e-6, 1e-12)]
nc('Thm17 without the small-impact x^1/5 bound the transition cost is unbounded as l -> 0', grow[2] > 2.5 * grow[0], ', '.join(f'{g_:.2f}' for g_ in grow))

# ---------------- (D) Thm18 linear phase ----------------
Lam = 3.0; ratios = []
for Nn in (1e6, 1e10, 1e14, 1e18):
    d = Nn ** -0.5; P = d ** -0.1
    tt = np.linspace(0, 2 * P, 4001)            # tau = t - t0 (absolute times ~N would lose all precision)
    xi = lambda tau: 0.2 + Lam * ((1 + tau) / Nn) ** (2 / 3) / 2          # drift1 with constant Lam/2 (Hoelder 2/3)
    phi = lambda tau: Lam / 2 * Nn * 3 / 5 * (((1 + tau) / Nn) ** (5 / 3) - (1 / Nn) ** (5 / 3)) + Lam / 2 * (tau / Nn) ** (2 / 3)
    lin = phi(0.0) + tt * (xi(0.0) - 0.2)       # common 0.2*tau dropped from both sides
    diff = np.abs(phi(tt) - lin).max()
    ratios.append(diff / d ** (7 / 6))
check('Thm18 linear phase on a block differs from an admissible phase by O(d^{7/6}) (ratio bounded)', max(ratios) / min(ratios) < 3 and max(ratios) < 50, ', '.join(f'{r:.2f}' for r in ratios))

print('\nRESULT', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
