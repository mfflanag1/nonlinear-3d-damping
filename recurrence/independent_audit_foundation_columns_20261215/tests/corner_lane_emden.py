#!/usr/bin/env python3
"""Independent falsification test of columns Lemma 11 (radial edge sign).

Claim under test: for the Lane-Emden star f_* = a(e0-E)_+^k, 1<k<7/2,
d_ell p(E,0) < 0 for every U(0) < E <= e0 (vacuum corner included).

Units: G=1, Poisson lap U = theta^n with n = nu = k+3/2, x = U-U(0) = 1-theta,
b0 = 1, m = -xi^2 theta' (so x' = m/xi^2 and 4 pi rho = (1-x)^n).

Independent routes:
  (a) direct definitions of v, mu, z, D, G from an (x, m) integration,
      cross-checked against the manuscript's (v, mu, z) ODE system;
  (b) the curvature identity x^{3/2} q'' = -G/(r v^2) by finite differences;
  (c) A'(e) from the curvature integral (manuscript eq. curv);
  (d) d_ell p(E,0) from the PERIOD ITSELF, computed in s=r^2 with an
      endpoint-regularising substitution (no use of H, A or q), then compared
      with -A'(e).
Controls: harmonic and isochrone (p_ell = 0 exactly), an artificial convex-q
potential (p_ell = +0.3 pi/sqrt 2 exactly: the sign test can fail), n = 5
(D identically zero), n = 6 > 5 (barrier forcing has the wrong sign), and a
mutated D-identity coefficient (residual must be visible).
"""
import math
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_jacobi, roots_legendre

mp.mp.dps = 40
XI_S = 0.05            # series/ODE switch radius
KSER = 14              # series terms in t = xi^2

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- series
def ps_div(a, b, K):
    c = [mp.mpf(0)] * K
    for k in range(K):
        s = a[k] if k < len(a) else mp.mpf(0)
        for j in range(1, k + 1):
            if j < len(b):
                s -= b[j] * c[k - j]
        c[k] = s / b[0]
    return c


def le_series(n, K=KSER):
    """theta = sum a_k t^k (t = xi^2) and theta^n = sum g_k t^k (Miller recurrence)."""
    n = mp.mpf(n)
    a = [mp.mpf(1)] + [mp.mpf(0)] * K
    g = [mp.mpf(1)] + [mp.mpf(0)] * K
    for k in range(K):
        # g_k from a_0..a_k
        if k >= 1:
            s = mp.mpf(0)
            for j in range(1, k + 1):
                s += ((n + 1) * j - k) * a[j] * g[k - j]
            g[k] = s / (k * a[0])
        a[k + 1] = -g[k] / ((2 * k + 2) * (2 * k + 3))
    return a, g


class Star:
    def __init__(self, n, xi_max=None):
        self.n = float(n)
        a, g = le_series(n)
        self.a, self.g = a, g
        K = KSER
        # x = t X(t), m = xi^3 M(t), theta^n = Th(t)
        X = [-a[k + 1] for k in range(K)]
        M = [-2 * (k + 1) * a[k + 1] for k in range(K)]
        Th = [g[k] for k in range(K)]
        v = ps_div(M, X, K)
        mu = ps_div(Th, M, K)
        vv = [sum(v[j] * v[k - j] for j in range(k + 1)) for k in range(K)]
        G = [v[k] + vv[k] / 4 - mu[k] for k in range(K)]
        self.Gser = G
        B = [mp.mpf(1)] + [-X[k - 1] for k in range(1, K)]
        C = ps_div(M, B, K)
        Z = [mp.mpf(0)] + [mp.mpf(n) * C[k - 1] for k in range(1, K)]
        self.Dser = [mu[k] - (3 if k == 0 else 0) + mp.mpf(3) / 5 * Z[k] for k in range(K)]
        self.Xser, self.Mser, self.Thser, self.vser, self.museer = X, M, Th, v, mu
        # ODE region
        t0 = mp.mpf(XI_S) ** 2
        x0 = float(t0 * mp.polyval(X[::-1], t0))
        m0 = float(mp.mpf(XI_S) ** 3 * mp.polyval(M[::-1], t0))
        nn = self.n

        def rhs(xi, y):
            return [y[1] / xi ** 2, xi ** 2 * max(1.0 - y[0], 0.0) ** nn]

        ev = lambda xi, y: 1.0 - y[0]
        ev.terminal = True
        ev.direction = -1
        span = (XI_S, xi_max if xi_max else 1e3)
        sol = solve_ivp(rhs, span, [x0, m0], method="DOP853", rtol=1e-13,
                        atol=1e-24, dense_output=True, events=ev)
        self.sol = sol
        if sol.t_events[0].size:
            self.xi1 = float(sol.t_events[0][0])
            self.finite = True
        else:
            self.xi1 = float(sol.t[-1])
            self.finite = False
        self.x_s = x0

    # float evaluations, vectorised in xi
    def xm(self, xi):
        xi = np.atleast_1d(np.asarray(xi, float))
        x = np.empty_like(xi)
        m = np.empty_like(xi)
        lo = xi < XI_S
        if lo.any():
            t = xi[lo] ** 2
            Xc = np.array([float(c) for c in self.Xser])
            Mc = np.array([float(c) for c in self.Mser])
            x[lo] = t * np.polyval(Xc[::-1], t)
            m[lo] = xi[lo] ** 3 * np.polyval(Mc[::-1], t)
        hi = ~lo
        if hi.any():
            y = self.sol.sol(np.minimum(xi[hi], self.xi1))
            x[hi] = np.minimum(y[0], 1.0)
            m[hi] = y[1]
        return x, m

    def fields(self, xi):
        xi = np.atleast_1d(np.asarray(xi, float))
        x, m = self.xm(xi)
        rho = np.maximum(1.0 - x, 0.0) ** self.n
        v = m / (xi * x)
        mu = xi ** 3 * rho / m
        z = self.n * m / (xi * (1.0 - x))
        D = mu - 3.0 + 0.6 * z
        G = v + v * v / 4.0 - mu
        lo = xi < XI_S
        if lo.any():   # cancellation-free series for G near the centre
            Gs = [mp.polyval(self.Gser[::-1], mp.mpf(float(s)) ** 2) for s in xi[lo]]
            G[lo] = np.array([float(gg) for gg in Gs])
            Ds = [mp.polyval(self.Dser[::-1], mp.mpf(float(s)) ** 2) for s in xi[lo]]
            D[lo] = np.array([float(dd) for dd in Ds])
        return dict(x=x, m=m, rho=rho, v=v, mu=mu, z=z, D=D, G=G)

    def xi_of_x(self, xv):
        if xv <= self.x_s:
            Xc = np.array([float(c) for c in self.Xser])
            f = lambda s: s * np.polyval(Xc[::-1], s) - xv
            t = brentq(f, 0.0, XI_S ** 2 * 1.0000001, xtol=1e-300, rtol=1e-15, maxiter=500)
            return math.sqrt(t)
        if xv >= 1.0:
            return self.xi1
        return brentq(lambda s: self.sol.sol(s)[0] - xv, XI_S, self.xi1, xtol=1e-15, rtol=1e-15, maxiter=500)

    # s = r^2 model interface for the period routine
    def x_of_s(self, s):
        x, _ = self.xm(np.sqrt(np.asarray(s, float)))
        return x

    def dx_ds(self, s):
        xi = np.sqrt(np.asarray(s, float))
        _, m = self.xm(xi)
        return m / (2.0 * xi ** 3)


# ---------------------------------------------------------- analytic models
class Harmonic:
    name = "harmonic (homogeneous sphere)"
    def x_of_s(self, s):
        return np.asarray(s, float)
    def dx_ds(self, s):
        return np.ones_like(np.asarray(s, float))


class Isochrone:
    name = "isochrone b=1"
    def x_of_s(self, s):
        s = np.asarray(s, float)
        return 0.5 - 1.0 / (1.0 + np.sqrt(1.0 + s))
    def dx_ds(self, s):
        w = np.sqrt(1.0 + np.asarray(s, float))
        return 1.0 / (2.0 * w * (1.0 + w) ** 2)


class ConvexQ:
    """Artificial potential defined by q(x) = sqrt(x)/r = 1 - 0.5 x + 0.4 x^2 (q'' = 0.8 > 0).
    Exact: A'(e) = -(0.8/(sqrt2 e^2)) int_0^e x^{3/2}(e-x)^{-1/2} dx = -0.3 pi/sqrt2 for all e."""
    name = "convex-q control (q''=+0.8)"
    c1, c2 = -0.5, 0.4
    XMAX = 1.1
    def q(self, x):
        return 1.0 + self.c1 * x + self.c2 * x * x
    def s_of_x(self, x):
        return x / self.q(x) ** 2
    def ds(self, x):
        q = self.q(x); qp = self.c1 + 2 * self.c2 * x
        return (q - 2 * x * qp) / q ** 3
    def x_of_s(self, s):
        s = np.atleast_1d(np.asarray(s, float))
        lo = np.zeros_like(s); hi = np.full_like(s, self.XMAX)
        for _ in range(80):                      # bisection (s(x) increasing on [0, XMAX])
            mid = 0.5 * (lo + hi)
            up = self.s_of_x(mid) < s
            lo = np.where(up, mid, lo); hi = np.where(up, hi, mid)
        x = 0.5 * (lo + hi)
        for _ in range(3):                       # Newton polish
            x = x - (self.s_of_x(x) - s) / self.ds(x)
        return x
    def dx_ds(self, s):
        return 1.0 / self.ds(self.x_of_s(s))


# ----------------------------------------------------------- period routine
_GX, _GW = roots_legendre(20)


def graded(J=26, npt=20):
    gx, gw = roots_legendre(npt)
    edges = [0.0] + [2.0 ** (-j) for j in range(J, -1, -1)]
    us, ws = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        us.append(0.5 * (b - a) * gx + 0.5 * (a + b)); ws.append(0.5 * (b - a) * gw)
    return np.concatenate(us), np.concatenate(ws)


UN, UW = graded(22, 20)
UN2, UW2 = graded(30, 30)


def turning(model, e, ell, smax):
    W = lambda s: 2.0 * s * (e - np.ravel(model.x_of_s(s))[0]) - ell
    if ell == 0.0:
        sm = 0.0
    else:
        hi = ell / (2.0 * e)
        while W(hi) < 0:
            hi *= 2.0
        sm = brentq(W, 0.0, hi, xtol=1e-300, rtol=1e-15, maxiter=500)
    sp = brentq(W, sm * 1.5 if ell > 0 else 1e-12 * smax, smax, xtol=1e-300, rtol=1e-15, maxiter=500)
    return sm, sp


_TK, _TW = roots_legendre(20)
_TK = 0.5 * (_TK + 1.0); _TW = 0.5 * _TW
UC = 1.0 / 64.0


def _W(model, e, ell, s):
    return 2.0 * s * (e - model.x_of_s(s)) - ell


def _Wp(model, e, s):
    return 2.0 * (e - model.x_of_s(s)) - 2.0 * s * model.dx_ds(s)


def period(model, e, ell, smax, fine=False):
    """p(E,ell) = 2 int dr / sqrt(2(e-x)-ell/r^2) = int_{s-}^{s+} ds / sqrt(W(s)),
    W(s) = 2 s (e - x(s)) - ell, s = r^2.  Each half is mapped by s = s_-+d u^2 (resp.
    s_+-d u^2), which removes the inverse square roots; composite Gauss-Legendre on a
    FIXED dyadic partition in u, so the quadrature error is smooth in ell.  For u<1/64
    W is evaluated as the integral of W' from the turning point (no cancellation)."""
    un, uw = (UN2, UW2) if fine else (UN, UW)
    sm, sp = turning(model, e, ell, smax)
    smid = 0.5 * (sm + sp)
    d1 = smid - sm; d2 = sp - smid
    tot = 0.0
    for side in (1, 2):
        d = d1 if side == 1 else d2
        ds_ = d * un ** 2                       # distance from the turning point
        s_ = sm + ds_ if side == 1 else sp - ds_
        Wv = _W(model, e, ell, s_)
        near = un <= UC
        if near.any():
            base = sm if side == 1 else s_[near]
            pts = base[..., None] + _TK[None, :] * ds_[near][:, None] if side == 2 else \
                sm + _TK[None, :] * ds_[near][:, None]
            integ = ds_[near] * np.sum(_TW[None, :] * _Wp(model, e, pts.ravel()).reshape(pts.shape), axis=1)
            Wv[near] = integ if side == 1 else -integ
        if np.any(Wv <= 0):
            raise RuntimeError("nonpositive W at a node")
        tot += float(np.sum(uw * 2 * d * un / np.sqrt(Wv)))
    return tot


def p_ell0(model, e, smax, h, fine=False):
    """one-sided 5-point derivative at ell = 0 (p is smooth in ell: in s=r^2 the turning
    points and integrand depend smoothly on ell, including ell=0)."""
    vals = [period(model, e, j * h, smax, fine) for j in range(5)]
    c = np.array([-25.0, 48.0, -36.0, 16.0, -3.0]) / 12.0
    return float(np.dot(c, vals)) / h, vals[0]


# ------------------------------------------------------------- A'(e) curvature
def A_prime(star, e, N=60):
    """A'(e) = -(1/(sqrt2 e^2)) int_0^e x^{3/2} q''(x) (e-x)^{-1/2} dx,
    with x^{3/2} q'' = -G/(xi v^2) (identity checked separately).  Gauss-Jacobi."""
    u, w = roots_jacobi(N, -0.5, 1.5)
    xs = e * (1.0 + u) / 2.0
    vals = []
    for xv in xs:
        xi = star.xi_of_x(xv)
        F = star.fields(np.array([xi]))
        qpp = -F["G"][0] / (xi * F["v"][0] ** 2 * xv ** 1.5)
        vals.append(qpp)
    integral = (e / 2.0) ** 2 * float(np.dot(w, vals))
    return -integral / (math.sqrt(2.0) * e * e)


# =================================================================== main
def algebra():
    import sympy as sp
    v, mu, z, nu, G = sp.symbols("v mu z nu G", real=True)
    vd = v * (mu - 1 - v); mud = mu * (3 - mu - z); zd = z * (mu - 1 + z / nu)
    D = mu - 3 + sp.Rational(3, 5) * z
    Dd = mud + sp.Rational(3, 5) * zd
    claim = -(mu - z / 5) * D + sp.Rational(3, 5) * (1 / nu - sp.Rational(1, 5)) * z ** 2
    check("sympy: D-dot identity exact", sp.simplify(Dd - claim) == 0)
    bad = -(mu - z / 5) * D + sp.Rational(3, 5) * (1 / nu - sp.Rational(1, 4)) * z ** 2
    check("sympy: mutated D identity rejected", sp.simplify(Dd - bad) != 0)
    Gd = vd * (1 + v / 2) - mud                     # d/dL of v + v^2/4 - mu
    # with D>=0, i.e. z >= (5/3)(3-mu), and mu>0: -mud = mu(z-3+mu) >= (2/3) mu (3-mu)
    lower = vd * (1 + v / 2) + sp.Rational(2, 3) * mu * (3 - mu)
    gap = sp.expand(Gd - lower)                     # = mu (z - (5/3)(3-mu)) = (5/3) mu D
    check("sympy: G-dot minus lower bound = (5/3) mu D (>=0 iff D>=0)", sp.simplify(gap - sp.Rational(5, 3) * mu * D) == 0)
    P = lower.subs(mu, v + v ** 2 / 4 - G)
    P0 = sp.factor(sp.expand(P.subs(G, 0)))
    check("sympy: G-independent term = v(2-v)^2(v+3)/12",
          sp.simplify(P0 - v * (2 - v) ** 2 * (v + 3) / 12) == 0, str(P0))
    cG = sp.simplify(-(sp.expand(P) - sp.expand(P.subs(G, 0))) / G)
    check("sympy: remainder = -c G with c(v=2,G=0) = 2", sp.simplify(cG.subs({v: 2, G: 0}) - 2) == 0, "c=" + str(sp.expand(cG)))
    # q'' identity: q = sqrt(x)/r, dx/dL = v x, dv/dL = vd  (L = log r)
    L = sp.symbols("L")
    xf = sp.Function("x")(L); vf = sp.Function("v")(L); muf = sp.Function("mu")(L)
    q = sp.sqrt(xf) * sp.exp(-L)
    subsd = {sp.Derivative(xf, L): vf * xf, sp.Derivative(vf, L): vf * (muf - 1 - vf)}
    qp = (sp.diff(q, L) / sp.diff(xf, L)).subs(subsd)
    qpp = (sp.diff(qp, L).subs(subsd)) / (vf * xf)
    Gexpr = vf + vf ** 2 / 4 - muf
    check("sympy: x^{3/2} q'' = -G/(r v^2)",
          sp.simplify(xf ** sp.Rational(3, 2) * qpp + Gexpr / (sp.exp(L) * vf ** 2)) == 0)
    # elementary integral and the A'(e) kernel
    x, e, y = sp.symbols("x e y", positive=True)
    F = -2 * sp.sqrt((e - x) / x) / e
    check("sympy: d/dx[-2 sqrt((e-x)/x)/e] = x^{-3/2}(e-x)^{-1/2}",
          sp.simplify(sp.diff(F, x) - x ** sp.Rational(-3, 2) * (e - x) ** sp.Rational(-1, 2)) == 0)
    I = sp.integrate(x ** sp.Rational(3, 2) * (e - x) ** sp.Rational(-1, 2), (x, 0, e))
    check("sympy: int_0^e x^{3/2}(e-x)^{-1/2} dx = 3 pi e^2/8", sp.simplify(I - 3 * sp.pi * e ** 2 / 8) == 0)


def main():
    print("columns Lemma 11 independent test; numpy", np.__version__)
    print("\n== exact algebra (sympy)")
    algebra()
    # ---------------------------------------------------- controls first
    print("\n== controls with known exact answers")
    H = Harmonic()
    dp, p0 = p_ell0(H, 0.7, 50.0, 1e-3)
    check("harmonic period = pi/sqrt2", abs(p0 - math.pi / math.sqrt(2)) < 1e-12, f"p0={p0:.15f}")
    check("harmonic p_ell == 0 (control: strict sign must FAIL)", abs(dp) < 1e-9, f"p_ell={dp:.3e}")
    I = Isochrone()
    for e in (0.1, 0.3, 0.45):
        dp, p0 = p_ell0(I, e, 1e6, 1e-3 * e)
        exact = 2 * math.pi / (1 - 2 * e) ** 1.5
        check(f"isochrone e={e} period = 2pi/(-2E)^1.5", abs(p0 / exact - 1) < 1e-11, f"p0={p0:.14f} exact={exact:.14f}")
        check(f"isochrone e={e} p_ell == 0 (control: strict sign must FAIL)", abs(dp) < 1e-7 * p0, f"p_ell={dp:.3e}")
    Cq = ConvexQ()
    xs = np.linspace(1e-6, 1.0, 2001)
    xs = np.linspace(0.0, Cq.XMAX, 2201)
    check("convex-q control defines a monotone r(x) on [0,1.1] (s'(x)>0)", bool(np.all(Cq.ds(xs) > 0)))
    target = 0.3 * math.pi / math.sqrt(2.0)
    for e in (0.2, 0.6, 1.0):
        smax = float(Cq.s_of_x(Cq.XMAX))
        dp, _ = p_ell0(Cq, e, smax, 1e-4 * e)
        check(f"convex-q e={e}: p_ell = +0.3pi/sqrt2 (identity p_ell=-A' with a NONZERO value)",
              abs(dp - target) < 2e-6, f"p_ell={dp:.9f} target={target:.9f}")
        check(f"convex-q e={e}: lemma's sign claim correctly FAILS here", dp > 0.0)

    # ---------------------------------------------------- polytropes
    results = {}
    for k in (1.1, 1.5, 2.5, 3.4):
        n = k + 1.5
        print(f"\n== Lane-Emden k={k}  n=nu={n}")
        S = Star(n)
        check(f"k={k} finite radius", S.finite, f"xi1={S.xi1:.10f}")
        if abs(n - 3.0) < 1e-12:
            check("n=3 xi1 matches 6.896848619", abs(S.xi1 - 6.896848619376960) < 1e-8, f"{S.xi1:.12f}")
        if abs(n - 4.0) < 1e-12:
            check("n=4 xi1 matches 14.97154635", abs(S.xi1 - 14.971546348838) < 1e-7, f"{S.xi1:.12f}")
        # series diagnostics
        G0, G1, G2 = (float(S.Gser[i]) for i in range(3))
        check(f"k={k} G series: G0=G1=0, G2>0", abs(G0) < 1e-30 and abs(G1) < 1e-30 and G2 > 0, f"G2={G2:.6e}")
        # grid
        xi = np.concatenate([np.geomspace(1e-4, XI_S, 400, endpoint=False),
                             np.linspace(XI_S, S.xi1 * (1 - 1e-9), 6000)])
        F = S.fields(xi)
        check(f"k={k} central limits (v,mu,z)->(2,3,0)",
              abs(F["v"][0] - 2) < 1e-7 and abs(F["mu"][0] - 3) < 1e-7 and F["z"][0] < 1e-7)
        check(f"k={k} 0<v<2 on grid", bool(np.all(F["v"] > 0) and np.all(F["v"] < 2)),
              f"max v={F['v'].max():.15f}")
        # D>0 ; scale-normalised minimum
        Dn = F["D"] / np.maximum(F["z"] ** 2, 1e-300)
        inner = xi > 1e-3
        check(f"k={k} D>0 on grid", bool(np.all(F["D"][inner] > 0)), f"min D/z^2={Dn[inner].min():.4e}")
        Gn = F["G"] / xi ** 4
        check(f"k={k} G>0 on grid", bool(np.all(F["G"] > 0)), f"min G/xi^4={Gn.min():.4e}, min G={F['G'].min():.3e}")
        # manuscript ODE system cross-check
        def rhs(L, y):
            v, mu, z = y
            return [v * (mu - 1 - v), mu * (3 - mu - z), z * (mu - 1 + z / n)]
        L0 = math.log(XI_S); L1 = math.log(S.xi1 * (1 - 1e-3))
        F0 = S.fields(np.array([XI_S]))
        so = solve_ivp(rhs, (L0, L1), [F0["v"][0], F0["mu"][0], F0["z"][0]], method="DOP853",
                       rtol=1e-12, atol=1e-14, dense_output=True)
        Ls = np.linspace(L0, L1, 300)
        Y = so.sol(Ls)
        Fd = S.fields(np.exp(Ls))
        err = max(np.max(np.abs(Y[0] / Fd["v"] - 1)), np.max(np.abs(Y[1] / Fd["mu"] - 1)),
                  np.max(np.abs(Y[2] / Fd["z"] - 1)))
        check(f"k={k} manuscript (v,mu,z) ODE reproduces definitions (xi<=0.999 xi1)", err < 1e-8, f"max rel err={err:.2e}")
        # D-dot identity and mutated control
        Lg = np.linspace(math.log(0.5), math.log(S.xi1 * 0.9), 200)
        dL = 2e-3
        Fc = S.fields(np.exp(Lg))
        Fs = [S.fields(np.exp(Lg + j * dL))["D"] for j in (-2, -1, 1, 2)]
        Ddot = (Fs[0] - 8 * Fs[1] + 8 * Fs[2] - Fs[3]) / (12 * dL)
        rhsD = -(Fc["mu"] - Fc["z"] / 5) * Fc["D"] + 0.6 * (1 / n - 0.2) * Fc["z"] ** 2
        rhsBad = -(Fc["mu"] - Fc["z"] / 5) * Fc["D"] + 0.6 * (1 / n - 0.25) * Fc["z"] ** 2
        scale = np.maximum(np.abs(rhsD), 1e-3 * Fc["z"] ** 2)
        r_ok = float(np.max(np.abs(Ddot - rhsD) / scale))
        r_bad = float(np.max(np.abs(Ddot - rhsBad) / scale))
        check(f"k={k} D-dot identity (finite differences of the definitions)", r_ok < 1e-5, f"rel resid={r_ok:.2e}")
        check(f"k={k} mutated D identity (1/nu-1/4) is rejected", r_bad > 1e-2, f"rel resid={r_bad:.2e}")
        # curvature identity x^{3/2} q'' = -G/(r v^2)
        xs_ = np.linspace(0.3, S.xi1 * 0.99, 60)
        hh = 1e-4
        def qprime(xx):
            x, m = S.xm(xx)
            dq = (m / xx ** 2) / (2 * np.sqrt(x) * xx) - np.sqrt(x) / xx ** 2
            return dq / (m / xx ** 2)
        xa, _ = S.xm(xs_ + hh); xb, _ = S.xm(xs_ - hh)
        qpp_fd = (qprime(xs_ + hh) - qprime(xs_ - hh)) / (xa - xb)
        Fq = S.fields(xs_)
        qpp_id = -Fq["G"] / (xs_ * Fq["v"] ** 2 * Fq["x"] ** 1.5)
        rel = float(np.max(np.abs(qpp_fd / qpp_id - 1)))
        check(f"k={k} identity x^1.5 q''=-G/(r v^2)", rel < 1e-5, f"max rel={rel:.2e}")
        check(f"k={k} q''<0 (finite differences, no identity used)", bool(np.all(qpp_fd < 0)))
        # A'(e) and the period derivative
        smax = S.xi1 ** 2
        rows = []
        for e in (0.02, 0.2, 0.5, 0.8, 0.95, 0.999, 1.0):
            Ap = A_prime(S, e, 60)
            Ap2 = A_prime(S, e, 90)
            h = 2e-3 * e * min(S.xi_of_x(e) ** 2, 1.0)
            dp, p0 = p_ell0(S, e, smax, h)
            dp2, _ = p_ell0(S, e, smax, h / 2)
            dp3, p03 = p_ell0(S, e, smax, h, fine=True)
            check(f"k={k} e={e} quadrature converged (fine rule)", abs(dp3 - dp) < 1e-5 * abs(dp) + 1e-12
                  and abs(p03 - p0) < 1e-12 * p0, f"dp diff={abs(dp3-dp):.1e} p0 diff={abs(p03-p0):.1e}")
            rows.append((e, p0, Ap, dp))
            print(f"   e={e:6.3f}  p(E,0)={p0:.10f}  A'(e)={Ap:.10e} (N60-N90 diff {abs(Ap-Ap2):.1e})"
                  f"  p_ell(E,0)={dp:.10e} (h/2 diff {abs(dp-dp2):.1e})")
            check(f"k={k} e={e} A'(e)>0", Ap > 0)
            check(f"k={k} e={e} p_ell(E,0)<0 from the period itself", dp < 0)
            check(f"k={k} e={e} p_ell(E,0) = -A'(e)", abs(dp + Ap) < 1e-5 * max(abs(Ap), 1e-3),
                  f"rel diff={abs(dp + Ap) / abs(Ap):.2e}")
        results[k] = rows

    # ---------------------------------------------------- polytrope controls
    print("\n== polytrope controls")
    P5 = Star(5.0, xi_max=200.0)
    xi = np.linspace(0.1, 150.0, 3000)
    F = P5.fields(xi)
    check("n=5 (Plummer): D identically 0 (forcing vanishes)", float(np.max(np.abs(F["D"]))) < 1e-8,
          f"max|D|={np.max(np.abs(F['D'])):.2e}")
    P6 = Star(6.0, xi_max=400.0)
    xi = np.linspace(0.1, 300.0, 6000)
    F = P6.fields(xi)
    check("n=6 > 5: barrier D>0 FAILS (forcing (1/nu-1/5)z^2 < 0)", float(np.min(F["D"])) < 0,
          f"min D={np.min(F['D']):.3e}")
    print(f"   n=5 info: min G on grid = {np.min(P5.fields(np.linspace(0.1, 150.0, 3000))['G']):.3e}")
    neg = xi[F["G"] < 0]
    print(f"   n=6 info: min G = {np.min(F['G']):.3e}; G<0 for xi in [{neg.min() if neg.size else float('nan'):.3f}, ...]")
    check("n=6 > 5: curvature sign q''<0 itself FAILS somewhere (G<0)", bool(neg.size > 0))
    P6b = Star(6.0, xi_max=2.0e4)
    xfar, _ = P6b.xm(np.array([1.9e4]))
    for e in (0.3, 0.6, 0.85, 0.9):
        if e < xfar[0]:
            Ap = A_prime(P6b, e, 90)
            smax6 = 1.9e4 ** 2
            dp6, _ = p_ell0(P6b, e, smax6, 2e-3 * e * min(P6b.xi_of_x(e) ** 2, 1.0))
            print(f"   n=6 e={e}: A'(e)={Ap:.6e}  p_ell(E,0)={dp6:.6e}  (sum {dp6 + Ap:.1e})")
    print("   (n=6 is outside the lemma: infinite-radius polytrope; reported to show nu<5 is used)")

    print()
    if FAIL:
        print(f"SUMMARY: {len(FAIL)} FAILED: " + "; ".join(FAIL))
        return 1
    print("SUMMARY: all checks passed (controls behave as predicted)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
