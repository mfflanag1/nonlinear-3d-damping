"""T5. Adversarial search against XVI Lemma 10 (obs) in a multi-scale family.

Lemma 10:  M_x V = 0  ==>  |<V,K V>| <= C_w x ||V||^2, uniformly at small x.
Its proof gives the stronger stability form (valid as written for k < 2)
        <V,K V>  <=  C ( x ||V||^2 + <V,M_x V> ).
We compute the best constant on finite families of radial profiles,
        rho(x) = sup_V <V,K V> / ( x ||V||^2 + <V,M_x V> ),
where the families contain wave packets from the centre outwards with
increasing oscillation.  The quadratic forms are built from my own orbit
integrals: K from radial time means on the support of w, M_x from the slow
coefficient on the resonant curve j g(E,j) = x, eq. (13).

A finite family always has rho(0) < infinity (Abel injectivity), so the
meaningful outputs are (i) saturation of rho as the family is refined in
frequency and towards the centre, (ii) no growth as x decreases.
Control that must fail: M_x observed only at energies above the weight patch,
where the diameter transform no longer controls K with a uniform constant.
This is a finite-dimensional cutoff computation: evidence for that
calculation only, not a proof of the lemma.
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


def bump(s):
    s = np.asarray(s, dtype=float)
    out = np.zeros_like(s)
    ins = np.abs(s) < 1
    out[ins] = np.exp(1.0 - 1.0 / (1.0 - s[ins] ** 2))
    return out


star = Star(1.5)
ec, de = star.U0 + 0.55, 0.15
jc_low = star.jcirc(ec - de)
jcen, dj = 0.5 * jc_low, 0.3 * jc_low
estar = star.e0 - star.U0

# ---- family of radial profiles --------------------------------------------
CENTRES = 0.03 * 1.6 ** np.arange(12)          # 0.03 ... 5.3
MULTS = (0.0, 3.0, 6.0, 12.0, 24.0)            # kappa * sigma
spec = []                                      # (rc, sigma, kappa, phase, level)
for rc in CENTRES:
    sg = 0.4 * rc
    for lev, mu in enumerate(MULTS):
        if mu == 0.0:
            spec.append((rc, sg, 0.0, 0, lev))
        else:
            spec.append((rc, sg, mu / sg, 0, lev))
            spec.append((rc, sg, mu / sg, 1, lev))
spec = np.array(spec)
RC, SG, KA, PH, LEV = spec.T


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


# energy Gram matrix  int (v'^2 r^2 + 6 v^2) dr  (unit mean-square harmonic)
lr = np.linspace(np.log(1e-5), np.log(14.0), 120001)
rr = np.exp(lr)
wq = np.full_like(rr, lr[1] - lr[0]) * rr
wq[0] *= 0.5; wq[-1] *= 0.5
F, dF = funcs(rr), dfuncs(rr)
G = (dF * (wq * rr**2)) @ dF.T + 6 * (F * wq) @ F.T
nrm = np.sqrt(np.diag(G))
print(f"family: {len(spec)} wave packets, centres {CENTRES[0]:.3f}..{CENTRES[-1]:.2f}, "
      f"kappa*sigma in {MULTS}; Gram condition number {np.linalg.cond(G / np.outer(nrm, nrm)):.2e}")

# ---- K on the weight patch -------------------------------------------------
t0 = time.time()
xg, wg = np.polynomial.legendre.leggauss(28)
K = np.zeros_like(G)
rmin, rmax = np.inf, 0.0
for xe, we in zip(xg, wg):
    E = ec + de * xe
    for xj, wj in zip(xg, wg):
        j = jcen + dj * xj
        o = star.orbit(E, j)
        mean, _ = coefficients(star, o, funcs)
        wt = bump(xe) * bump(xj)
        K += 0.25 * we * wj * de * dj * float(wt) * 8 * np.pi**2 * j * o["T"] * np.outer(mean, mean)
        rmin, rmax = min(rmin, np.sqrt(o["um"])), max(rmax, np.sqrt(o["up"]))
print(f"weight patch reaches radii {rmin:.3f}..{rmax:.3f}; star radius {star.R:.3f} ({time.time()-t0:.0f} s)")


# ---- M_x on the resonant curve ---------------------------------------------
def Mx(x, emin_frac=None):
    """Return the form (13), the lowest energy with a slow root, and node count."""
    gl, wl = np.polynomial.legendre.leggauss(16)
    edges = estar * 2.0 ** (-0.5 * np.arange(0, 34))[::-1]
    M = np.zeros_like(G)
    elow, nn = None, 0
    for a, b in zip(edges[:-1], edges[1:]):
        for s, ws in zip(gl, wl):
            e = 0.5 * (a + b) + 0.5 * (b - a) * s
            if emin_frac is not None and e < emin_frac * estar:
                continue
            E = star.U0 + e
            jc = star.jcirc(E)
            f = lambda j: star.omega_slow(E, j) - x
            if f(0.9 * jc) <= 0:
                continue                      # no slow root on the radial strip
            jx = brentq(f, 1e-9 * jc, 0.9 * jc, xtol=1e-14, rtol=1e-12)
            hh = 1e-3 * jx
            slope = (star.omega_slow(E, jx + hh) - star.omega_slow(E, jx - hh)) / (2 * hh)
            o = star.orbit(E, jx)
            g = 2 * o["H"] / o["T"]
            _, slow = coefficients(star, o, funcs)
            mu = 0.375 * 8 * np.pi**2 * star.p(E) * o["T"] / (g * slope) * 0.5 * (b - a) * ws
            M += mu * np.outer(slow, slow)
            elow = e if elow is None else min(elow, e)
            nn += 1
    return M, elow, nn


def rho(Kf, Mf, Gf, x, vec=False):
    B = Mf + x * Gf
    s = np.sqrt(np.diag(B))
    val, V = eigh(Kf / np.outer(s, s), B / np.outer(s, s))
    return (val[-1], V[:, -1] / s) if vec else val[-1]


XS = (0.04, 0.02, 0.01, 0.005, 0.0025, 0.0012, 0.0006, 0.0003, 0.00015, 0.000075, 0.0000375)
levels = range(1, len(MULTS))
table = np.zeros((len(XS), len(MULTS) - 1))
ctrl = np.zeros(len(XS))
free = np.zeros(len(XS))
elows = np.zeros(len(XS))
cut_frac = (ec + de - star.U0) / estar * 1.05          # observe only energies above the patch
uJ = float(star.U(np.array([rmin**2]))[0] - star.U0)   # lowest potential level reached by the patch
print(f"patch inner level u_J = U(r_min)-U(0) = {uJ:.5f}")
print("\n   x       e_low/x  e_low/u_J nodes |  rho by frequency level (kappa*sigma <= 3, 6, 12, 24) | control rho_cut | sup K/(x|V|^2) | maximiser centre")
for ix, x in enumerate(XS):
    M, elow, nn = Mx(x)
    Mc, _, _ = Mx(x, emin_frac=cut_frac)
    elows[ix] = elow
    for il, lev in enumerate(levels):
        sel = LEV <= lev
        table[ix, il] = rho(K[np.ix_(sel, sel)], M[np.ix_(sel, sel)], G[np.ix_(sel, sel)], x)
    _, vec = rho(K, M, G, x, vec=True)
    share = np.array([np.sum((vec[RC == rc] * nrm[RC == rc]) ** 2) for rc in CENTRES])
    ctrl[ix] = rho(K, Mc, G, x)
    free[ix] = rho(K, 0 * M, G, x)
    print(f" {x:8.5f}  {elow/x:7.2f}  {elow/uJ:7.2f}  {nn:5d} | " + "  ".join(f"{v:9.4f}" for v in table[ix])
          + f" | {ctrl[ix]:10.3f} | {free[ix]:10.3f} | r_c = {CENTRES[share.argmax()]:.3f}   ({time.time()-t0:.0f} s)",
          flush=True)

below = elows < 0.5 * uJ           # rates for which every energy level reached by the patch is observed
print("rates below the patch threshold (e_low < u_J/2):", np.array(XS)[below])
sat = (table[:, -1] / table[:, -2]).max()
check("rho is stable under the last frequency refinement (level 4 vs level 3, every x)",
      sat < 1.10, f"largest ratio {sat:.4f}; level 4 vs level 2 at the smallest x: {table[-1,-1]/table[-1,1]:.3f}")
check("at least three rates lie below the patch threshold", below.sum() >= 3)
rb = table[below, -1]
check("rho does not grow as x decreases below the patch threshold",
      rb[-1] < 1.25 * rb[0], f"rho = {rb}")
print(f"largest rho over all rates: {table[:, -1].max():.4f} at x = {XS[int(table[:, -1].argmax())]}"
      "  (above the threshold the constant is inflated by profiles hidden below e_low)")
check("constrained supremum is O(x): rho*x far below the unconstrained norm of K",
      table[-1, -1] * XS[-1] < 0.01 * free[0] * XS[0],
      f"rho*x = {table[-1,-1]*XS[-1]:.3e}, ||K|| ~ {free[0]*XS[0]:.3e}")
cg = ctrl[-1] / ctrl[0]
check("control: observing only energies above the patch loses the uniform constant",
      ctrl[-1] > 20 * table[-1, -1] and cg > 0.25 * XS[0] / XS[-1],
      f"rho_cut grows by {cg:.1f} while x falls by {XS[0]/XS[-1]:.0f}; rho_cut/rho = {ctrl[-1]/table[-1,-1]:.1f}")
print("FAILURES", fails)
sys.exit(1 if fails else 0)
