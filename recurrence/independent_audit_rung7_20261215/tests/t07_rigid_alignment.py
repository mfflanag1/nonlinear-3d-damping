"""T07  rigid alignment (virial Thm 15 last step; angle_time Thm 15 'independent
rigid alignments').

Claim (angle_time): for nonnegative radial densities rho1, rho2,
<F1, F2(.-y)> = 4 pi Phi(y),  Phi(y) = int (-U1)(x) rho2(x-y) dx,
is maximal at y = 0, so the best rigid distance is the centered one.
Check: Phi non-increasing in |y| for pairs of Lane-Emden profiles of different
index and scale; the distance-squared |F1|^2+|F2|^2-8 pi Phi(y) is minimal at 0.
Also check the template inequality used in both papers:
(1/T) int inf_g |F(t) - gD|^2 >= (1/2)(1/T) int |F - mean F|^2 on random
radial families (rotations trivial, translations by the claim).
NC: a SIGNED rho2 (positive shell, negative core) breaks the claim: the
minimum of the distance moves away from y=0.
"""
import numpy as np
from scipy.integrate import quad
from le import Star


def shell_avg(g, r, y):
    """average of radial g over the sphere of radius r centered at distance y."""
    if y < 1e-12:
        return g(r)
    lo, hi = abs(r - y), r + y
    return quad(lambda s: g(s) * s, lo, hi, limit=200)[0] / (2 * r * y)


def Phi(minusU1, rho2, y, Rmax):
    return 4 * np.pi * quad(lambda r: rho2(r) * r**2 * shell_avg(minusU1, r, y), 0, Rmax,
                            limit=200)[0]


ok = True
pairs = []
for (k1, s1), (k2, s2) in [((1.5, 1.0), (2.5, 0.7)), ((1.2, 1.3), (3.0, 1.0)), ((1.5, 1.0), (1.5, 2.0))]:
    A, B = Star(k1), Star(k2)
    mU1 = lambda r, A=A, s1=s1: -A.U(np.asarray(r) / s1) / s1     # scaled potential (mass ~ s1)
    rho2 = lambda r, B=B, s2=s2: B.rho4pi(r / s2) / (4 * np.pi) / s2**2
    Rm = B.R * s2
    ys = np.linspace(0, 1.5 * max(A.R * s1, Rm), 25)
    vals = np.array([Phi(mU1, rho2, y, Rm) for y in ys])
    inc = np.max(np.diff(vals))
    print(f"pair k=({k1},{k2}) scales ({s1},{s2}): Phi(0)={vals[0]:.5f}  max increase along |y| = {inc:.2e}")
    ok &= inc <= 1e-9 * abs(vals[0])

# NC: signed rho2
A = Star(1.5)
mU1 = lambda r: -A.U(np.asarray(r))
rho_nc = lambda r: 0.1 * np.exp(-((r - 2.0) / 0.3) ** 2) - 3.0 * np.exp(-(r / 0.5) ** 2)  # v1 shell dominated: MISDESIGNED_v1
ys = np.linspace(0, 4, 41)
vals = np.array([Phi(mU1, rho_nc, y, 6.0) for y in ys])
ymax = ys[np.argmax(vals)]
print(f"NC signed rho2: argmax Phi at |y| = {ymax:.2f} (expected > 0)")
nc_fail = ymax > 0.2

# template inequality on a random radial family (rotations trivial; translations
# never help by the claim, so inf_g |F - gD| >= |F - D_rad| for the radial part)
rng = np.random.default_rng(5)
r = np.linspace(1e-3, 6, 3000)
dr = r[1] - r[0]
fam = []
for _ in range(60):
    w = 1 + 0.1 * rng.normal()
    rho = np.exp(-(r / w) ** 2) * (1 + 0.05 * rng.normal())
    m = np.cumsum(rho * r**2) * dr
    fam.append(m / r**2)                     # radial force magnitude, X-norm weight r^2
fam = np.array(fam)
X = lambda u: np.sum(u**2 * r**2, axis=-1) * dr
var = np.mean(X(fam - fam.mean(axis=0)))
worst = np.inf
for _ in range(200):
    D = fam[rng.integers(len(fam))] * (1 + 0.1 * rng.normal()) + 0.01 * rng.normal(size=r.size)
    worst = min(worst, np.mean(X(fam - D)) / var)
print(f"template inequality: min over templates of mean fit error / variance = {worst:.3f} (>= 1/2 required; >=1 for radial templates)")
ok &= worst >= 0.5
print("PASS T07 centered alignment optimal for nonnegative densities; signed control fails as expected"
      if ok and nc_fail else "FAIL T07")
