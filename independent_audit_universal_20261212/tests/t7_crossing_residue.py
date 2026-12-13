"""T7: opposite-longitude crossing at a radial level (VI Lemma 6 with h = 2, used in VIII S7).

Independent method: REAL-time physical orbit integrals on both signed branches (no complex
time contour, which is the author's method).  Along sigma T = 2 pi p + 4 J H_1 (signed J):
  J > 0 label (p-2, 4):  I_+(J) = int_0^pi v cos(4 chi - sigma tau) dphi / sqrt Q
  J < 0 label (p+2,-4):  I_-(J) = int_0^pi v cos(4 chi + sigma tau) dphi / sqrt Q
VI Lemma 6 says: I_+ is the restriction of an analytic germ U, I_- of an analytic germ Lo, and
U - Lo = 2 pi i Res, with Res = O(J^{2d+1}) for v = s^d (d < h) and Res = 0 for d >= h.
Predictions (magnitudes): v = 1 -> linear coefficient 8 pi / u^2; v = s -> no linear term,
cubic 16 pi / u^4; v = s^2 -> U = Lo identically (negative control).
u^2 = 2(1 - y(b0)) is the squared radial speed at the centre on the radial orbit.
If U - Lo had a nonzero constant term, or v = 1 gave no jump, the crossing step would fail.
"""
import numpy as np
from scipy.optimize import brentq
import lestar

N = 3.3
cs = lestar.CentralStar(N, 90)
xg, wg = np.polynomial.legendre.leggauss(96)

def quad(f, lo, hi, x=xg, w=wg):
    t = (hi - lo) / 2 * x + (hi + lo) / 2
    return (hi - lo) / 2 * np.dot(w, f(t))

def s_of(a, b, phi): return a + (b - a) * np.sin(phi / 2) ** 2
def T(a, b): return quad(lambda ph: cs.Q(a, b, s_of(a, b, ph)) ** -0.5, 0, np.pi)
def H1(a, b):
    Q0 = cs.Q(a, b, 0.0)
    def g(ph):
        s = s_of(a, b, ph); Qs = cs.Q(a, b, s); dq = cs.dQ_over_s(a, b, s)
        return -dq / (np.sqrt(Qs * Q0) * (np.sqrt(Qs) + np.sqrt(Q0)))
    return quad(g, 0, np.pi)

def a_of(b, J2):
    a = J2 / (b * cs.Q(0.0, b, 0.0))
    for _ in range(50):
        f = a * b * cs.Q(a, b, 0.0) - J2
        da = 1e-7 * max(a, 1e-12)
        fp = ((a + da) * b * cs.Q(a + da, b, 0.0) - J2 - f) / da
        a_new = a - f / fp
        if abs(a_new - a) < 1e-16 * max(a, 1e-300): a = a_new; break
        a = a_new
    return a

# radial level
b0_target = 0.30
p = 6
sigma = 2 * np.pi * p / T(0.0, b0_target)
y0 = np.polynomial.polynomial.polyval(b0_target, cs.y)
u2 = 2 * (1 - y0)
print(f"N={N} p={p} sigma={sigma:.12f} b0={b0_target} u^2={u2:.12f}")

def curve_b(J):
    J2 = J * J
    F = lambda b: sigma * T(a_of(b, J2), b) - 2 * np.pi * p - 4 * J * H1(a_of(b, J2), b)
    return brentq(F, b0_target - 0.1, b0_target + 0.1, xtol=1e-15, rtol=1e-15)

# Chebyshev machinery for cumulative integrals in phi
NC = 72
def cheb_cum(g, phis_eval):
    k = np.arange(NC); x = np.cos(np.pi * (k + 0.5) / NC)
    ph = (x + 1) * np.pi / 2
    c = np.polynomial.chebyshev.chebinterpolate(lambda xx: g((xx + 1) * np.pi / 2), NC - 1)
    ci = np.polynomial.chebyshev.chebint(c, lbnd=-1) * (np.pi / 2)
    return np.polynomial.chebyshev.chebval(2 * phis_eval / np.pi - 1, ci)

def test_integral(J, v):
    sgn = 1 if J > 0 else -1
    b = curve_b(J); a = a_of(b, J * J)
    j = abs(J); Q0 = cs.Q(a, b, 0.0)
    g_tau = lambda ph: 0.5 * cs.Q(a, b, s_of(a, b, ph)) ** -0.5
    def g_chi(ph):
        s = s_of(a, b, ph); Qs = cs.Q(a, b, s); dq = cs.dQ_over_s(a, b, s)
        return -dq / (np.sqrt(Qs * Q0) * (np.sqrt(Qs) + np.sqrt(Q0)))
    def integrand_phi(ph):
        s = s_of(a, b, ph); Qs = cs.Q(a, b, s)
        theta = np.arctan(np.sqrt(b / a) * np.tan(ph / 2))
        chi = theta + 0.5 * j * cheb_cum(g_chi, ph)
        tau = cheb_cum(g_tau, ph)
        return v(s) * np.cos(4 * chi - sgn * sigma * tau) / np.sqrt(Qs)
    # split: small phi in theta variable, rest in phi
    phic = min(np.pi / 2, 30 * np.sqrt(a / b))
    thc = np.arctan(np.sqrt(b / a) * np.tan(phic / 2))
    def integrand_theta(th):
        ph = 2 * np.arctan(np.sqrt(a / b) * np.tan(th))
        dphi = 2 * np.sqrt(a * b) / (b * np.cos(th) ** 2 + a * np.sin(th) ** 2)
        return integrand_phi(ph) * dphi
    xg2, wg2 = np.polynomial.legendre.leggauss(160)
    val = quad(integrand_theta, 0, thc, xg2, wg2) + quad(integrand_phi, phic, np.pi, xg2, wg2)
    return val, a, b

Jmax = 0.04; K = 22
kk = np.arange(K); nodes01 = (1 + np.cos(np.pi * (kk + 0.5) / K)) / 2
Jpos = Jmax * nodes01
lines = [f"N={N} p={p} sigma={sigma:.12f} b0={b0_target} u^2={u2:.12f}"]
tests = {'1': lambda s: np.ones_like(s), 's': lambda s: s, 's^2': lambda s: s ** 2}
for name, v in tests.items():
    Ip = np.array([test_integral(J, v)[0] for J in Jpos])
    Im = np.array([test_integral(-J, v)[0] for J in Jpos])
    # interpolating polynomials in J on [0,Jmax] and [-Jmax,0]; Taylor coefficients at 0
    deg = K - 1
    cp = np.polynomial.polynomial.polyfit(Jpos / Jmax, Ip, deg)
    cm = np.polynomial.polynomial.polyfit(-Jpos / Jmax, Im, deg)
    diff = (cp - cm) / Jmax ** np.arange(deg + 1)
    s = (f"v={name}: U-Lo Taylor coeffs c0..c4 = " + ", ".join(f"{d:+.6e}" for d in diff[:5]) +
         f" | predicted |c1| (v=1) = {8*np.pi/u2:.6e}, |c3| (v=s) = {16*np.pi/u2**2:.6e}" +
         f" | max|I| = {max(abs(Ip).max(), abs(Im).max()):.3e}")
    print(s); lines.append(s)
    # stability: refit with degree K-5
    cp2 = np.polynomial.polynomial.polyfit(Jpos / Jmax, Ip, deg - 4)
    cm2 = np.polynomial.polynomial.polyfit(-Jpos / Jmax, Im, deg - 4)
    d2 = (cp2 - cm2) / Jmax ** np.arange(deg - 3)
    s = "      refit deg-4: " + ", ".join(f"{d:+.6e}" for d in d2[:5])
    print(s); lines.append(s)
open(__file__.replace('.py', '.log'), 'w').write("\n".join(lines) + "\n")
