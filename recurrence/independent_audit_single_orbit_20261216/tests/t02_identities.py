"""t02: primitive / transport identities used in folds Secs. 3-6, 11 and visits Sec. 2.

(a) folds (ric),(log): slope m=j_theta of transported level curves and log z1, z1=L_i,
    for H(i)+W(t,theta,i).  Symbolic check + negative control (drop the factor 2).
(b) folds (vir): Adot = int w1 (q d_J[f] - f q_J) = int {2 w1 int_0^q f_J + w1'(2 int_0^q f - q f)}.
    Spectral numerical check on random smooth data; negative controls.
(c) folds Sec. 11 commutator: d_i M(us) - u d_i(Ms) = -int rho'(b)(u(i+b)-u(i)) s(i+b) db,
    and -b rho'(b) is a probability density.
(d) visits (strict): D^2(r w) = -(4 pi rho + U'/r) r w for the stellar transport (symbolic).
(e) folds Lemma 4: G_d^0(x,y)=d h0*((y-x)/d) has G_xy<0 in signed coordinates p=sigma*i,
    h0(p)=sigma H(sigma p) convex for both twist signs; negative control: unsigned H with u_i<0.
(f) area element: |d(r,w)/d(theta,i)| = 1 for a Plummer+centrifugal radial chart (numerical).
"""
import numpy as np
import sympy as sp

ok_all = True


def report(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


# ---------------- (a) Riccati and log identities ----------------
t, th, i = sp.symbols("t theta i", real=True)
u = sp.Function("u")(i)
H = sp.integrate(u, i)  # H' = u
W = sp.Function("W")(t, th, i)
L = sp.Function("L")(t, th, i)
# transport: L_t + (u + W_i) L_theta - W_theta L_i = 0
Lt = -(u + sp.diff(W, i)) * sp.diff(L, th) + sp.diff(W, th) * sp.diff(L, i)
thdot = u + sp.diff(W, i)
idot = -sp.diff(W, th)


def Dt(expr):
    """material derivative using L_t from transport (expr built from L and its derivatives)."""
    e = sp.diff(expr, t) + thdot * sp.diff(expr, th) + idot * sp.diff(expr, i)
    # replace time derivatives of L (and of its derivatives) by transport
    reps = {}
    for d_th in range(3):
        for d_i in range(3):
            lhs = sp.diff(L, t, *([th] * d_th), *([i] * d_i))
            rhs = Lt
            for _ in range(d_th):
                rhs = sp.diff(rhs, th)
            for _ in range(d_i):
                rhs = sp.diff(rhs, i)
            reps[lhs] = rhs
    return e.subs(reps)


m = -sp.diff(L, th) / sp.diff(L, i)
z1 = sp.diff(L, i)
Wth, Wi = sp.diff(W, th), sp.diff(W, i)
ric_claim = -sp.diff(W, th, 2) - 2 * sp.diff(W, th, i) * m - (sp.diff(u, i) + sp.diff(W, i, 2)) * m ** 2
log_claim = sp.diff(W, th, i) + (sp.diff(u, i) + sp.diff(W, i, 2)) * m
r1 = sp.simplify(Dt(m) - ric_claim)
r2 = sp.simplify(Dt(sp.log(z1)) - log_claim)
report("(ric) D_t m", r1 == 0, f"residual={r1}")
report("(log) D_t log z1", r2 == 0, f"residual={r2}")
bad = sp.simplify(Dt(m) - (ric_claim + sp.diff(W, th, i) * m))  # factor 1 instead of 2
report("(ric) negative control (factor 2 -> 1) detected", bad != 0)

# ---------------- (b) virial identity ----------------
def virial_case(nJ, seed=12):
    rng = np.random.default_rng(seed)
    nth = 64
    thg = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    Jg = np.linspace(-1.0, 1.0, nJ)
    dJ = Jg[1] - Jg[0]
    TH, JJ = np.meshgrid(thg, Jg, indexing="ij")
    kth = np.fft.fftfreq(nth, d=1.0 / nth)
    dtheta = lambda f: np.real(np.fft.ifft(1j * kth[:, None] * np.fft.fft(f, axis=0), axis=0))
    dJf = lambda f: np.gradient(f, dJ, axis=1, edge_order=2)

    def prim(f):
        F = np.fft.fft(f, axis=0)
        k = kth[:, None]
        G = np.where(k != 0, F / (1j * np.where(k != 0, k, 1)), 0)
        return np.real(np.fft.ifft(G, axis=0))
    q = 0.0
    for kk in range(1, 5):
        a, b = rng.normal(size=2) * 0.15 / kk
        q = q + (a * np.cos(kk * TH + 0.7 * JJ * kk) + b * np.sin(kk * TH - 0.4 * JJ)) * np.exp(-JJ ** 2)
    q = q - q.mean(axis=0, keepdims=True)
    P = prim(q)
    s_ = np.clip(1 - (JJ / 0.8) ** 2, 1e-300, None)
    inside = np.abs(JJ) < 0.8
    w1 = np.where(inside, np.exp(-1.0 / s_), 0.0)
    w1p = np.where(inside, w1 * (-1.0 / s_ ** 2) * (2 * JJ / 0.64), 0.0)  # analytic derivative
    cW = rng.normal(size=4)

    def f_of(z, J, thv):
        Hf = lambda x: 0.5 * x ** 2 + 0.3 * x ** 3
        Wf = lambda x: 0.2 * (cW[0] * np.sin(thv + x) + cW[1] * np.cos(2 * thv) * x ** 2
                              + cW[2] * np.sin(thv) * np.cos(3 * x) + cW[3] * x * np.cos(thv))
        return Hf(J + z) - Hf(J) + Wf(J + z)
    fJ_of = lambda z, J, thv, h=1e-5: (f_of(z, J + h, thv) - f_of(z, J - h, thv)) / (2 * h)
    fq = f_of(q, JJ, TH)
    q_t = -dtheta(fq)
    P_t = -fq + fq.mean(axis=0, keepdims=True)
    meas = dJ * (2 * np.pi / nth)
    A_direct = np.sum(w1 * (P_t * dJf(q) + P * dJf(q_t))) * meas
    A_1 = np.sum(w1 * (q * dJf(fq) - fq * dJf(q))) * meas
    gl_x, gl_w = np.polynomial.legendre.leggauss(40)
    zz = 0.5 * (gl_x[None, None, :] + 1) * q[..., None]
    wz = 0.5 * gl_w[None, None, :] * q[..., None]
    int_fJ = np.sum(wz * fJ_of(zz, JJ[..., None], TH[..., None]), axis=-1)
    int_f = np.sum(wz * f_of(zz, JJ[..., None], TH[..., None]), axis=-1)
    A_2 = np.sum(2 * w1 * int_fJ + w1p * (2 * int_f - q * fq)) * meas
    bad1 = np.sum(2 * w1 * int_fJ) * meas
    bad2 = np.sum(w1 * int_fJ + w1p * (2 * int_f - q * fq)) * meas
    return A_direct, A_1, A_2, bad1, bad2


res = {n: virial_case(n) for n in (400, 1600)}
for n, (Ad, A1, A2, b1, b2) in res.items():
    print(f"   nJ={n}: direct={Ad:.10f} first={A1:.10f} second={A2:.10f}")
e400 = abs(res[400][1] - res[400][2]); e1600 = abs(res[1600][1] - res[1600][2])
Ad, A1, A2, bad1, bad2 = res[1600]
scale = abs(Ad)
report("(vir) first equality", abs(Ad - A1) < 1e-6 * scale, f"rel={abs(Ad-A1)/scale:.1e}")
report("(vir) second equality (discretization error converges ~dJ^2)", e1600 < 1e-5 * scale and e400 / max(e1600, 1e-300) > 8,
       f"err(400)={e400:.2e} err(1600)={e1600:.2e} ratio={e400/max(e1600,1e-300):.1f}")
report("(vir) negative controls (drop w1' term / factor 2) detected",
       abs(bad1 - A1) > 1e-3 * scale and abs(bad2 - A1) > 1e-3 * scale, f"drop-w1'={bad1:.6f} half={bad2:.6f}")

# ---------------- (c) commutator bracket ----------------
d = 0.05
bq, bw = np.polynomial.legendre.leggauss(200)
bb = d * bq
bwt = d * bw
rho = lambda b: np.where(np.abs(b) < d, np.exp(-1.0 / np.maximum(1 - (b / d) ** 2, 1e-300)), 0.0)
Z = np.sum(bwt * rho(bb))
rho_n = lambda b: rho(b) / Z
rhop = lambda b: np.where(np.abs(b) < d, rho_n(b) * (-2 * b / d ** 2) / np.maximum(1 - (b / d) ** 2, 1e-300) ** 2, 0.0)
uf = lambda x: 1.0 + 0.8 * x + 0.3 * np.sin(3 * x)
sf = lambda x: np.cos(2 * x) + 0.2 * x ** 2
x0 = np.linspace(-0.5, 0.5, 11)
M = lambda f, x: np.sum(bwt * rho_n(bb) * f(x + bb))
dx = 1e-5
lhs = np.array([(M(lambda y: uf(y) * sf(y), x + dx) - M(lambda y: uf(y) * sf(y), x - dx)) / (2 * dx)
                - uf(x) * (M(sf, x + dx) - M(sf, x - dx)) / (2 * dx) for x in x0])
rhs = np.array([-np.sum(bwt * rhop(bb) * (uf(x + bb) - uf(x)) * sf(x + bb)) for x in x0])
Nmass = np.sum(bwt * (-bb * rhop(bb)))
Nneg = np.min(-bb * rhop(bb))
report("(commutator) bracket identity", np.max(np.abs(lhs - rhs)) < 1e-6, f"max err={np.max(np.abs(lhs-rhs)):.2e}")
report("(commutator) -b rho' is a probability density", abs(Nmass - 1) < 1e-8 and Nneg >= -1e-14, f"mass={Nmass:.10f} min={Nneg:.1e}")
aNs = np.array([np.sum(bwt * (-bb * rhop(bb)) * 0.8 * sf(x + bb)) for x in x0])  # u_i ~ 0.8+0.9cos
dev = np.max(np.abs(rhs - np.array([np.sum(bwt * (-bb * rhop(bb)) * (0.8 + 0.9 * np.cos(3 * x)) * sf(x + bb)) for x in x0])))
report("(commutator) first bracket = a N s + O(d)", dev < 3 * d, f"dev={dev:.2e} d={d}")

# ---------------- (d) D^2(rw) ----------------
x1, x2, x3, v1, v2, v3 = sp.symbols("x1 x2 x3 v1 v2 v3", real=True)
rr = sp.symbols("r", positive=True)
test_U = lambda s_: sp.exp(-s_ ** 2) * s_ ** 3 + sp.sin(s_) + s_ ** 2  # arbitrary smooth radial potential
X = [x1, x2, x3]; Vv = [v1, v2, v3]
R = sp.sqrt(x1 ** 2 + x2 ** 2 + x3 ** 2)
Ux = test_U(R)
Fst = [-sp.diff(Ux, xx) for xx in X]
D = lambda e: sum(Vv[k] * sp.diff(e, X[k]) + Fst[k] * sp.diff(e, Vv[k]) for k in range(3))
rw = sum(X[k] * Vv[k] for k in range(3))
Ur = test_U(rr)
lap = sp.diff(Ur, rr, 2) + 2 * sp.diff(Ur, rr) / rr  # = 4 pi rho by Poisson
pt = {x1: sp.Rational(3, 7), x2: sp.Rational(-2, 5), x3: sp.Rational(5, 9), v1: sp.Rational(1, 3), v2: sp.Rational(2, 7), v3: sp.Rational(-3, 4)}
Rv = R.subs(pt)
e1 = D(D(rw)).subs(pt)
e2 = (-(lap + sp.diff(Ur, rr) / rr) * rw).subs(rr, Rv).subs(pt)
e3 = (-(lap) * rw).subs(rr, Rv).subs(pt)
d12 = abs(sp.N(e1 - e2, 40)); d13 = abs(sp.N(e1 - e3, 40))
report("(visits strict) D^2(rw) = -(4 pi rho + U'/r) rw", d12 < 1e-30, f"diff={sp.N(d12, 3)}")
report("(visits strict) negative control (drop U'/r) detected", d13 > 1e-6, f"diff={sp.N(d13, 3)}")

# ---------------- (e) signed mixed derivative ----------------
for sig, Hs in [(1, lambda x: x + 0.5 * x ** 2), (-1, lambda x: x - 0.5 * x ** 2)]:
    p = sp.symbols("p", real=True)
    ii = sp.symbols("ii", real=True)
    Hexpr = Hs(ii)
    h0 = sig * Hexpr.subs(ii, sig * p)
    h0pp = sp.diff(h0, p, 2)
    # Legendre transform numerically: h0*(v) = sup_p (pv - h0(p)); second derivative = 1/h0''
    convex = all(float(h0pp.subs(p, pv)) > 0 for pv in np.linspace(-0.4, 0.4, 9))
    Gxy = -1.0 / float(h0pp.subs(p, 0.1))  # G_xy = -(h0*)''/d with d=1, (h0*)''=1/h0''
    report(f"(G_xy<0) twist sign {sig:+d}: h0 convex, G_xy={Gxy:.3f}", convex and Gxy < 0)
    if sig == -1:
        Hunsigned_pp = float(sp.diff(Hexpr, ii, 2).subs(ii, 0.1))
        report("(G_xy) negative control: unsigned concave H would give G_xy>0", -1.0 / Hunsigned_pp > 0)

# ---------------- (f) area element of the radial chart ----------------
from scipy.optimize import brentq
ELL = 0.3
Vp = lambda r: -1.0 / np.sqrt(1.0 + r * r) + ELL / (2.0 * r * r)
dVp = lambda r: r / (1.0 + r * r) ** 1.5 - ELL / r ** 3
rmin = brentq(dVp, 0.05, 5.0)
glx, glw = np.polynomial.legendre.leggauss(160)


def turns(E):
    return (brentq(lambda r: Vp(r) - E, 1e-3, rmin, xtol=1e-15, rtol=1e-15),
            brentq(lambda r: Vp(r) - E, rmin, 50.0, xtol=1e-15, rtol=1e-15))


def chart_point(i_target, theta):
    """(r,w) for given action and angle: solve energy from action, then time from pericentre."""
    def act(E):
        a, b = turns(E); m, h = 0.5 * (a + b), 0.5 * (b - a)
        ph = 0.5 * np.pi * (glx + 1); wq = 0.5 * np.pi * glw
        rrr = m - h * np.cos(ph)
        Eref = np.where(ph < 0.5 * np.pi, Vp(a), Vp(b))
        kin = np.sqrt(np.maximum(2 * (Eref - Vp(rrr)), 1e-300))
        return np.sum(wq * kin * h * np.sin(ph)) / np.pi, 2 * np.sum(wq * h * np.sin(ph) / kin), (a, b, m, h)
    E = brentq(lambda E: act(E)[0] - i_target, Vp(rmin) + 1e-9, Vp(rmin) + 0.3, xtol=1e-15)
    _, T, (a, b, m, h) = act(E)
    tt = (theta % (2 * np.pi)) / (2 * np.pi) * T
    # integrate the radial orbit from pericentre (r=a, w=0) for time tt (angle grows linearly in time)
    from scipy.integrate import solve_ivp
    sol = solve_ivp(lambda _t, y: [y[1], -dVp(y[0])], (0.0, tt), [a, 0.0], method="DOP853",
                    rtol=1e-13, atol=1e-14)
    r, w = sol.y[0, -1], sol.y[1, -1]
    return r, w


hh = 1e-5
for (i0, th0) in [(0.05, 1.0), (0.09, 2.5), (0.12, 4.0)]:
    rp, wp = chart_point(i0 + hh, th0); rm, wm = chart_point(i0 - hh, th0)
    ra, wa = chart_point(i0, th0 + hh); rb, wb = chart_point(i0, th0 - hh)
    Jac = ((ra - rb) * (wp - wm) - (wa - wb) * (rp - rm)) / (4 * hh * hh)
    report(f"(area) d(r,w)/d(theta,i) at i={i0}, theta={th0}", abs(Jac - 1) < 1e-4, f"det={Jac:.7f}")

print("RESULT t02:", "ALL PASS" if ok_all else "SOME FAIL")
