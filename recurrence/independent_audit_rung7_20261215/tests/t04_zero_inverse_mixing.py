"""T04  virial Thm 15, 'compactness with just the zero inverse'.

The step: a limit y(t) = p_B + S(t)(y0 - p_B) with constant field B and
zero-mean y0 - p_B forces L|(1-M(0))B|^2 = int_0^L |C S(t)(y0-p_B)|^2 <= C,
hence |B| <= C/sqrt(L), using only the free estimate for zero-mean data
(phase mixing with nondegenerate twist) and the inverse at zero.

Toy model: angle theta, action J in [0,1], Omega(J) = 1 + J.
Observation  C u = int int u(theta,J) phi(theta,J) dtheta dJ.
Checks:
 (a) int_0^L |C S(t) z|^2 dt stays bounded as L grows (zero-mean z, twist);
 (b) a constant observation kappa on [0,L] obeys kappa^2 L <= that bound.
Negative controls (the step must fail when a hypothesis is removed):
 NC1 nonzero orbital mean in z (and phi with an m=0 part): integral grows ~ L;
 NC2 no twist (Omega = 1): integral grows ~ L even for zero-mean z.
"""
import numpy as np

NJ = 2000
J = (np.arange(NJ) + 0.5) / NJ
dJ = 1.0 / NJ
w = np.sin(np.pi * J) ** 2
rng = np.random.default_rng(3)


def obs_series(z1, z0, Om, tgrid):
    # C S(t) z with z = z0(J) + 2 Re(z1(J) e^{i theta}), phi = cos(theta) w + w (m=0 part)
    # m=+-1 part: 2*pi * Re( int z1 w e^{-i Om t} dJ ) ; m=0 part: 2*pi int z0 w dJ
    ph = np.exp(-1j * np.outer(tgrid, Om))
    return 2 * np.pi * (np.real(ph @ (z1 * w)) * dJ + np.sum(z0 * w) * dJ)


tg = np.arange(0, 400, 0.05)
dt = 0.05
# smooth zero-mean datum (v1 used a 25-point-smoothed noise whose mixing time
# exceeded the window: logged as MISDESIGNED_v1)
z1 = np.exp(-((J - .5) / .2) ** 2) * (1 + 0.5j * np.cos(3 * np.pi * J))
norm2 = 2 * np.pi * 2 * np.sum(np.abs(z1) ** 2) * dJ

res = {}
for name, z0, Om in [("twist, zero mean", 0 * J, 1 + J),
                     ("NC1 nonzero mean", 0.5 * np.ones(NJ), 1 + J),
                     ("NC2 no twist", 0 * J, np.ones(NJ))]:
    o = obs_series(z1, z0, Om, tg)
    cum = np.cumsum(o**2) * dt
    vals = [cum[int(L / dt) - 1] / norm2 for L in (25, 50, 100, 200, 400)]
    res[name] = vals
    print(f"{name:18s}: int_0^L |CS z|^2 / ||z||^2 at L=25..400: " + " ".join(f"{v:.4f}" for v in vals))

good = res["twist, zero mean"]
bounded = max(good) < 1.5 * good[0] + 1e-9 and good[-1] - good[-2] < 0.01 * good[-1]
nc1 = res["NC1 nonzero mean"][-1] > 8 * res["NC1 nonzero mean"][0] * 0.9
nc2 = res["NC2 no twist"][-1] > 8 * res["NC2 no twist"][0] * 0.9
# (b): a constant kappa compatible with the free observation on [0,L]
Cfree = good[-1]
for L in (25, 100, 400):
    kappa_max = np.sqrt(Cfree / L)
    print(f"L={L}: forced |kappa| <= sqrt(C/L) = {kappa_max:.4f}")
print("PASS T04 free zero-mean observation is square integrable; both controls grow linearly"
      if bounded and nc1 and nc2 else "FAIL T04")
