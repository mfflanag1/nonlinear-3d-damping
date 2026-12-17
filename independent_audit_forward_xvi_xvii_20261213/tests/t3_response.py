"""T3 (revised). Streaming response of XVI eqs. (12), (14)-(16) by brute force.

For f = w(E,j) L_3 and V = v2(r) Y_{2m} the quantity
   Z(gamma) = <V, S* h>,   (D - i zeta) h = -{w L_3, V},   zeta = i gamma,
is computed in Cartesian phase space with no action variables:
   Z = - int q(z) int_0^inf e^{-gamma t} conj V(x(t)) dt dz,   q = {w L_3, V}.
Sampling uses only the elementary Jacobian d^3x d^3v = j dr dv_r dj dOmega da.

The audited channel formula (derived independently in REVIEW.md, and equal to
the manuscript's -eps m K/zeta + eps zeta S* R (1-P)(A^2-zeta^2)^{-1} S) is
   Z = i m int dgamma { (1/4) w |W_00|^2 / gamma
        + (1/4) sum_{h>=1} w |W_h0|^2 2 gamma/(om_h0^2+gamma^2)
        + (3/8) sum_h [w + (j/3)(w_E om_h2 + 2 w_j)] |W_h2|^2 2 gamma/(om_h2^2+gamma^2) },
   dgamma = 8 pi^2 j T dE dj,  om_hnu = (2 pi h + nu Delta)/T.
The first version of this test (t3_pole_v1_misdesigned.py) compared with the
pole alone at gamma comparable to the slow frequencies j g; that comparison was
wrong by design and is kept only as a record.

Controls that must fail: pole only; weights 1/4 and 3/8 exchanged; opposite
sign of m; the term J (w_E A + w_j N) of R dropped; slow frequency doubled.
"""
import sys
import time
import numpy as np
from scipy.stats import qmc
from lane import Star, panels
from nbody import Field, Y2

fails = 0
GAMMAS = np.array([0.08, 0.04, 0.02])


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


def w_of(E, j):
    return bump((E - ec) / de) * bump((j - jcen) / dj)


def v2(r):
    return r**2 / (1.0 + r**2) ** 1.5


def Vfun(x, m):
    r = np.sqrt(np.einsum("ij,ij->i", x, x))
    return v2(r) * Y2(x, m)


def wJ(x, v):
    E = 0.5 * np.einsum("ij,ij->i", v, v) + star.U(np.einsum("ij,ij->i", x, x))
    L = np.cross(x, v)
    j = np.sqrt(np.einsum("ij,ij->i", L, L))
    return w_of(E, j) * L[:, 2]


# ---- channel prediction ----------------------------------------------------
def channel_parts(E, j, hmax=10):
    o = star.orbit(E, j)
    th, wt = panels(o, per=20)
    t, phi, u, Qm = star.half_path(o, th)
    dt = 0.5 * Qm * wt
    vv = v2(np.sqrt(u))
    T, Delta = o["T"], o["Delta"]
    out = []
    for nu in (0, 2):
        for h in range(-hmax, hmax + 1):
            om = (2 * np.pi * h + nu * Delta) / T
            W = 2 * np.sum(vv * np.cos(nu * phi - om * t) * dt) / T
            out.append((h, nu, om, W))
    return o, out


def prediction(variant="full"):
    xg, wg = np.polynomial.legendre.leggauss(32)
    Z = np.zeros(len(GAMMAS))
    slow_range = [np.inf, 0.0]
    eps = 1e-6
    for xe, we in zip(xg, wg):
        E = ec + de * xe
        for xj, wj_ in zip(xg, wg):
            j = jcen + dj * xj
            w = w_of(E, j)
            wE = (w_of(E + eps, j) - w_of(E - eps, j)) / (2 * eps)
            wj = (w_of(E, j + eps) - w_of(E, j - eps)) / (2 * eps)
            o, parts = CH[(xe, xj)]
            meas = we * wj_ * de * dj * 8 * np.pi**2 * j * o["T"]
            b0, b2 = (0.25, 0.375) if variant != "swap" else (0.375, 0.25)
            for h, nu, om, W in parts:
                if nu == 0:
                    if h == 0:
                        Z += meas * b0 * w * W**2 / GAMMAS
                    elif h > 0 and variant != "pole":
                        Z += meas * b0 * w * W**2 * 2 * GAMMAS / (om**2 + GAMMAS**2)
                elif variant != "pole":
                    if h == -1:
                        slow_range = [min(slow_range[0], om), max(slow_range[1], om)]
                        if variant == "double":
                            om = 2 * om
                    num = w if variant == "noJ" else w + (j / 3) * (wE * om + 2 * wj)
                    Z += meas * b2 * num * W**2 * 2 * GAMMAS / (om**2 + GAMMAS**2)
    return Z, slow_range


t0 = time.time()
xg, _ = np.polynomial.legendre.leggauss(32)
CH = {(xe, xj): channel_parts(ec + de * xe, jcen + dj * xj) for xe in xg for xj in xg}
pred, srange = prediction()
print(f"patch: E-U0 in [0.40,0.70], j in [{jcen-dj:.4f},{jcen+dj:.4f}]; slow frequencies j g in "
      f"[{srange[0]:.4f},{srange[1]:.4f}]; damping rates {GAMMAS}")
print("prediction Im Z / m          :", pred, f"({time.time()-t0:.0f} s)", flush=True)
variants = {v: prediction(v)[0] for v in ("pole", "swap", "noJ", "double")}

# ---- brute force -----------------------------------------------------------
rmax = np.sqrt(star.uE(ec + de)) * 1.0001
vmax = np.sqrt(2 * (ec + de - star.U0)) * 1.0001
field = Field(star)
hfd = 1e-5
dt = 0.025
nstep = int(round(12.0 / GAMMAS.min() / dt))
results = []
for seed in (11, 23, 37):
    pts = qmc.Sobol(6, scramble=True, seed=seed).random_base2(18)
    ncand = len(pts)
    r = rmax * pts[:, 0]
    vr = vmax * (2 * pts[:, 1] - 1)
    jj = jcen + dj * (2 * pts[:, 2] - 1)
    ct = 2 * pts[:, 3] - 1
    ph = 2 * np.pi * pts[:, 4]
    al = 2 * np.pi * pts[:, 5]
    vol = rmax * (2 * vmax) * (2 * dj) * 4 * np.pi * 2 * np.pi
    E = 0.5 * vr**2 + 0.5 * (jj / np.maximum(r, 1e-12)) ** 2 + star.U(r * r)
    keep = np.abs(E - ec) < de
    r, vr, jj, ct, ph, al = (a[keep] for a in (r, vr, jj, ct, ph, al))
    st = np.sqrt(1 - ct**2)
    n = np.stack([st * np.cos(ph), st * np.sin(ph), ct], axis=1)
    e1 = np.stack([ct * np.cos(ph), ct * np.sin(ph), -st], axis=1)
    e2 = np.stack([-np.sin(ph), np.cos(ph), np.zeros_like(ph)], axis=1)
    x = r[:, None] * n
    v = vr[:, None] * n + (jj / r)[:, None] * (np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2)
    weight = jj * vol / ncand
    gv = np.empty_like(v)
    gx = np.empty(x.shape, dtype=complex)
    for a in range(3):
        e = np.zeros(3); e[a] = hfd
        gv[:, a] = (wJ(x, v + e) - wJ(x, v - e)) / (2 * hfd)
        gx[:, a] = (Vfun(x + e, 2) - Vfun(x - e, 2)) / (2 * hfd)
    q = -np.einsum("ij,ij->i", gv, gx)              # {w L_3, V} for m = +2
    acc = np.zeros((len(GAMMAS), len(x)), dtype=complex)
    cv = np.conj(Vfun(x, 2))
    acc += 0.5 * dt * cv[None, :]
    decay = np.exp(-GAMMAS * dt)
    fac = np.ones(len(GAMMAS))
    t1 = time.time()
    for k in range(1, nstep + 1):
        field.step(x, v, dt)
        fac = fac * decay
        cv = np.conj(Vfun(x, 2))
        acc += (dt * fac)[:, None] * cv[None, :]
    Z = -np.array([np.sum(weight * q * acc[i]) for i in range(len(GAMMAS))])
    results.append(Z)
    print(f"seed {seed}: {keep.sum()} of {ncand} points in the patch, {nstep} steps, "
          f"{time.time()-t1:.0f} s", flush=True)
    print("   Im Z(m=+2)/2 :", Z.imag / 2)
    print("   Re Z(m=+2)   :", Z.real, flush=True)

res = np.array(results)
num = res.imag.mean(axis=0) / 2
spread = res.imag.std(axis=0, ddof=1) / 2 / np.sqrt(len(res))
rel = num / pred - 1
print("\nbrute force Im Z / m         :", num)
print("standard error over seeds    :", spread)
print("relative deviation from the audited formula:", rel)
tol = np.maximum(4 * spread / pred, 4e-3)
check("full channel formula (weights 1/4, 3/8, 3/8; R; dgamma; slow frequency)",
      np.all(np.abs(rel) < tol), f"tolerances {tol}")
for name, label in (("pole", "pole term alone"), ("swap", "weights 1/4 and 3/8 exchanged"),
                    ("noJ", "J (w_E A + w_j N) dropped from R"), ("double", "slow frequency doubled")):
    dev = num / variants[name] - 1
    check(f"control: {label} is rejected", np.any(np.abs(dev) > 5 * tol), f"deviations {dev}")
check("control: opposite sign of m is rejected", np.all(np.abs(-num / pred - 1) > 1.9))
# Z(m=-2) is the complex conjugate of Z(m=+2) identically, so oddness in m is
# the statement Re Z = 0 (velocity-reversal pairing).
rez = np.abs(res.real.mean(axis=0)) / (2 * pred)
sez = res.real.std(axis=0, ddof=1) / np.sqrt(len(res)) / (2 * pred)
check("Re Z = 0 on the imaginary axis (pairing of opposite frequencies)",
      np.all(rez < np.maximum(4 * sez, 4e-3)), f"|Re Z|/|Z| = {rez}, standard errors {sez}")
print("FAILURES", fails)
sys.exit(1 if fails else 0)
