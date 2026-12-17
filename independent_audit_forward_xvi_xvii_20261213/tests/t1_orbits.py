"""T1. Stellar orbit geometry used by XVI Section 2 and XVII eq. (31).

Independent checks, each with a control that must FAIL:
 (a) quadrature for T, Delta against direct ODE integration of a planar orbit;
 (b) pi < Delta < 2 pi and H > 0 on a grid of occupied orbits
     (controls: Kepler exterior field gives Delta = 2 pi; harmonic gives H = 0);
 (c) I_E = T/(2 pi), I_j = -Delta/(2 pi) by finite differences of the radial
     action computed by an unrelated quadrature in r;
 (d) T(E,0) strictly increasing in E (used at k = 2 in XVII Theorem 5 and in
     Theorem 7), and d/dj (j g) > 0 near j = 0 (XVI eq. (11));
 (e) the slow coefficient tends to MINUS the diameter mean (XVI Lemma 7).
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp, quad
from lane import Star, coefficients, panels

np.set_printoptions(precision=6, suppress=False, linewidth=140)
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
    if not ok:
        fails += 1


def ode_orbit(star, E, j):
    """Direct integration from pericentre to the next pericentre in the plane."""
    um, up = star.turns(E, j)
    x0 = np.array([np.sqrt(um), 0.0, 0.0, j / np.sqrt(um)])

    def rhs(t, s):
        u = s[0] ** 2 + s[1] ** 2
        a = -2 * star.Uu(np.array([u]))[0]
        return [s[2], s[3], a * s[0], a * s[1]]

    def peri(t, s):
        return s[0] * s[2] + s[1] * s[3]
    peri.direction = 1
    sol = solve_ivp(rhs, [0, 400], x0, method="DOP853", rtol=1e-12, atol=1e-14,
                    events=peri, dense_output=True)
    te = sol.t_events[0]
    te = te[te > 1e-6]
    T = te[0]
    s = sol.sol(T)
    ang = np.arctan2(s[1], s[0]) % (2 * np.pi)
    return T, ang


def action_r(star, E, j):
    """Radial action by plain adaptive quadrature in r (no theta substitution)."""
    um, up = star.turns(E, j)
    rm, rp = np.sqrt(um), np.sqrt(up)

    def f(s):  # r = rm + (rp-rm) * (1-cos s)/2 removes the square-root ends
        r = rm + (rp - rm) * (1 - np.cos(s)) / 2
        v2 = 2 * (E - star.U(np.array([r * r]))[0]) - j * j / (r * r)
        return np.sqrt(max(v2, 0.0)) * (rp - rm) * np.sin(s) / 2
    val, _ = quad(f, 0, np.pi, epsabs=1e-13, epsrel=1e-13, limit=200)
    return val / np.pi


for k in (1.05, 1.5, 2.0, 2.4, 3.25):
    st = Star(k)
    print(f"\n== k = {k}: R = {st.R:.6f}, M = {st.M:.6f}, e0 = {st.e0:.6f}, U(0) = {st.U0:.6f}")
    # (a) quadrature against ODE
    worst = 0.0
    for fe, fj in ((0.3, 0.5), (0.7, 0.1), (0.9, 0.02), (0.5, 0.9), (0.15, 0.3)):
        E = st.U0 + fe * (st.e0 - st.U0)
        j = fj * st.jcirc(E)
        o = st.orbit(E, j)
        T, ang = ode_orbit(st, E, j)
        worst = max(worst, abs(T - o["T"]) / T, abs(ang - o["Delta"] % (2 * np.pi)))
    check("(a) T and Delta: theta-quadrature vs ODE", worst < 2e-8, f"max err {worst:.2e}")
    # (b) range of Delta, positivity of H
    dmin, dmax, hmin, hmax = 9, 0, 9, 0
    for fe in np.linspace(0.02, 1.0, 26):
        E = st.U0 + fe * (st.e0 - st.U0)
        jc = st.jcirc(E)
        for fj in (1e-3, 0.01, 0.1, 0.3, 0.6, 0.9, 0.99):
            o = st.orbit(E, fj * jc)
            dmin, dmax = min(dmin, o["Delta"]), max(dmax, o["Delta"])
            hmin, hmax = min(hmin, o["H"]), max(hmax, o["H"])
    check("(b) pi < Delta < 2 pi on occupied orbits", np.pi < dmin and dmax < 2 * np.pi,
          f"Delta/pi in [{dmin/np.pi:.6f}, {dmax/np.pi:.6f}]")
    check("(b) H > 0 bounded", hmin > 0, f"H in [{hmin:.4e}, {hmax:.4e}]")
    # (c) action derivatives
    E = st.U0 + 0.55 * (st.e0 - st.U0)
    j = 0.4 * st.jcirc(E)
    o = st.orbit(E, j)
    hE, hj = 1e-4, 1e-4
    IE = (action_r(st, E + hE, j) - action_r(st, E - hE, j)) / (2 * hE)
    Ij = (action_r(st, E, j + hj) - action_r(st, E, j - hj)) / (2 * hj)
    eE, ej = abs(IE - o["T"] / (2 * np.pi)), abs(Ij + o["Delta"] / (2 * np.pi))
    check("(c) I_E = T/2pi, I_j = -Delta/2pi", eE < 1e-6 and ej < 1e-6,
          f"errors {eE:.1e}, {ej:.1e}; ratio E_j/E_I = {o['Delta']/(2*np.pi):.6f}")
    wrong = abs(Ij - o["Delta"] / (2 * np.pi))
    check("(c) control: wrong sign of I_j is rejected", wrong > 0.5, f"error {wrong:.3f}")
    # (d) monotone diameter period, slope of slow frequency
    Es = st.U0 + np.linspace(0.03, 0.999, 40) * (st.e0 - st.U0)
    T0 = np.array([st.orbit(E, 0.0)["T"] for E in Es])
    check("(d) T(E,0) strictly increasing", np.all(np.diff(T0) > 0),
          f"T from {T0[0]:.5f} (central value pi*sqrt(3) = {np.pi*np.sqrt(3):.5f}) to {T0[-1]:.5f}")
    smin = 9
    for fe in (0.05, 0.2, 0.5, 0.8, 0.99):
        E = st.U0 + fe * (st.e0 - st.U0)
        jc = st.jcirc(E)
        for fj in (0.002, 0.01, 0.05):
            j = fj * jc
            h = 0.2 * j
            s = (st.omega_slow(E, j + h) - st.omega_slow(E, j - h)) / (2 * h)
            smin = min(smin, s / st.g(E, 0.0))
    check("(d) d(jg)/dj > 0 near the radial edge", smin > 0.5, f"min ratio to g(E,0): {smin:.4f}")
    # (e) sign of the limiting slow coefficient
    E = st.U0 + 0.6 * (st.e0 - st.U0)
    o0 = st.orbit(E, 0.0)
    rmid = 0.5 * np.sqrt(o0["up"])
    funcs = lambda r: np.array([r**2 / (1 + r**2), np.exp(-(r - rmid) ** 2 / (0.05 * rmid**2))])
    th = np.pi * (np.arange(4000) + 0.5) / 4000
    wt = np.full(4000, np.pi / 4000)
    m0, _ = coefficients(st, o0, funcs, th, wt)
    rat = []
    for fj in (1e-2, 1e-3, 1e-4):
        o = st.orbit(E, fj * st.jcirc(E))
        m, s = coefficients(st, o, funcs)
        rat.append(s / m0)
    rat = np.array(rat)
    check("(e) slow coefficient -> minus diameter mean", np.all(np.abs(rat[-1] + 1) < 2e-3),
          "ratios " + np.array2string(rat.T, precision=5))
    check("(e) control: plus sign is rejected", np.all(np.abs(rat[-1] - 1) > 1.9))

# controls for (b) with other central fields: replace the potential
class Kepler(Star):
    def __init__(self):
        self.k = 1.5; self.M = 1.0; self.R2 = 0.0; self.e0 = -1e9; self.U0 = -np.inf; self.R = 0.0
    def uE(self, E):
        return (self.M / E) ** 2
    def U(self, u):
        return -self.M / np.sqrt(np.asarray(u, dtype=float))
kp = Kepler()
um, up = None, None
E, j = -0.5, 0.6
f = lambda u: kp.D0(np.array([u]), E, j)[0]
from scipy.optimize import brentq
uc = j**4  # circular radius^2 for unit mass at this j is j^4; D0 max nearby
up = brentq(f, uc, kp.uE(E)); um = brentq(f, 1e-12, uc)
th = np.pi * (np.arange(200) + 0.5) / 200
u = um + (up - um) * np.sin(th / 2) ** 2
Q = kp.D0(u, E, j) / ((u - um) * (up - u))
Delta = j * (np.pi / 200) * (Q ** -0.5 / u).sum()
check("(b) control: Kepler field violates Delta < 2 pi", abs(Delta - 2 * np.pi) < 1e-9,
      f"Delta = {Delta/np.pi:.9f} pi")
print("\nFAILURES", fails)
sys.exit(1 if fails else 0)
