#!/usr/bin/env python3
"""Independent checks of the exponent bookkeeping in physical_echo Appendix B
(= columns Appendix B): size bound of v_m, the moving-outer-turn estimate (turnH),
the vacuum power (x-x_b)_+^{k-1} in H^s iff s<k-1/2, the interpolation exponent,
and the summations giving K_+ in L^1.  Each check has a failing control.

Model for the angle on the outward leg: theta = Theta(phi), phi = 2 arcsin sqrt(y/d),
y = r^2 - a, d = c - a, Theta(phi) = phi + kappa(c) sin(phi), kappa smooth in c
(the manuscript: "a smooth change from phi with bounded first derivatives").
"""
import math
import sys

import warnings

import numpy as np
import sympy as sp
from scipy.integrate import IntegrationWarning, quad

warnings.filterwarnings("ignore", category=IntegrationWarning)   # accuracy is judged by the convergence checks below

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def slope(xs, ys):
    return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])


def theta(y, a, c):
    d = c - a
    yy = np.clip(y / d, 0.0, 1.0)
    phi = 2.0 * np.arcsin(np.sqrt(yy))
    return phi + 0.2 * c * np.sin(phi)


def dv(y, a, c, m, trig):
    """d * v_m * (pi m r^2) / (-1) evaluated at r^2 = a + y, zero outside (0, d)."""
    d = c - a
    inside = (y > 0) & (y < d)
    return np.where(inside, d * trig(m * theta(y, a, c)), 0.0)


def norm_X_sq(F, a, ymax, pts):
    """int |F(y)|^2/(pi^2 m^2) * dy/(2 (a+y)^{3/2}) without the 1/(pi m)^2 (applied by caller)."""
    g = lambda y: F(y) ** 2 / (2.0 * (a + y) ** 1.5)
    edges = sorted(set([0.0] + [p for p in pts if 0 < p < ymax] + [ymax]))
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        tot += quad(g, lo, hi, limit=400, epsabs=1e-30, epsrel=1e-12)[0]
    return tot


def turnH(a, c, h, m, trig=np.sin):
    d = c - a
    F = lambda y: float(dv(np.array([y]), a, c + h, m, trig)[0] - dv(np.array([y]), a, c, m, trig)[0])
    pts = [d - h, d, d + h, d - 10 * h, 10 * h, h]
    return math.sqrt(norm_X_sq(F, a, d + h, pts)) / (math.pi * m)


def size(a, c, m):
    d = c - a
    F = lambda y: float(np.sin(m * theta(np.array([y]), a, c))[0])     # v_m without the factor d
    return math.sqrt(norm_X_sq(F, a, d, [d / 2])) / (math.pi * m)


def main():
    print("physical_echo App. B exponent checks; numpy", np.__version__)
    # ------------------------------------------------------------ size bound
    print("\n== size bound ||v_m||_X <= C a^{-1/4}/|m|")
    rows = []
    for a in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
        vals = [size(a, a + 1.0, m) * m * a ** 0.25 for m in (1, 3, 10)]
        rows.append(max(vals))
    print("   max_m |m| a^{1/4} ||v_m||:", np.round(rows, 4))
    check("size bound uniform as a -> 0", max(rows) < 2 * rows[0] + 0.5)

    # ------------------------------------------------------------ turnH
    print("\n== (turnH): ||Delta_h(d v_m)||_X <= C_tau a^{-3/4} h^tau for every tau<1")
    hs = np.geomspace(1e-6, 1e-2, 9)
    for m in (1, 4):
        N = [turnH(1e-2, 1.0, h, m) for h in hs]
        e = slope(hs, N)
        Ncos = [turnH(1e-2, 1.0, h, m, np.cos) for h in hs]
        ec = slope(hs, Ncos)
        print(f"   m={m}: fitted h-exponent {e:.3f} (sin);  control cos: {ec:.3f}")
        check(f"turnH m={m}: exponent >= 0.9 (h|log h|^{{1/2}} behaviour)", e > 0.9, f"{e:.3f}")
        check(f"turnH control m={m}: cos (no zero at the turn) gives only h^(1/2)", abs(ec - 0.5) < 0.06, f"{ec:.3f}")
    # a-dependence at fixed h
    As = np.geomspace(1e-5, 1e-1, 5)
    Na = [turnH(a, a + 1.0, 1e-4, 2) for a in As]
    ea = slope(As, Na)
    check("turnH a-scaling no worse than a^{-3/4}", ea > -0.75, f"fitted a-exponent {ea:.3f} (bound -0.75)")

    # ------------------------------------------------------------ interpolation exponents (exact)
    print("\n== interpolation and product exponents (sympy)")
    u1, s1, A = sp.symbols("u1 s1 a", positive=True)
    tau = s1 / u1
    lam = s1 / tau                      # weight on the turnH factor
    expo_a = sp.simplify((1 - lam) * sp.Rational(-1, 4) + lam * sp.Rational(-3, 4))
    check("interpolation: a-exponent = -1/4 - u1/2", sp.simplify(expo_a - (-sp.Rational(1, 4) - u1 / 2)) == 0, str(expo_a))
    check("interpolation: h-exponent = s1", sp.simplify(lam * tau - s1) == 0)
    prod = sp.simplify(expo_a + sp.Rational(-1, 4))
    check("product rule: Hoelder constant a^{-(1+u1)/2}", sp.simplify(prod + (1 + u1) / 2) == 0, str(prod))

    # ------------------------------------------------------------ vacuum power in H^s
    print("\n== vacuum power (x)_+^{k-1} chi(x): ||Delta_h f||_2^2 ~ h^{min(2k-1,2)}; H^s iff s<k-1/2")
    def Dh(k, h):
        f = lambda x: (x ** (k - 1) * (1 - x) ** 3) if 0.0 < x < 1.0 else 0.0     # (x)_+^{k-1}, jump if k=1
        g = lambda x: (f(x + h) - f(x)) ** 2
        pts = [-h, 0.0, h, 2 * h, 10 * h, 1 - h, 1.0]
        edges = sorted(set([-h - 1e-300] + [p for p in pts if -h <= p <= 1.0] + [1.0]))
        return sum(quad(g, lo, hi, limit=400, epsabs=1e-30, epsrel=1e-11)[0] for lo, hi in zip(edges[:-1], edges[1:]))
    hh = np.geomspace(1e-6, 1e-3, 7)
    for k in (1.0, 1.1, 1.5, 2.5, 3.4):
        D = [Dh(k, h) for h in hh]
        e = slope(hh, D)
        expect = min(2 * k - 1, 2.0)
        print(f"   k={k}: fitted exponent {e:.3f}, expected {expect:.3f}{' (log at k=3/2)' if k == 1.5 else ''}")
        tol = 0.15 if k == 1.5 else 0.05
        check(f"vacuum power k={k}: ||Delta_h f||^2 exponent", abs(e - expect) < tol)
    # Hs seminorm by the difference integral, truncated at h_min
    def seminorm(k, s, hmin):
        hs_ = np.geomspace(hmin, 1.0, 60)
        D = np.array([Dh(k, h) for h in hs_])
        y = D * hs_ ** (-1 - 2 * s)
        return float(np.trapezoid(y * hs_, np.log(hs_)))
    for k, s_ok, s_bad in ((1.1, 0.55, 0.65), (1.5, 0.9, 1.05)):
        ok = [seminorm(k, s_ok, hm) for hm in (1e-4, 1e-6, 1e-8)]
        bad = [seminorm(k, s_bad, hm) for hm in (1e-4, 1e-6, 1e-8)]
        print(f"   k={k}: s={s_ok}: {np.round(ok, 4)};  s={s_bad}: {np.round(bad, 4)}")
        r_ok = (ok[2] - ok[1]) / (ok[1] - ok[0]); r_bad = (bad[2] - bad[1]) / (bad[1] - bad[0])
        check(f"k={k}: H^s finite for s={s_ok} < min(k-1/2,1) (increments shrink geometrically)", r_ok < 0.85,
              f"increment ratio {r_ok:.3f}")
        check(f"k={k}: control s={s_bad} > threshold diverges (increments grow)", r_bad > 1.2, f"increment ratio {r_bad:.3f}")
    # k = 1 (jump at the vacuum): no admissible s > 1/2
    j = [seminorm(1.0, 0.55, hm) for hm in (1e-4, 1e-6, 1e-8)]
    rj = (j[2] - j[1]) / (j[1] - j[0])
    check("control k=1 (jump): H^s diverges for s=0.55>1/2 (so k>1 is needed)", rj > 1.2,
          f"{np.round(j, 3)}, increment ratio {rj:.3f}")

    # ------------------------------------------------------------ summations
    print("\n== summations for K_+ in L^1")
    def partial(s, M):
        m = np.arange(1, M + 1, dtype=float)
        return float(np.sum(m ** -2 + m ** (-2 * s)))
    for s in (0.55, 0.75):
        p1, p2 = partial(s, 10 ** 5), partial(s, 10 ** 7)
        check(f"sum_m (m^-2 + m^-2s) converges for s={s}>1/2", (p2 - p1) < 0.05 * p2 + (10 ** 5) ** (1 - 2 * s) * 2 / (2 * s - 1))
    p1, p2 = partial(0.5, 10 ** 5), partial(0.5, 10 ** 7)
    check("control s=1/2: harmonic-type divergence", (p2 - p1) > 4.0, f"increment {p2 - p1:.2f}")
    for u in (0.8, 0.95):
        I = quad(lambda a: a ** (-(1 + u) / 2), 0, 1)[0]
        check(f"int_0^1 a^{{-(1+u1)/2}} da finite for u1={u}", abs(I - 2 / (1 - u)) < 1e-6 * I, f"{I:.4f}")
    inc = [quad(lambda a: a ** -1.0, eps, 1)[0] for eps in (1e-4, 1e-8)]
    check("control u1=1: logarithmic divergence", inc[1] - inc[0] > 9.0)
    for s in (0.55, 0.8):
        I = 2 * quad(lambda t: (1 + t) ** (-2 * s), 0, np.inf)[0]
        check(f"Cauchy-Schwarz time weight: int (1+|t|)^-2s < inf for s={s}", abs(I - 2 / (2 * s - 1)) < 1e-6 * I)

    print()
    if FAIL:
        print(f"SUMMARY: {len(FAIL)} FAILED: " + "; ".join(FAIL))
        return 1
    print("SUMMARY: all checks passed (controls behave as predicted)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
