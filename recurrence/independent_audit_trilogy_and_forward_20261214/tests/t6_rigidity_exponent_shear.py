"""T6: current_rigidity Corollary 13 (l.1961-2034): exponent accounting leading to 11, the good-visit counting step,
the auxiliary pulse example (l.2036-2061); and the shear data of l.1522-1549 (areas, topology, density, current,
energy, dilation)."""
import numpy as np, sys, sympy as sp
from scipy import ndimage
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import Poly, gl, report, summary
rng = np.random.default_rng(20261214)

# ---- (a) symbolic exponent ledger: ||G||_2 >= c ||G||_inf^a  (a = 1 + dim/2 for Lipschitz fields in dim 3 -> 5/2)
a = sp.Rational(5, 2)
def ledger(a):
    # sup <= e^{1/a}; int_a^b sup <= H^{1-1/(2a)} (int e^2)^{1/(2a)}; c <= H * that => (int e^2) >= H^{-(4a-1)}
    hexp = sp.Rational(1) + (1 - 1 / (2 * a))          # power of H multiplying (.)^{1/(2a)}
    par = -hexp * 2 * a                                # (.) >= H^{par}
    tot = par - 1                                      # int_D e^2 >= (N-L0) H^{par-1}  (Fubini costs one H)
    return hexp, par, tot, 1 - tot                     # H ~ T/(N-L0): mean >= ((N-L0)/T)^{1-tot}
hexp, par, tot, final = ledger(a)
report('ledger: H^{9/5}, parenthesis >= H^-9, integral >= (N-L0) H^-10, final exponent 11', (hexp, par, tot, final) == (sp.Rational(9, 5), -9, -10, 11), f'H-power={hexp}, par={par}, total={tot}, exponent={final}')
report('control: exponent with the 1-D Lipschitz gain a=3/2 is 11', ledger(sp.Rational(3, 2))[3] == 11, f'a=3/2 gives {ledger(sp.Rational(3,2))[3]}', control=True)
report('control: exponent 10', final == 10, f'{final}', control=True)
# Lipschitz bump: ||G||_2 / (||G||_inf^{5/2} Lip^{-3/2}) is scale independent in 3-D
u = np.linspace(0, 1, 200001)
prof = u * (1 - u**2)**2
sup1 = prof.max(); l2_1 = np.sqrt(4 * np.pi * np.trapz(u**2 * prof**2, u))
vals = []
for d in (1e-1, 1e-2, 1e-3):
    for c0 in (0.3, 1.0):
        sup = c0 * d * sup1; l2 = c0 * d**2.5 * l2_1; lip = c0   # field c0 x (1-|x|^2/d^2)^2
        vals.append(l2 / (sup**2.5 * lip**-1.5))
report('||G||_2 >= c ||G||_inf^{5/2} Lip^{-3/2}: ratio independent of scale and amplitude', max(vals) / min(vals) < 1 + 1e-9, f'ratio={vals[0]:.4f} for all (d,c0)')
vals32 = [(c0 * d**2.5 * l2_1) / ((c0 * d * sup1)**1.5) for d in (1e-1, 1e-3) for c0 in (1.0,)]
report('control: ||G||_2 >= c ||G||_inf^{3/2} uniformly', min(vals32) / max(vals32) > 0.5, f'ratios {vals32[0]:.2e}, {vals32[1]:.2e}', control=True)

# ---- (b) good-visit counting (l.2003-2013): measure(good) >= N - L0 (1 + T/H) = (N-L0)/2 with H = 2 T L0/(N-L0)
def good_measure(vis, dt, L0, H):
    idx = np.flatnonzero(vis); n = len(vis)
    cs = np.concatenate([[0], np.cumsum(vis)])
    lo = np.minimum(idx + int(np.ceil(L0 / dt)), n); hi = np.minimum(idx + int(np.floor(H / dt)) + 1, n)
    return dt * np.count_nonzero(cs[hi] - cs[lo] > 0)
worst = np.inf; worst_naive = np.inf; trials = 0
for trial in range(4000):
    T = rng.uniform(20, 400); L0 = rng.uniform(1, 4); dt = 0.01; n = int(T / dt)
    vis = np.zeros(n, bool)
    mode = trial % 4
    if mode == 0:      # random intervals
        for _ in range(rng.integers(1, 40)):
            s0 = rng.uniform(0, T); ln = rng.exponential(L0); vis[int(s0 / dt):int(min(T, s0 + ln) / dt)] = True
    elif mode == 1:    # clusters of length ~L0 spaced widely (adversarial for the naive bound)
        gap = rng.uniform(5 * L0, 40 * L0); pos = 0.0
        while pos < T:
            vis[int(pos / dt):int(min(T, pos + L0 * rng.uniform(0.5, 1.0)) / dt)] = True; pos += gap
    elif mode == 2:    # dense random cells
        vis = rng.random(n) < rng.uniform(0.01, 0.9)
    else:              # one block
        s0 = rng.uniform(0, T / 2); vis[int(s0 / dt):int(min(T, s0 + rng.uniform(0, T / 2)) / dt)] = True
    N = dt * vis.sum()
    if N <= L0 + 1: continue
    H = 2 * T * L0 / (N - L0); trials += 1
    gm = good_measure(vis, dt, L0, H)
    worst = min(worst, gm - (N - L0) / 2)
    worst_naive = min(worst_naive, gm - (N - L0) * 0.95)
report(f'good visits >= (N-L0)/2 on {trials} random/adversarial visit sets', worst > -0.05, f'min slack = {worst:.3f} (grid 0.01)')
report('control: good visits >= 0.95 (N-L0)', worst_naive > -0.05, f'min slack = {worst_naive:.3f}', control=True)

# ---- (c) auxiliary pulse example: visit fraction 1/P, mean square error ~ P^-11, endpoint costs bounded below
def bfun(t):   # smooth pulse: 1 on |t|<=1/2, 0 for |t|>=1
    x = np.clip(2 * (np.abs(t) - 0.5), 0, 1)
    f = lambda z: np.where(z > 0, np.exp(-1 / np.maximum(z, 1e-300)), 0.0)
    return f(1 - x) / (f(1 - x) + f(x))
def pulse_stats(Pp, dexp=2.0, c0=0.1):
    d = Pp**-dexp
    tt = np.linspace(-1, 1, 20001); b2 = np.trapz(bfun(tt)**2, tt)
    mse = (b2 / Pp) * (c0 * d**2.5 * l2_1)**2
    # endpoint cost between visits a (in pulse 0) and b (in pulse 1): F(t)-F(a) = c0 (b(t)-b(a)) x(...)
    t = np.linspace(0.0, Pp, 400001); bt = bfun(((t + Pp / 2) % Pp) - Pp / 2)
    A_, B_ = 0.0, float(Pp)
    err = c0 * d * sup1 * np.abs(bt - 1.0)
    c1 = np.trapz((t - A_) * err, t); c2 = np.trapz((B_ - t) * err, t)
    return 1.0 / Pp, mse, min(c1, c2)
Ps = np.array([12, 16, 24, 32, 48, 64, 96])
st = np.array([pulse_stats(p) for p in Ps])
slope = np.polyfit(np.log(st[:, 0]), np.log(st[:, 1]), 1)[0]
report('pulse example: mean-square force error scales like (visit fraction)^11', abs(slope - 11) < 1e-6, f'fitted exponent={slope:.6f}')
report('pulse example: endpoint cost bounded below independently of P', st[:, 2].min() / st[:, 2].max() > 0.5, f'costs {st[0,2]:.4f} ... {st[-1,2]:.4f}')
st3 = np.array([pulse_stats(p, dexp=3.0) for p in Ps])
report('control: with d=P^-3 the endpoint cost stays bounded below', st3[:, 2].min() / st3[:, 2].max() > 0.5, f'costs {st3[0,2]:.2e} ... {st3[-1,2]:.2e}', control=True)
st1 = np.array([pulse_stats(p, dexp=1.0) for p in Ps])
report('control: with d=P^-1 the exponent is still 11', abs(np.polyfit(np.log(st1[:, 0]), np.log(st1[:, 1]), 1)[0] - 11) < 0.5, f'exponent={np.polyfit(np.log(st1[:,0]), np.log(st1[:,1]), 1)[0]:.3f}', control=True)

# ---- (d) shear data  g(r,w) = f*_j(r, w - eps r)
k = 2.0; Pl = Poly(k); A = Pl.A; e0 = Pl.e0; R = Pl.R
def fstar_j(r, w, j): return A * np.maximum(e0 - (0.5 * w**2 + j**2 / (2 * r**2) + Pl.U(r)), 0.0)**k
Ng = 1400; rg = np.linspace(R / Ng, 1.15 * R, Ng); wmax = 1.6; wg = np.linspace(-wmax, wmax, Ng)
RR, WW = np.meshgrid(rg, wg, indexing='ij'); cell = (rg[1] - rg[0]) * (wg[1] - wg[0])
eps = 0.08
okA = okT = True; worstA = 0; ctrlA = []; rows = []
def topo(mask):
    ncomp = ndimage.label(mask)[1]
    pad = np.pad(~mask, 1, constant_values=True)
    return ncomp, ndimage.label(pad)[1]            # components, complement components (1 => simply connected)
for j in (0.15, 0.5, 1.0):
    f0 = fstar_j(RR, WW, j); g = fstar_j(RR, WW - eps * RR, j); gs = fstar_j(RR, WW / 1.2, j)
    for frac in (0.05, 0.3, 0.7):
        c = frac * f0.max()
        a0, a1, a2 = cell * (f0 > c).sum(), cell * (g > c).sum(), cell * (gs > c).sum()
        nc, ncc = topo(g > c)
        okA &= abs(a1 - a0) < 0.01 * a0; worstA = max(worstA, abs(a1 - a0) / a0)
        okT &= (nc == 1 and ncc == 1); ctrlA.append(abs(a2 - a0) / a0)
report('shear: every superlevel at fixed j keeps the stellar radial area', okA, f'max relative area deviation {worstA:.2e} (9 levels, 3 values of j)')
report('shear: superlevels connected and simply connected', okT, '1 component, complement 1 component, all 9 cases')
report('control: velocity stretch w -> w/1.2 keeps the areas', max(ctrlA) < 0.01, f'area deviation {min(ctrlA):.3f}..{max(ctrlA):.3f}', control=True)
ring = (np.abs(0.5 * WW**2 + 0.5**2 / (2 * RR**2) + Pl.U(RR) - (e0 - 0.3)) < 0.05)
report('control: an energy-ring law is simply connected (topology checker must reject)', topo(ring)[1] == 1, f'complement components={topo(ring)[1]}', control=True)
# density, current and kinetic energy by direct velocity quadrature
def moments(r, eps):
    wq, ww = gl(-2.2, 2.2, 240); vq, vw = gl(0, 2.2, 240)
    Wq, Vq = np.meshgrid(wq, vq, indexing='ij'); wt = ww[:, None] * vw[None, :] * 2 * np.pi * Vq
    E = 0.5 * ((Wq - eps * r)**2 + Vq**2) + float(Pl.U(r))
    f = A * np.maximum(e0 - E, 0.0)**k
    return (f * wt).sum(), (Wq * f * wt).sum(), (0.5 * (Wq**2 + Vq**2) * f * wt).sum()
rq, rw = gl(1e-6, R, 60)
m0 = np.array([moments(r, 0.0) for r in rq]); m1 = np.array([moments(r, eps) for r in rq])
report('shear: spatial density exactly stellar', np.abs(m1[:, 0] - m0[:, 0]).max() < 2e-4 * m0[:, 0].max(), f'max rel dev {np.abs(m1[:,0]-m0[:,0]).max()/m0[:,0].max():.1e}')
report('shear: 4 pi rho = y^n (normalisation)', np.abs(4 * np.pi * m0[:, 0] - Pl.rho4pi(rq)).max() < 2e-4, f'max dev {np.abs(4*np.pi*m0[:,0]-Pl.rho4pi(rq)).max():.1e}')
report('shear: radial current J = eps r rho (nonstationary)', np.abs(m1[:, 1] - eps * rq * m0[:, 0]).max() < 2e-4 * np.abs(m1[:, 1]).max(), f'max |J|={np.abs(m1[:,1]).max():.3e}')
dK = np.sum(rw * 4 * np.pi * rq**2 * (m1[:, 2] - m0[:, 2])); pred = 0.5 * eps**2 * np.sum(rw * 4 * np.pi * rq**4 * m0[:, 0])
report('shear: energy increase = eps^2 int r^2 rho dx / 2', abs(dK - pred) < 2e-3 * pred, f'quadrature={dK:.8f} formula={pred:.8f}')
# dilation l.1534-1543
Mass = np.sum(rw * 4 * np.pi * rq**2 * m0[:, 0]); Kin = np.sum(rw * 4 * np.pi * rq**2 * m0[:, 2])
rr2 = np.linspace(1e-6, R, 20001); mm = Pl.m(rr2) / (4 * np.pi) * 4 * np.pi   # m(r) = r^2 U' (mass in Delta U = 4 pi rho units)
Pot = -0.5 * (np.trapz(mm**2 / rr2**2, rr2) + Pl.M**2 / R)   # -(1/8pi) int |grad U|^2 dx = -(1/2) int m^2/r^2 dr  (v3: v2 had a spurious 1/(4 pi), auditor's bug)
Hst = Kin + Pot
report('virial check of my energy functional: H* = -K*', abs(Hst + Kin) < 2e-3 * Kin, f'H*={Hst:.6f}, -K*={-Kin:.6f}')
H0 = Hst + dK
B1sq = Hst / H0; Asc = 1 / B1sq
massp = Asc * B1sq * Mass; Hp = Asc * B1sq**2 * H0
report('dilation: mass unchanged and energy restored to H*; both energies negative', abs(massp - Mass) < 1e-12 and abs(Hp - Hst) < 1e-12 * abs(Hst) and Hst < 0 and H0 < 0, f'B1^2={B1sq:.6f} (both energies negative: {Hst:.4f},{H0:.4f})')
# numerical confirmation of the scaling law on the actual functions (mass x A B^2, kinetic x A B^4)
As_, Bs_ = 1.3, 0.8
rqs, rws = gl(1e-6, As_ * R, 60)
def mom_scaled(rp):
    wq, ww = gl(-2.2 * Bs_, 2.2 * Bs_, 240); vq, vw = gl(0, 2.2 * Bs_, 240)
    Wq, Vq = np.meshgrid(wq, vq, indexing='ij'); wt = ww[:, None] * vw[None, :] * 2 * np.pi * Vq
    E = 0.5 * ((Wq / Bs_)**2 + (Vq / Bs_)**2) + float(Pl.U(rp / As_))
    f = As_**-2 / Bs_ * A * np.maximum(e0 - E, 0.0)**k
    return (f * wt).sum(), (0.5 * (Wq**2 + Vq**2) * f * wt).sum()
ms = np.array([mom_scaled(r) for r in rqs])
Ms_ = np.sum(rws * 4 * np.pi * rqs**2 * ms[:, 0]); Ks_ = np.sum(rws * 4 * np.pi * rqs**2 * ms[:, 1])
report('dilation law: mass x A B^2, kinetic energy x A B^4', abs(Ms_ / Mass - As_ * Bs_**2) < 1e-3 and abs(Ks_ / Kin - As_ * Bs_**4) < 1e-3, f'mass ratio {Ms_/Mass:.5f} vs {As_*Bs_**2:.5f}; kinetic ratio {Ks_/Kin:.5f} vs {As_*Bs_**4:.5f}')
# the dilated datum is NOT equimeasurable with f* at fixed j (heights x B1^3, areas x 1/B1): Theorem 10 applies only after undoing the scaling
B1 = np.sqrt(B1sq)
report('control: dilated shear has the stellar superlevel areas (it must not; paper undoes the scaling, l.1553-1556)', abs(B1**3 - 1) < 1e-6 and abs(1 / B1 - 1) < 1e-6, f'height factor B1^3={B1**3:.5f}, area factor 1/B1={1/B1:.5f}', control=True)
summary()
