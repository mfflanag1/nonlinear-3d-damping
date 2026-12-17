"""T3. The static pole -eps*m*K/zeta of XVI eq. (14)-(16), by brute force.

For a streaming population w(E,j) L_3 and a degree-two potential
V = v2(r) Y_{2m}, the manuscript asserts that the streaming part of
<V, F(zeta) V> is  -(eps m / zeta) <V,K V> + O(eps zeta),
<V,K V> = (1/4) int w |radial time mean of v2|^2 dgamma,  dgamma = 8 pi^2 j T dE dj.

Here that part is computed with no action variables at all:
  (D - i zeta) h = -{w L_3, V},   <V, S* h> = - int q(z) int_0^inf e^{i zeta t} conj V(x(t)) dt dz,
with q = {w L_3, V} from finite differences in Cartesian phase space, z sampled
by a scrambled Sobol sequence in a six-dimensional box, and x(t) integrated
directly.  zeta = i*gamma, so the prediction is  i m K / gamma + i gamma D.
Controls that must fail: the opposite sign of m, and the weight 3/8 in place of 1/4.
"""
import sys
import numpy as np
from scipy.stats import qmc
from lane import Star, coefficients
from nbody import Field, Y2

fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
    if not ok:
        fails += 1


def bump(s):
    out = np.zeros_like(s)
    ins = np.abs(s) < 1
    out[ins] = np.exp(1.0 - 1.0 / (1.0 - s[ins] ** 2))
    return out


star = Star(1.5)
ec, de = star.U0 + 0.55, 0.15
jc_low = star.jcirc(ec - de)
jcen, dj = 0.5 * jc_low, 0.3 * jc_low
print(f"k=1.5 patch: E-U0 in [{0.55-0.15:.2f},{0.55+0.15:.2f}], j in [{jcen-dj:.4f},{jcen+dj:.4f}], "
      f"j_circ at lowest energy {jc_low:.4f}")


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


# ---- prediction from the manuscript formula -------------------------------
xg, wg = np.polynomial.legendre.leggauss(28)
KV = 0.0
for xe, we in zip(xg, wg):
    E = ec + de * xe
    for xj, wj in zip(xg, wg):
        j = jcen + dj * xj
        o = star.orbit(E, j)
        mean, _ = coefficients(star, o, lambda r: v2(r)[None, :])
        KV += we * wj * de * dj * w_of(np.array([E]), np.array([j]))[0] \
            * mean[0] ** 2 * 8 * np.pi**2 * j * o["T"]
KV *= 0.25
print(f"predicted <V,K V> = {KV:.8f}")

# ---- brute force -----------------------------------------------------------
rmax = np.sqrt(star.uE(ec + de)) * 1.0001
vmax = np.sqrt(2 * (ec + de - star.U0)) * 1.0001
field = Field(star)
h = 1e-5
res = {}
for seed in (11, 23):
    pts = qmc.Sobol(6, scramble=True, seed=seed).random_base2(21)
    x = (2 * pts[:, :3] - 1) * rmax
    v = (2 * pts[:, 3:] - 1) * vmax
    vol = (2 * rmax) ** 3 * (2 * vmax) ** 3
    ncand = len(x)
    keep = wJ(x, v) != 0
    x, v = x[keep].copy(), v[keep].copy()
    print(f"seed {seed}: {keep.sum()} of {ncand} box points lie in the patch")
    # gradient of wJ in v and of V in x by central differences
    gv = np.empty_like(v)
    for a in range(3):
        e = np.zeros(3); e[a] = h
        gv[:, a] = (wJ(x, v + e) - wJ(x, v - e)) / (2 * h)
    for m in (2, -2):
        gx = np.empty(x.shape, dtype=complex)
        for a in range(3):
            e = np.zeros(3); e[a] = h
            gx[:, a] = (Vfun(x + e, m) - Vfun(x - e, m)) / (2 * h)
        q = -np.einsum("ij,ij->i", gv, gx)          # {wJ, V}
        for gam in (0.08, 0.04):
            dt = 0.025
            nstep = int(round(14.0 / gam / dt))
            xx, vv = x.copy(), v.copy()
            acc = 0.5 * np.conj(Vfun(xx, m)) * dt
            for n in range(1, nstep + 1):
                field.step(xx, vv, dt)
                wt = dt if n < nstep else 0.5 * dt
                acc += wt * np.exp(-gam * n * dt) * np.conj(Vfun(xx, m))
            val = -(vol / ncand) * np.sum(q * acc)
            res[(seed, m, gam)] = val
            print(f"  m={m:+d} gamma={gam}: <V,S*h> = {val.real:+.6e} {val.imag:+.6e} i ;"
                  f"  gamma*Im/m = {gam*val.imag/m:.8f}")

for m in (2, -2):
    est = []
    for seed in (11, 23):
        a, b = res[(seed, m, 0.08)], res[(seed, m, 0.04)]
        k1, k2 = 0.08 * a.imag / m, 0.04 * b.imag / m
        est.append((4 * k2 - k1) / 3)     # removes the gamma^2 term
    est = np.array(est)
    mean = est.mean()
    print(f"m={m:+d}: Richardson estimates {est}, ratio to prediction {mean/KV:.6f}")
    check(f"pole coefficient and sign for m={m:+d}", abs(mean / KV - 1) < 5e-3,
          f"ratio {mean/KV:.6f}, seed spread {abs(est[0]-est[1])/KV:.1e}")
    check(f"control: opposite sign of m is rejected (m={m:+d})", abs(-mean / KV - 1) > 1.9)
    check(f"control: channel weight 3/8 instead of 1/4 is rejected (m={m:+d})",
          abs(mean / (1.5 * KV) - 1) > 0.3)
    rp = max(abs(res[(s, m, g)].real) for s in (11, 23) for g in (0.08, 0.04))
    print(f"   largest real part {rp:.2e} (prediction: zero for zeta on the imaginary axis)")
    check(f"streaming response is purely imaginary on the imaginary axis (m={m:+d})",
          rp < 2e-3 * KV / 0.08)
print("FAILURES", fails)
sys.exit(1 if fails else 0)
