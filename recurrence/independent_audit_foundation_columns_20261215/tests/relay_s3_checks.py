#!/usr/bin/env python3
"""Independent numerical checks of relay Section 2 (polynomial flow bounds) and
Section 3 (Lemma 3 (osc)/(HS), (mix), time weights), with negative controls.

Model: the analytic Plummer potential U = -1/sqrt(1+r^2) (any analytic cored
potential with d_ell Omega != 0 serves; the manuscript's patch is analytic).
Coordinates (r, w, ell): radial position, radial velocity, squared angular momentum.

A  Z(u) = Om_ell d_w r_u - Om_w d_ell r_u  (at fixed r):  Z(0)=0, Z'(0)=Om_ell,
   periodic (the secular part is killed), sublevel |{|Z|<2h}| <= C h^a.
   Controls: harmonic star (xi = 0, Z == 0: no decay), flat C^infty zero
   exp(-1/u^2) (no power law), wrong vector (secular growth).
B  HS preimage sum  sum_pre |g'| <= sup|g'| + TV(g') for g(w) = r_D(w) at fixed r, ell;
   polynomial growth in D.  Control: an exponentially stretching map.
C  Flow derivative growth exponents vs (p1,p2) = (3,10); Cartesian monodromy
   preserves the Gram matrix, |tr| <= 2, powers bounded by C(1+n).
   Control: a non-Gram-preserving perturbation grows exponentially.
D  Weighted Schur sums with W_b = exp(a s^beta) and the forward weight;
   bounded iff p(M+1) <= theta (manuscript requires p(M+3) <= theta).  Control: p too big.
E  Gevrey cutoff exp(-x^{-beta/(1-beta)}): Fourier decay exp(-c s^beta) vs
   algebraic decay for a C^k bump (control).
"""
import math
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def slope(xs, ys):
    xs = np.log(np.asarray(xs, float)); ys = np.log(np.asarray(ys, float))
    return float(np.polyfit(xs, ys, 1)[0])


# ------------------------------------------------------------------ models
class Plummer:
    name = "Plummer"
    U0 = -1.0
    def U(self, r): return -1.0 / np.sqrt(1.0 + r * r)
    def dU(self, r): return r * (1.0 + r * r) ** -1.5
    def ddU(self, r): return (1.0 - 2.0 * r * r) * (1.0 + r * r) ** -2.5
    def x_of_s(self, s): return 1.0 - 1.0 / np.sqrt(1.0 + np.asarray(s, float))
    def dx_ds(self, s): return 0.5 * (1.0 + np.asarray(s, float)) ** -1.5


class Harmonic:
    name = "harmonic"
    U0 = 0.0
    def U(self, r): return 0.5 * r * r
    def dU(self, r): return r
    def ddU(self, r): return np.ones_like(r) if isinstance(r, np.ndarray) else 1.0
    def x_of_s(self, s): return 0.5 * np.asarray(s, float)
    def dx_ds(self, s): return 0.5 * np.ones_like(np.asarray(s, float))


# --------------------------------------------- radial period (s = r^2 quadrature)
def graded(J=22, npt=20):
    gx, gw = roots_legendre(npt)
    edges = [0.0] + [2.0 ** (-j) for j in range(J, -1, -1)]
    us, ws = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        us.append(0.5 * (b - a) * gx + 0.5 * (a + b)); ws.append(0.5 * (b - a) * gw)
    return np.concatenate(us), np.concatenate(ws)


UN, UW = graded()
_TK, _TW = roots_legendre(20); _TK = 0.5 * (_TK + 1); _TW = 0.5 * _TW


def period(model, E, ell, smax=1e4):
    e = E - model.U0
    W = lambda s: 2.0 * s * (e - float(np.ravel(model.x_of_s(s))[0])) - ell
    # W is concave in s here (y=s x(s) convex); bracket the two roots around its maximum
    from scipy.optimize import minimize_scalar
    smx = 1.0
    while W(4 * smx) > W(smx) and smx < smax:
        smx *= 4
    opt = minimize_scalar(lambda s: -W(s), bounds=(0.0, min(4 * smx, smax)), method="bounded",
                          options={"xatol": 1e-14})
    sstar = opt.x
    if W(sstar) <= 0:
        raise RuntimeError("no allowed radial interval")
    sm = brentq(W, 0.0, sstar, xtol=1e-300, rtol=1e-15)
    sp = brentq(W, sstar, smax, xtol=1e-300, rtol=1e-15)
    smid = 0.5 * (sm + sp); tot = 0.0
    for side in (1, 2):
        d = (smid - sm) if side == 1 else (sp - smid)
        dd = d * UN ** 2
        s_ = sm + dd if side == 1 else sp - dd
        Wv = 2.0 * s_ * (e - model.x_of_s(s_)) - ell
        near = UN <= 1 / 64
        base = (sm + 0 * dd[near]) if side == 1 else s_[near]
        pts = base[:, None] + _TK[None, :] * dd[near][:, None]
        Wp = 2.0 * (e - model.x_of_s(pts)) - 2.0 * pts * model.dx_ds(pts)
        integ = dd[near] * np.sum(_TW[None, :] * Wp, axis=1)
        Wv[near] = integ if side == 1 else -integ
        tot += float(np.sum(UW * 2 * d * UN / np.sqrt(Wv)))
    return tot


def Omega_derivs(model, r, w, ell, h=1e-5):
    E = 0.5 * w * w + model.U(r) + ell / (2 * r * r)
    Om = lambda E_, l_: 2 * math.pi / period(model, E_, l_)
    OE = (Om(E + h, ell) - Om(E - h, ell)) / (2 * h)
    Ol = (Om(E, ell + h) - Om(E, ell - h)) / (2 * h)
    # at fixed (r, w): dE/dw = w, dE/dell = 1/(2 r^2)
    return Om(E, ell), OE * w, OE / (2 * r * r) + Ol, period(model, E, ell)


def flow(model, r0, w0, ell, T, dense=True, rtol=1e-11):
    """radial flow with first variations in w and ell at fixed r."""
    def rhs(t, y):
        r, w, rw, ww, rl, wl = y
        k = -model.ddU(r) - 3 * ell / r ** 4
        return [w, -model.dU(r) + ell / r ** 3, ww, k * rw, wl, k * rl + 1 / r ** 3]
    return solve_ivp(rhs, (0, T), [r0, w0, 0, 1, 0, 0], method="DOP853", rtol=rtol,
                     atol=1e-13, dense_output=dense)


def sublevel(Z, du, h):
    return du * np.count_nonzero(np.abs(Z) < 2 * h)


# =================================================================== A
def part_A():
    print("\n== A: Lemma 3 (osc) phase function Z(u)")
    P = Plummer()
    rng = np.random.default_rng(20261215)
    hs = np.geomspace(1e-5, 1e-3, 9)
    slopes = []
    for trial in range(6):
        r0 = rng.uniform(0.6, 1.4); w0 = rng.uniform(-0.25, 0.25); ell = rng.uniform(0.1, 0.5)
        Om, Ow, Ol, p = Omega_derivs(P, r0, w0, ell)
        sol = flow(P, r0, w0, ell, 12 * p)
        dZ0 = (Ol * sol.sol(1e-6)[2] - Ow * sol.sol(1e-6)[4]) / 1e-6
        Z = np.array([Ol * sol.sol(0.0)[2] - Ow * sol.sol(0.0)[4]])
        # periodicity: compare Z on [0,p] and [10p,11p]
        uu = np.linspace(0, p, 20001)
        Y0 = sol.sol(uu); Y10 = sol.sol(uu + 10 * p)
        Z0 = Ol * Y0[2] - Ow * Y0[4]; Z10 = Ol * Y10[2] - Ow * Y10[4]
        perr = float(np.max(np.abs(Z10 - Z0)))
        grow = float(np.max(np.abs(Y10[2]))) / float(np.max(np.abs(Y0[2])))
        growbad = float(np.max(np.abs(Ol * Y10[2] + Ow * Y10[4]))) / float(np.max(np.abs(Ol * Y0[2] + Ow * Y0[4])))
        print(f"   pt{trial}: r={r0:.3f} w={w0:+.3f} ell={ell:.3f} p={p:.4f} Om_ell|rw={Ol:.4e} Om_w={Ow:.3e}")
        check(f"A{trial} Z(0)=0 and Z'(0)=Om_ell", abs(Z[0]) < 1e-14 and abs(dZ0 / Ol - 1) < 1e-4,
              f"Z'(0)/Om_ell={dZ0 / Ol:.6f}")
        check(f"A{trial} Z periodic (secular term killed) while d_w r_u grows",
              perr < 1e-6 * float(np.max(np.abs(Z0))) + 1e-9 and grow > 3.0,
              f"|Z(u+10p)-Z(u)|max={perr:.1e}, growth of d_w r_u x{grow:.1f}")
        check(f"A{trial} control: wrong vector (Om_ell,+Om_w) is secular", growbad > 3.0, f"x{growbad:.1f}")
        # sublevel sets on delay windows of length two
        worst = []
        for u0 in (0.0, 3.0, 7.0, 9.5 * p):
            uw = np.linspace(u0, u0 + 2.0, 2000001); du = uw[1] - uw[0]
            Yw = sol.sol(uw)
            Zw = Ol * Yw[2] - Ow * Yw[4]
            ms = [sublevel(Zw, du, h) for h in hs]
            if min(ms) > 0:
                worst.append(slope(hs, ms))
        a_fit = min(worst)
        slopes.append(a_fit)
        check(f"A{trial} sublevel |{{|Z|<2h}}| ~ h^a with a>0", a_fit > 0.4, f"min fitted a={a_fit:.3f}")
    print(f"   fitted exponents a: {np.round(slopes, 3)} (simple zeros give a=1)")
    # control 1: harmonic star, Omega constant -> xi = 0 -> Z == 0
    H = Harmonic()
    Om, Ow, Ol, p = Omega_derivs(H, 1.0, 0.1, 0.3)
    sol = flow(H, 1.0, 0.1, 0.3, 4.0)
    u = np.linspace(0, 2, 200001); du = u[1] - u[0]
    Y = sol.sol(u); Z = Ol * Y[2] - Ow * Y[4]
    ms = [sublevel(Z, du, h) for h in hs]
    check("control harmonic: Om_ell=Om_w=0, sublevel set is the whole window (no decay)",
          abs(Ol) < 1e-8 and abs(Ow) < 1e-8 and min(ms) > 1.99, f"Om_ell={Ol:.1e}, |set|={min(ms):.3f}")
    # control 2: flat C^infty zero exp(-1/u^2): no power law
    u = np.linspace(1e-9, 2, 2000001); du = u[1] - u[0]
    Zf = np.exp(-1.0 / u ** 2)
    hf = np.geomspace(1e-12, 1e-6, 7)
    mf = [sublevel(Zf, du, h) for h in hf]
    af = slope(hf, mf)
    check("control flat zero exp(-1/u^2): fitted exponent ~0 (power law fails)", af < 0.08, f"a={af:.3f}")


# =================================================================== B + C
def part_BC():
    print("\n== B: (HS) preimage sums;  C: polynomial flow growth")
    P = Plummer()
    r0, ell = 1.0, 0.3
    Ecap = -0.15
    wmax = math.sqrt(2 * (Ecap - P.U(r0) - ell / (2 * r0 * r0)))
    N = 1601
    ws = np.linspace(-wmax, wmax, N)
    Ds = np.array([10.0, 20.0, 40.0, 80.0, 160.0])

    def rhs(t, y):
        Y = y.reshape(6, N)
        r, w, rw, ww, rl, wl = Y
        k = -P.ddU(r) - 3 * ell / r ** 4
        return np.concatenate([w, -P.dU(r) + ell / r ** 3, ww, k * rw, wl, k * rl + 1 / r ** 3])
    y0 = np.concatenate([np.full(N, r0), ws, np.zeros(N), np.ones(N), np.zeros(N), np.zeros(N)])
    sol = solve_ivp(rhs, (0, Ds[-1]), y0, method="DOP853", rtol=1e-11, atol=1e-13, t_eval=Ds)
    sums, bounds, sup1, sup2 = [], [], [], []
    for i, D in enumerate(Ds):
        Y = sol.y[:, i].reshape(6, N)
        g = Y[0]; gp = Y[2]
        tv = float(np.sum(np.abs(np.diff(gp))))
        best = 0.0
        for rho in np.linspace(g.min(), g.max(), 402)[1:-1]:
            sgn = np.sign(g - rho)
            idx = np.nonzero(sgn[:-1] * sgn[1:] < 0)[0]
            if idx.size == 0:
                continue
            t = (rho - g[idx]) / (g[idx + 1] - g[idx])
            val = float(np.sum(np.abs(gp[idx] + t * (gp[idx + 1] - gp[idx]))))
            best = max(best, val)
        sums.append(best); bounds.append(float(np.max(np.abs(gp))) + tv)
        sup1.append(float(np.max(np.abs(gp))))
        sup2.append(float(np.max(np.abs(np.gradient(gp, ws)))))
        print(f"   D={D:6.1f}: max_rho sum|g'| = {best:.4e}   sup|g'|+TV(g') = {bounds[-1]:.4e}")
    check("B Rolle/TV bound  sum_pre|g'| <= sup|g'| + TV(g')  at every D",
          all(s <= b * (1 + 1e-6) for s, b in zip(sums, bounds)))
    sB = slope(Ds[1:], np.array(sums)[1:])
    check("B preimage sum grows polynomially (fitted exponent <= 3)", sB < 3.0, f"exponent={sB:.3f} (expect ~2)")
    # control: exponentially stretching map g(w) = sin(exp(lam D) w)
    lam = 0.05
    cs = []
    for D in Ds:
        gg = np.sin(np.exp(lam * D) * np.linspace(-1, 1, 400001) * 3)
        gpp = 3 * np.exp(lam * D) * np.cos(np.exp(lam * D) * np.linspace(-1, 1, 400001) * 3)
        cs.append(float(np.sum(np.abs(np.diff(gpp)))) + float(np.max(np.abs(gpp))))
    local = slope(Ds[-2:], cs[-2:])
    check("B control: hyperbolic stretching gives super-polynomial growth (local exponent > 6)", local > 6.0,
          f"local exponent at D=80..160: {local:.2f}")
    s1 = slope(Ds[1:], sup1[1:]); s2 = slope(Ds[1:], sup2[1:])
    check("C first variation grows like u^{p1'} with p1' <= p1 = 3", s1 < 3.0, f"exponent={s1:.3f} (expect 1)")
    check("C second variation grows like u^{p2'} with p2' <= p2 = 10", s2 < 10.0,
          f"exponent={s2:.3f} (true growth u^2; grid differences of g' under-resolve at large D)")

    # Cartesian monodromy over one radial period
    for ellm in (0.3, 1e-2, 1e-6):
        w0 = 0.1
        p = period(P, 0.5 * w0 * w0 + P.U(r0) + ellm / (2 * r0 * r0), ellm)
        L = math.sqrt(ellm)

        def rhs3(t, y):
            X = y[0:3]; V = y[3:6]
            r = math.sqrt(X @ X)
            k = P.dU(r) / r
            Mx = y[6:10].reshape(2, 2)
            A = np.array([[0.0, 1.0], [-k, 0.0]])
            return np.concatenate([V, -k * X, (A @ Mx).ravel()])
        X0 = np.array([r0, 0, 0]); V0 = np.array([w0, L / r0, 0])
        so = solve_ivp(rhs3, (0, p), np.concatenate([X0, V0, np.eye(2).ravel()]), method="DOP853",
                       rtol=1e-12, atol=1e-14)
        M = so.y[6:10, -1].reshape(2, 2)
        G = np.array([[X0 @ X0, X0 @ V0], [X0 @ V0, V0 @ V0]])
        gram_err = float(np.max(np.abs(M @ G @ M.T - G))) / float(np.max(np.abs(G)))
        tr = float(np.trace(M)); det = float(np.linalg.det(M))
        Mn = np.eye(2); worst = 0.0; growth = []
        for n in range(1, 2001):
            Mn = Mn @ M
            nm = float(np.linalg.norm(Mn, 2)); worst = max(worst, nm / (1 + n)); growth.append(nm)
        print(f"   ell={ellm:.0e}: tr M={tr:+.9f} det M={det:.12f} Gram err={gram_err:.1e} "
              f"max||M^n||={max(growth):.3e} cond(G)^.5={math.sqrt(np.linalg.cond(G)):.3e}")
        check(f"C monodromy ell={ellm:.0e}: det=1, M G M^T=G, |tr|<=2",
              abs(det - 1) < 1e-8 and gram_err < 1e-8 and abs(tr) <= 2 + 1e-8)
        check(f"C monodromy ell={ellm:.0e}: ||M^n|| <= C(1+n)", worst < 10.0, f"max ||M^n||/(1+n)={worst:.3e}")
    Mbad = np.array([[1.2, 0.3], [0.4, 1.0]])
    Mn = np.linalg.matrix_power(Mbad, 200)
    check("C control: non-Gram-preserving matrix (|tr|>2) grows exponentially",
          abs(np.trace(Mbad)) > 2 and np.linalg.norm(Mn, 2) > 1e10, f"||M^200||={np.linalg.norm(Mn, 2):.2e}")


# =================================================================== D
def schur(T, beta, M, theta, a=1.0, direction="backward", coef=None):
    """max row and column sums of the weighted kernel on blocks 0..T."""
    j = np.arange(T + 1, dtype=float)
    if coef is None:
        coef = (1 + j) ** (-theta)
    if direction == "backward":
        W = a * j ** beta
        allowed = lambda i, jj: i <= jj             # target earlier than source
    else:
        W = a * ((T - j) ** beta + T ** beta - j ** beta)
        allowed = lambda i, jj: i >= jj
    rows = np.zeros(T + 1); cols = np.zeros(T + 1)
    for i in range(T + 1):
        mask = allowed(i, j)
        ker = np.exp(W[i] - W[mask]) * coef[mask] * (1 + np.abs(i - j[mask])) ** M
        rows[i] = ker.sum()
        cols[mask] += ker
    return rows.max(), cols.max()


def part_D():
    print("\n== D: time weights / Schur test")
    Mp = 4                    # manuscript's M (at least four)
    M = Mp + 2                # block exponent after the stellar inverse
    theta = 0.5
    for p, expect_bounded in ((0.04, True), (0.10, False)):
        beta = 1 - p
        vals = []
        for T in (250, 1000, 4000):
            r, c = schur(T, beta, M, theta)
            vals.append(math.sqrt(r * c))
        g = slope([250, 1000, 4000], vals)
        tag = "p(M+1)=%.2f %s theta=%.2f" % (p * (M + 1), "<" if p * (M + 1) < theta else ">", theta)
        print(f"   backward, {tag}: Schur norms {np.round(vals, 3)}  growth exponent {g:.3f}")
        if expect_bounded:
            check("D backward weighted kernel bounded uniformly (p(M+1)<theta)", g < 0.02, f"exp={g:.3f}")
        else:
            check("D control: p(M+1)>theta gives growth ~T^{p(M+1)-theta}", g > 0.1, f"exp={g:.3f}")
    # forward weight with coefficient exp(-c (T-j)^beta): bounded uniformly in T
    p = 0.04; beta = 1 - p
    vals = []
    for T in (250, 1000, 4000, 16000):
        jj = np.arange(T + 1, dtype=float)
        r, c = schur(T, beta, M, theta, direction="forward", coef=np.exp(-0.5 * (T - jj) ** beta) * (1 + T - jj) ** 3)
        vals.append(math.sqrt(r * c))
    # T-independent majorant: drop the factor exp(-a[i^b - j^b]) <= 1 and maximise over m = T - (index)
    nn = np.arange(0, 200001, dtype=float)
    Rstar = max(float(np.sum((1 + nn) ** M * np.exp(m ** beta - (m + nn) ** beta) * np.exp(-0.5 * (m + nn) ** beta)
                             * (1 + m + nn) ** 3)) for m in np.arange(0, 400, 1.0))
    Cstar = max(float(np.sum((1 + nn[:int(m) + 1]) ** M * np.exp((m - nn[:int(m) + 1]) ** beta - m ** beta))
                      * np.exp(-0.5 * m ** beta) * (1 + m) ** 3) for m in np.arange(0, 4000, 1.0))
    Bstar = math.sqrt(Rstar * Cstar)
    check("D forward weight, coefficient poly*exp(-c(T-j)^beta): Schur norm <= T-independent majorant",
          max(vals) <= Bstar, f"norms {np.round(vals, 1)} <= {Bstar:.1f} (increase saturates: no T in the majorant)")
    vals = []
    for T in (250, 1000, 4000):
        r, c = schur(T, beta, M, theta, direction="forward", coef=np.ones(T + 1))
        vals.append(math.sqrt(r * c))
    g = slope([250, 1000, 4000], vals)
    check("D forward, constant coefficient: cost <= C(1+T)^{p(M+4)} (manuscript M)", g <= p * (Mp + 4) + 1e-9,
          f"exp={g:.3f} vs p(M+4)={p * (Mp + 4):.3f}")
    # tail integral: int_s^inf (1+l)^d e^{-a l^beta} dl)^{1/2} <= C (1+s)^{d+1} e^{-a s^beta}
    from scipy.integrate import quad
    d, a = 3.0, 1.0
    rat = []
    for s in (1.0, 10.0, 100.0, 1000.0, 1e4):
        I = quad(lambda l: (1 + l) ** (2 * d) * math.exp(-2 * a * (l ** beta - s ** beta)), s, np.inf, limit=400)[0]
        rat.append(math.sqrt(I) / (1 + s) ** (d + 1))
    check("D tail integral bound (Cauchy-Schwarz) bounded in s", max(rat) < 10 * rat[0] + 1, f"{np.round(rat, 4)}")


# =================================================================== E
def part_E():
    print("\n== E: (mix) Gevrey amplitude decay")
    x = np.linspace(0, 1, 2 ** 17 + 1)[1:-1]
    dx = x[1] - x[0]
    for beta in (0.5, 0.6):
        al = beta / (1 - beta)
        psi = lambda y: np.exp(-y ** (-al))
        phi = psi(x) * psi(1 - x)
        ss = np.arange(10, 1601, 10, dtype=float)
        F = np.array([abs(np.sum(phi * np.exp(1j * s * x)) * dx) for s in ss])
        good = F > 3e-16
        env = np.maximum.accumulate(F[good][::-1])[::-1]     # envelope: running max from the right
        sg = ss[good]
        third = len(sg) // 3
        q_first = slope(sg[:third], env[:third]); q_last = slope(sg[-third:], env[-third:])
        c_str = -np.polyfit(sg ** beta, np.log(env), 1)[0]
        print(f"   beta={beta}: s in [{sg[0]:.0f},{sg[-1]:.0f}], fitted c in exp(-c s^beta) = {c_str:.3f};"
              f" local power exponent {q_first:.2f} (first third) -> {q_last:.2f} (last third)")
        check(f"E Gevrey-1/beta bump (beta={beta}): super-algebraic decay (local exponent keeps steepening, < -8)",
              c_str > 0 and q_last < -8 and q_last < 1.5 * q_first)
    # control: C^3 bump decays only algebraically ~ s^{-4}
    k = 3
    phi = (4 * x * (1 - x)) ** k
    ss = np.geomspace(50, 3000, 40)
    F = np.array([abs(np.sum(phi * np.exp(1j * s * x)) * dx) for s in ss])
    env = np.maximum.accumulate(F[::-1])[::-1]
    sl = slope(ss, env)
    half = len(ss) // 2
    q1 = slope(ss[:half], env[:half]); q2 = slope(ss[half:], env[half:])
    check("E control: C^k bump (k=3) decays only algebraically, exponent ~ -(k+1) and NOT steepening",
          abs(sl + (k + 1)) < 0.3 and abs(q2 - q1) < 0.3, f"exponent={sl:.3f} (halves {q1:.2f}, {q2:.2f})")


def main():
    print("relay Sections 2-3 independent checks; numpy", np.__version__)
    part_A()
    part_BC()
    part_D()
    part_E()
    print()
    if FAIL:
        print(f"SUMMARY: {len(FAIL)} FAILED: " + "; ".join(FAIL))
        return 1
    print("SUMMARY: all checks passed (controls behave as predicted)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
