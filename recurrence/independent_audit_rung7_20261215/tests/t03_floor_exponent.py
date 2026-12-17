"""T03  virial (C1floor): eps^2 <= int d_f <= C d^{1/gamma}, d = ||f - f*||_2,
gamma = (2k+1)/(2(k+1)), for laws with the stellar histogram.

Depth model near the stellar boundary: coordinate u (u>0 inside, depth = u,
E* - e0 = -u), measure du (velocity volume of depth < a is O(a), as in the
paper's 'integration in kinetic energy'). f* = u_+^k (a*=1).
d_f = int_{f*}^{f} (-u + s^{1/k}) ds.
Family A (extremal): move the boundary layer u in (0,a) rigidly to the
exterior strip (-L-a,-L), preserving the histogram exactly.
Family B: same, plus an interior histogram-preserving reflection of a
deeper layer (adds O(d^2) cost).
Checks: ratio int d_f / d^{1/gamma} bounded as a -> 0; fitted exponent -> 1/gamma.
NC: the stronger bound int d_f <= C d^2 fails (ratio diverges).
"""
import numpy as np
from scipy.integrate import quad


def df_point(u, f, fs, k):
    # oriented integral of (-u + s^{1/k}) from fs to f (nonnegative)
    val = quad(lambda s: -u + s ** (1 / k), fs, f, limit=200)[0]
    return val


def family(k, a, L, extra=0.0):
    fs = lambda u: max(u, 0.0) ** k
    # hole: u in (0,a) has f=0; exterior strip u in (-L-a,-L) has f = (u+L+a)^k
    d2 = 2 * quad(lambda u: u ** (2 * k), 0, a)[0]
    Dint = quad(lambda u: df_point(u, 0.0, fs(u), k), 0, a, limit=200)[0]
    Dext = quad(lambda u: df_point(u, (u + L + a) ** k, 0.0, k), -L - a, -L, limit=200)[0]
    if extra:
        # reflect values on (b, b+extra) inside: u -> 2b+extra-u (measure preserving)
        b = 0.4
        d2 += quad(lambda u: (fs(2 * b + extra - u) - fs(u)) ** 2, b, b + extra)[0]
        Dint += quad(lambda u: df_point(u, fs(2 * b + extra - u), fs(u), k), b, b + extra)[0]
    return np.sqrt(d2), Dint + Dext


ok = True
for k in (1.2, 1.5, 2.5, 3.4):
    gam = (2 * k + 1) / (2 * (k + 1))
    rows = []
    for a in np.geomspace(1e-2, 1e-5, 7):
        d, D = family(k, a, 0.5)
        dB, DB = family(k, a, 0.5, extra=a ** ((2 * k + 1) / 2))
        rows.append((a, d, D, D / d ** (1 / gam), DB / dB ** (1 / gam), D / d**2))
    rows = np.array(rows)
    slope = np.polyfit(np.log(rows[:, 1]), np.log(rows[:, 2]), 1)[0]
    print(f"k={k}: 1/gamma={1/gam:.4f} fitted slope={slope:.4f}  "
          f"ratio A range=[{rows[:,3].min():.3f},{rows[:,3].max():.3f}]  "
          f"ratio B max={rows[:,4].max():.3f}  NC ratio D/d^2: {rows[0,5]:.2e} -> {rows[-1,5]:.2e}")
    ok &= abs(slope - 1 / gam) < 0.02 and rows[:, 3].max() < 10 * rows[:, 3].min() and rows[:, 4].max() < 50
    ok &= rows[-1, 5] > 10 * rows[0, 5]     # NC must diverge
print("PASS T03 floor exponent 1/gamma attained and not exceeded; d^2 control diverges as expected"
      if ok else "FAIL T03")
