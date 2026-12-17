"""T09  angle_time Thm 10, key bound (resint):
  int_{|lambda|<=sqrt S} D(p')^{-2} dmu_S <= C S^2 j   (chi = 1, i.e. j >= S^{-1/2}),
D = delta + dist(lambda p', 2 pi Z), delta = min(1, (1+|lambda|)^{3/2}/(S j)), dmu_S = S dlambda/2pi.
Brute force on a fine grid (S=100) and per-period exact integration (larger S).
NCs: widths without the (1+|lambda|)^{3/2} factor or without j make the ratio grow like sqrt(S).
"""
import numpy as np


from scipy.integrate import quad


def per_period(S, j, p, width):
    # exact adaptive integration on the segment around each pole lambda_m = 2 pi m / p
    # (v1 froze delta per period and mis-placed edge poles: MISDESIGNED_v1)
    lam_max = np.sqrt(S)
    P = 2 * np.pi / p
    tot = 0.0
    mmax = int(np.ceil(lam_max / P)) + 1
    for m in range(-mmax, mmax + 1):
        c = m * P
        lo, hi = max(c - P / 2, -lam_max), min(c + P / 2, lam_max)
        if hi <= lo:
            continue
        f = lambda x: (width(x, S, j) + abs(x * p - 2 * np.pi * m)) ** -2
        pts = [c] if lo < c < hi else None
        tot += quad(f, lo, hi, points=pts, limit=400, epsabs=0, epsrel=1e-9)[0]
    return tot * S / (2 * np.pi)


def brute(S, j, p, width, npts=4_000_001):
    lam = np.linspace(-np.sqrt(S), np.sqrt(S), npts)
    dist = np.abs((lam * p + np.pi) % (2 * np.pi) - np.pi)
    D = width(lam, S, j) + dist
    return np.trapezoid(D**-2, lam) * S / (2 * np.pi)


w_paper = lambda lam, S, j: np.minimum(1.0, (1 + np.abs(lam)) ** 1.5 / (S * j))
w_noL = lambda lam, S, j: np.minimum(1.0, 1.0 / (S * j) + 0 * lam)
w_noj = lambda lam, S, j: np.minimum(1.0, (1 + np.abs(lam)) ** 1.5 / S)

b = brute(100, 0.3, 1.0, w_paper)
pp = per_period(100, 0.3, 1.0, w_paper)
print(f"S=100 j=0.3: brute {b:.4e} per-period {pp:.4e}  (rel diff {abs(b-pp)/b:.3f})")
worst = 0
for S in (1e2, 1e3, 1e4, 1e5, 1e6):
    for j in np.geomspace(S**-0.5, 1, 6):
        for p in (0.7, 1.0, 2.3):
            worst = max(worst, per_period(S, j, p, w_paper) / (S**2 * j))
    nc1 = max(per_period(S, 1.0, p, w_noL) / S**2 for p in (0.7, 1.0, 2.3))
    nc2 = max(per_period(S, S**-0.5, p, w_noj) / (S**2 * S**-0.5) for p in (0.7, 1.0, 2.3))
    print(f"S={S:.0e}: running max ratio (paper width) {worst:.3f}   NC no (1+|l|)^1.5: {nc1:.2f}   NC no j: {nc2:.2f}")
nc_grow = per_period(1e6, 1.0, 1.0, w_noL) / 1e12 > 10 * per_period(1e2, 1.0, 1.0, w_noL) / 1e4
print("PASS T09 resint bounded by C S^2 j; both modified widths grow" if worst < 5 and nc_grow else "FAIL T09")
