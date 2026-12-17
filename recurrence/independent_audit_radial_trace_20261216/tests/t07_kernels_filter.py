"""T07  Theorems 16-17 kernels and the filter H_D, independent implementation.
 (a) (thin) without eta/H_D: direct quadrature of int -u^2 s/R^3 1{|X+sv|<=R(s)} ds  ==  root formula
     1/R(s_-) - 1/R(s_+) for |v|<u;  B=0 gives 2X.v/(u|X|^2);  odd in v;  |K| <= (1+|v|/u)/|X|.
     NEG: root formula applied with |v|>u is wrong;  current formula without the factor 2 is wrong.
 (b) eta-removal support: for |v|<=u_c, B<=lambda S, |X|<4 lambda S, 4 lambda < 1-u_c/u => both root radii < S.
     NEG: lambda violating 4 lambda < 1 - u_c/u admits a root radius >= S.
 (c) theta: 4 dilates, moments 1..7 vanish;  |H_D(X/|X|^2)| ~ D^8 |X|^-9 (slope -9);  ||W||_1 = O(D^2),
     ||grad W||_1 = O(D).  NEG: a single bump (no vanishing moments) decays like D^2|X|^-3 and ||W||_1 diverges
     logarithmically.
 (d) C_N from the field alone: int W.j dX = int w(r) r^2 d_tF(r) dr for a moving spherical population.
     NEG: dropping the r^2 (or the sign) breaks the identity.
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
rng = np.random.default_rng(16)

# ---------------- (a) kernel ----------------
# Run 1 used a fixed-grid trapezoid: nan at s=0 for B=0 and under-resolution of the 1/R^2 peak for small B
# (max rel err 0.13).  Now: locate the indicator transitions on a grid, refine each by bisection on the
# smooth function h(s)=R(s)^2-|X+sv|^2 (no use of the root formula), and integrate each piece adaptively.
from scipy.integrate import quad as squad
from scipy.optimize import brentq
def K_direct(X, v, u, B, L=60.0, n=200001):
    R = lambda s: np.sqrt(B * B + u * u * s * s)
    hfun = lambda s: R(s) ** 2 - np.sum((X + s * v) ** 2)
    sg = np.linspace(-L, L, n); hv = R(sg) ** 2 - np.linalg.norm(X[None, :] + sg[:, None] * v[None, :], axis=1) ** 2
    cuts = [brentq(hfun, sg[i], sg[i + 1], xtol=1e-15) for i in np.nonzero(np.sign(hv[:-1]) != np.sign(hv[1:]))[0]]
    edges = [-L] + cuts + [L]; tot = 0.0
    f = lambda s: -u * u * s / R(s) ** 3
    for a_, b_ in zip(edges[:-1], edges[1:]):
        mid = (a_ + b_) / 2
        if hfun(mid) >= 0:                                   # indicator |X+sv| <= R(s) is one on this piece
            pts = [0.0] if a_ < 0 < b_ else None
            tot += squad(f, a_, b_, points=pts, limit=400, epsabs=1e-13, epsrel=1e-11)[0]
    return tot   # tails beyond +-L: same indicator value on both sides and odd integrand -> cancel
def K_root(X, v, u, B):
    a2 = u * u - v @ v; b1 = -2 * (X @ v); c0 = B * B - X @ X
    disc = b1 * b1 - 4 * a2 * c0
    if disc <= 0: return 0.0
    sm, sp = sorted([(-b1 - np.sqrt(disc)) / (2 * a2), (-b1 + np.sqrt(disc)) / (2 * a2)])
    R = lambda s: np.sqrt(B * B + u * u * s * s)
    return 1 / R(sm) - 1 / R(sp)
errs = []; errs0 = []; odd = []; bnd = []
for _ in range(60):
    u = rng.uniform(0.8, 1.6); X = rng.normal(size=3) * rng.uniform(0.2, 1.0)
    v = rng.normal(size=3); v *= rng.uniform(0, 0.85) * u / np.linalg.norm(v)
    B = rng.choice([0.0, rng.uniform(0, 0.5 * np.linalg.norm(X))])
    kd = K_direct(X, v, u, B); kr = K_root(X, v, u, B)
    errs.append(abs(kd - kr) / max(abs(kr), 1e-3))
    if B == 0.0: errs0.append(abs(kr - 2 * X @ v / (u * X @ X)) / max(abs(kr), 1e-12))
    odd.append(abs(K_root(X, -v, u, B) + kr))
    bnd.append(abs(kr) * np.linalg.norm(X) / (1 + np.linalg.norm(v) / u))
check('Thm16 (thin) direct quadrature == root formula (root) for |v|<u', max(errs) < 2e-3, f'max rel err {max(errs):.1e}')
check('Thm16 B=0: root formula == 2 X.v/(u |X|^2) (sum/product of roots)', max(errs0) < 1e-12, f'max rel err {max(errs0):.1e} over {len(errs0)} cases')
check('Thm16 kernel odd in v (time reflection)', max(odd) < 1e-12)
check('Thm16 |K| <= (1 + |v|/u)/|X| (any root has R >= |X|/(1+|v|/u))', max(bnd) <= 1 + 1e-12, f'max ratio {max(bnd):.3f}')
bad = []
for _ in range(10):
    u = 1.0; X = rng.normal(size=3) * 0.5; v = rng.normal(size=3); v *= rng.uniform(1.3, 2.0) / np.linalg.norm(v)
    kr = K_root(X, v, u, 0.0)
    if kr != 0.0:
        kd = K_direct(X, v, u, 0.0)
        bad.append(abs(kd - kr) / max(abs(kr), 1e-3))
nc('Thm16 root formula applied with |v|>u disagrees with the true kernel (paper uses zero there)', len(bad) > 0 and min(bad) > 0.1, f'min rel err {min(bad):.2f}' if bad else 'no cases')
X = np.array([0.3, 0.1, -0.2]); v = np.array([0.2, -0.1, 0.4]); u = 1.2
nc('Thm16 current formula without the factor 2 (X.v/(u|X|^2)) is wrong', abs(K_root(X, v, u, 0.0) - X @ v / (u * X @ X)) > 0.4 * abs(K_root(X, v, u, 0.0)))

# ---------------- (b) eta removal region ----------------
def root_radii(X, v, u, B):
    a2 = u * u - v @ v; b1 = -2 * (X @ v); c0 = B * B - X @ X; disc = b1 * b1 - 4 * a2 * c0
    if disc <= 0: return []
    ss = [(-b1 - np.sqrt(disc)) / (2 * a2), (-b1 + np.sqrt(disc)) / (2 * a2)]
    return [np.sqrt(B * B + u * u * s * s) for s in ss]
S = 1.0; u = 1.0; uc = 0.6
lam_ok = 0.95 * (1 - uc / u) / 4; worst = 0.0
for _ in range(200000):
    X = rng.normal(size=3); X *= rng.uniform(0, 4 * lam_ok * S) / np.linalg.norm(X)
    v = rng.normal(size=3); v *= rng.uniform(0, uc) / np.linalg.norm(v)
    rr = root_radii(X, v, u, rng.uniform(0, lam_ok * S))
    if rr: worst = max(worst, max(rr))
check('Thm16 for |X|<4 lambda S, |v|<=u_c, B<=lambda S, 4 lambda<1-u_c/u: both root radii < S (G_S difference = 0)', worst < S, f'max root radius {worst:.3f} S')
lam_bad = 0.3; worst_b = 0.0
for _ in range(200000):
    X = rng.normal(size=3); X *= rng.uniform(0.9, 1.0) * 4 * lam_bad * S / np.linalg.norm(X)
    v = -X / np.linalg.norm(X) * uc * rng.uniform(0.98, 1.0)
    rr = root_radii(X, v, u, 0.0)
    if rr: worst_b = max(worst_b, max(rr))
nc('Thm16 with 4 lambda = 1.2 > 1 - u_c/u a root radius reaches S (eta cannot be removed)', worst_b >= S, f'max root radius {worst_b:.3f} S')

# ---------------- (c) theta and H_D ----------------
mp.mp.dps = 40
def bump(r): return mp.e ** (-1 / (1 - r * r)) if r < 1 else mp.mpf(0)
mu = [mp.quad(lambda r: 4 * mp.pi * r ** (2 + 2 * k) * bump(r), [0, 1]) for k in range(4)]
lams = [mp.mpf(1), mp.mpf('0.8'), mp.mpf('0.6'), mp.mpf('0.4')]
Amat = mp.matrix([[lam ** (2 * k) * mu[k] for lam in lams] for k in range(4)])     # mass of dilate = mu0 (mass-preserving per dilate)
cvec = mp.lu_solve(Amat, mp.matrix([1, 0, 0, 0]))
def theta(r):   # radial kernel on R^3, support in the unit ball
    return sum(cvec[i] * bump(r / lams[i]) / lams[i] ** 3 for i in range(4))
mom = [mp.quad(lambda r: 4 * mp.pi * r ** (2 + 2 * k) * theta(r), [0, 0.4, 0.6, 0.8, 1]) for k in range(4)]
check('Thm16 theta has mass one and vanishing radial moments of degree 2,4,6 (odd ones vanish by symmetry)', abs(mom[0] - 1) < 1e-25 and max(abs(m_) for m_ in mom[1:]) < 1e-25, ', '.join(mp.nstr(m_, 3) for m_ in mom))
# H_D(X/|X|^2) = W_D with W_D(DY) = W_1(Y)/D exactly (homogeneity), so ||W_D||_1 = D^2 ||W_1||_1 and
# ||grad W_D||_1 = D ||grad W_1||_1: the substantive claims are FINITENESS (decay ~ r^-9) at D = 1.
# Radial component via closed-form sphere means of log: A = F(r+q) - F(|r-q|), F = s^2 log s/2 - s^2/4,
# M_q(r) = A/(2qr), W(r) = 1/r - int 4 pi q^2 theta(q) M_q'(r) dq,  W' = -1/r^2 - int 4 pi q^2 theta M_q''.
def Mp_mp(r, q):
    s = 1 if r > q else -1; a_ = abs(r - q)
    F = lambda x: x * x * mp.log(x) / 2 - x * x / 4 if x > 0 else mp.mpf(0)
    F1 = lambda x: x * mp.log(x) if x > 0 else mp.mpf(0)
    A = F(r + q) - F(a_); A1 = F1(r + q) - s * F1(a_)
    return A1 / (2 * q * r) - A / (2 * q * r * r)
def single(r): return bump(r) / mu[0]
def W_mp(r, ker):
    return 1 / r - mp.quad(lambda q: 4 * mp.pi * q * q * ker(q) * Mp_mp(r, q), [0, 0.4, 0.6, 0.8, 1])
rs = [mp.mpf(x) for x in (3, 5, 10, 20)]
vals = [abs(W_mp(r, theta)) for r in rs]; vals1 = [abs(W_mp(r, single)) for r in rs]
sl = float(mp.log(vals[-1] / vals[0]) / mp.log(rs[-1] / rs[0])); sl1 = float(mp.log(vals1[-1] / vals1[0]) / mp.log(rs[-1] / rs[0]))
print('  D=1: |W|(r) r^9:', ', '.join(mp.nstr(v * r ** 9, 6) for v, r in zip(vals, rs)), f'; slope {sl:.3f}')
print('  single bump |W|(r) r^3:', ', '.join(mp.nstr(v * r ** 3, 6) for v, r in zip(vals1, rs)), f'; slope {sl1:.3f}')
check('Thm16 filtered weight H_D(X/|X|^2) decays like D^8 |X|^-9 (log-slope -9 for r/D in [3,20])', abs(sl + 9) < 0.05)
nc('Thm16 without vanishing moments the decay is only D^2 |X|^-3 (slope -3)', abs(sl1 + 3) < 0.05)
# double-precision L1 integrals at D = 1
from scipy.integrate import quad as squad
cf = [float(c) for c in cvec]; lf = [float(l) for l in lams]; mu0 = float(mu[0])
def bump_f(x): return np.exp(-1 / (1 - x * x)) if abs(x) < 1 else 0.0
def theta_f(q): return sum(cf[i] * bump_f(q / lf[i]) / lf[i] ** 3 for i in range(4))
def single_f(q): return bump_f(q) / mu0
def F_(x): return x * x * np.log(x) / 2 - x * x / 4 if x > 0 else 0.0
def F1_(x): return x * np.log(x) if x > 0 else 0.0
def F2_(x): return np.log(x) + 1 if x > 0 else 0.0
def derivs(r, q):
    s = 1.0 if r > q else -1.0; a_ = abs(r - q)
    A = F_(r + q) - F_(a_); A1 = F1_(r + q) - s * F1_(a_); A2 = F2_(r + q) - F2_(a_)
    M1 = A1 / (2 * q * r) - A / (2 * q * r * r)
    M2 = A2 / (2 * q * r) - A1 / (q * r * r) + A / (q * r ** 3)
    return M1, M2
def W_and_dW(r, ker):
    pts = [r] if r < 1 else None
    i1 = squad(lambda q: 4 * np.pi * q * q * ker(q) * derivs(r, q)[0], 0, 1, points=pts, limit=200, epsabs=1e-15, epsrel=1e-12)[0]
    i2 = squad(lambda q: 4 * np.pi * q * q * ker(q) * derivs(r, q)[1], 0, 1, points=pts, limit=200, epsabs=1e-15, epsrel=1e-12)[0]
    return 1 / r - i1, -1 / r ** 2 - i2
gx, gw = np.polynomial.legendre.leggauss(24)
def l1_upto(Rmax, ker):
    edges = np.concatenate([np.linspace(0, 1, 9)[:-1], np.geomspace(1, Rmax, 25)])
    n0 = n1 = 0.0
    for a_, b_ in zip(edges[:-1], edges[1:]):
        for x, w in zip(gx, gw):
            r = (a_ + b_) / 2 + (b_ - a_) / 2 * x
            W, dW = W_and_dW(r, ker)
            n0 += w * (b_ - a_) / 2 * 4 * np.pi * r * r * abs(W)
            n1 += w * (b_ - a_) / 2 * 4 * np.pi * r * r * (abs(dW) + 2 * abs(W) / r)
    return n0, n1
Rs = (5.0, 10.0, 20.0)
nt = [l1_upto(R, theta_f) for R in Rs]; ns = [l1_upto(R, single_f) for R in Rs]
print('  int_0^R |W|, |grad W| (theta):', '; '.join(f'R={R}: {a:.8f}, {b:.8f}' for R, (a, b) in zip(Rs, nt)))
print('  int_0^R |W| (single bump):', '; '.join(f'R={R}: {a:.6f}' for R, (a, b) in zip(Rs, ns)))
check('Thm18 (sample) ||W_1||_1 and ||grad W_1||_1 finite (integrals stable from R=10 to 20 to 1e-6), so O(D^2), O(D)',
      abs(nt[2][0] - nt[1][0]) < 1e-6 * nt[2][0] and abs(nt[2][1] - nt[1][1]) < 1e-6 * nt[2][1])
nc('Thm18 with a single bump ||W||_1 grows by ~const per doubling of R (log divergence)',
   (ns[2][0] - ns[1][0]) > 0.5 * (ns[1][0] - ns[0][0]) > 1e-3, f'increments {ns[1][0] - ns[0][0]:.4f}, {ns[2][0] - ns[1][0]:.4f}')

# ---------------- (d) C_N from the field alone ----------------
npart = 20000
Xp = rng.normal(size=(npart, 3)) * 0.5; Vp = rng.normal(size=(npart, 3)) * 0.3
wfun = lambda r: 1.0 / r * np.exp(-r * r) * (1 - np.exp(-(r / 0.05) ** 4))     # stand-in radial weight
C_direct = np.mean(np.sum(wfun(np.linalg.norm(Xp, axis=1))[:, None] * Xp / np.linalg.norm(Xp, axis=1)[:, None] * Vp, axis=1))
# Runs 1-2 (grid 4e4/1e5, h 5e-3/1e-3) showed 1.5%/8% differences.  Diagnostic t07b_cn_debug: this is
# trapezoid noise on the per-particle crossing boxes, amplified because C_N is a strongly cancelling signed
# sum; it falls to ~1e-3 on a 4e5 grid for every h.  Hence grid 4e5, h 5e-3, unchanged 2% criterion.
rg = np.linspace(1e-4, 4, 400001); h = 5e-3
def Menc(tt):
    rr = np.linalg.norm(Xp + tt * Vp, axis=1); return np.searchsorted(np.sort(rr), rg) / npart
dtF = (-(Menc(h) - Menc(-h)) / (2 * h)) / rg ** 2          # F = -M_enc/r^2
C_field = np.trapezoid(wfun(rg) * rg ** 2 * dtF, rg) / (4 * np.pi) * 4 * np.pi   # int w(r) r^2 d_tF dr
print(f'  C_N particle = {C_direct:.6e},  C_N from d_tF = {C_field:.6e}')
check('Thm17 C_N = int W.j dX equals int w(r) r^2 d_t F(r) dr (field-only measurement)', abs(C_field - C_direct) < 0.02 * abs(C_direct), f'rel diff {abs(C_field - C_direct) / abs(C_direct):.1e}')
C_bad = np.trapezoid(wfun(rg) * dtF, rg)
nc('Thm17 the same identity without the r^2 weight fails', abs(C_bad - C_direct) > 0.2 * abs(C_direct))

print('\nRESULT', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
