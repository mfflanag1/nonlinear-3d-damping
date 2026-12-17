"""t06: paper/main.tex ("Invisible changes in the shape of a star") computational claims.

(1) Plummer patch constants: a^2=-3u'(0)/(2u''(0)), A0=2a^3u'(0), C=U_c+A0/a  => P(sqrt s)-u(s)=O(s^3).
(2) eta = 3a^2/(4 pi A0^4): Laplacian of P equals 4 pi eta (C-P)^5; density-of-potential formula
    B_u(y) = (6u'(s)+4su''(s))/(4pi).
(3) Torus correction exponents (h=9, m=20): every monomial eps^i R^{2n} d0^b of D has n>=3, b-n>=9,
    hence gamma = B-N-3/2 >= 15/2+10j.  Negative control h=10 breaks b-n>=9.
(4) Shifted distribution (Beta-function) normalization: velocity integral of
    K |L| (L^2-p)_+^{N-1/2} (E0-E)_+^gamma equals R^{2N} tau_+^{B}, B=gamma+N+3/2.
(5) Exterior field: W compactly supported => potential change vanishes outside => zero exterior field;
    the supplied density integrates to zero net mass at each order (int Delta W = 0) -- numeric.
(6) Period expansions (pd): P_d = P_h(1-3 beta z/(4 alpha^2)), P_c = P_h(1-beta z/(2 alpha^2)),
    and B_d > B_c > 0 for small z (beta<0).  Negative control: swapped coefficients mismatch.
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import beta as Beta

ok_all = True


def report(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


s, r, Uc, u1, u2, u3 = sp.symbols("s r U_c u1 u2 u3", real=True)
# (1)
u1v, u2v = sp.Rational(7, 5), sp.Rational(-3, 4)
a2 = -3 * u1v / (2 * u2v)
a = sp.sqrt(a2)
A0 = 2 * a ** 3 * u1v
C = Uc + A0 / a
P_s = C - A0 / sp.sqrt(s + a2)
u_s = Uc + u1v * s + u2v / 2 * s ** 2 + u3 * s ** 3
ser = sp.series(P_s - u_s, s, 0, 3).removeO()
report("(1) P(sqrt s) - u(s) = O(s^3)", sp.simplify(ser) == 0, f"series to s^2: {sp.simplify(ser)}")
bad = sp.series((Uc + 2 * (2 * u1v) ** 0 * 0 + (C - A0 / sp.sqrt(s + 2 * a2))) - u_s, s, 0, 3).removeO()
report("(1) negative control (a^2 doubled) breaks matching", sp.simplify(bad) != 0)
# (2)
A0s, as_, Cs = sp.symbols("A0 a C", positive=True)
P_r = Cs - A0s / sp.sqrt(r ** 2 + as_ ** 2)
lap = sp.diff(r ** 2 * sp.diff(P_r, r), r) / r ** 2
eta = 3 * as_ ** 2 / (4 * sp.pi * A0s ** 4)
report("(2) Delta P = 4 pi eta (C-P)^5", sp.simplify(lap - 4 * sp.pi * eta * (Cs - P_r) ** 5) == 0)
uf = sp.Function("u")
Ur = uf(r ** 2)
lapU = sp.diff(r ** 2 * sp.diff(Ur, r), r) / r ** 2
B_u = (6 * sp.Subs(sp.diff(uf(s), s), s, r ** 2).doit() + 4 * r ** 2 * sp.Subs(sp.diff(uf(s), s, 2), s, r ** 2).doit())
report("(2) density-of-potential B_u = (6u'+4su'')/(4pi)", sp.simplify(lapU - B_u) == 0)

# (3) monomial exponent bookkeeping
R, d0, p, eps, Cc, E0 = sp.symbols("R d0 p epsilon Cc E0", positive=True)


def exponents(h, m):
    y = Cc - E0 + d0 + p / (2 * R ** 2)   # y = C - P on the torus (substitution in paper)
    Pp_over_r = y ** 3            # P'/r = y^3/A0^2 (A0=1 wlog for exponents)
    gradP2 = y ** 4 - y ** 6      # |grad P|^2 = y^4/A0^2 - a^2 y^6/A0^4
    lapP = y ** 5                 # Delta P = 4 pi eta y^5
    W = R ** (2 * h) * d0 ** m
    lapW = (4 * h ** 2 * R ** (2 * h - 2) * d0 ** m
            + 4 * h * m * R ** (2 * h - 2) * d0 ** (m - 1) * (-R ** 2 * Pp_over_r + p / R ** 2)
            + m * R ** (2 * h) * d0 ** (m - 1) * (-lapP - 2 * p / R ** 4)
            + m * (m - 1) * R ** (2 * h) * d0 ** (m - 2) * (gradP2 - 2 * p * Pp_over_r / R ** 2 + p ** 2 / R ** 6))
    D = eps * lapW + (y ** 5 - (y - eps * W) ** 5)
    D = sp.expand(D)
    mons = []
    for term in sp.Add.make_args(D):
        powd = sp.degree(term, d0)
        powR = sp.Poly(term * R ** 200, R).degree() - 200  # exponent of R (may be negative)
        mons.append((powR, powd))
    nmin = min(pr / 2 for pr, _ in mons)
    bmn = min(pd - pr / 2 for pr, pd in mons)
    return nmin, bmn, len(mons)


n_min, bn_min, cnt = exponents(9, 20)
report("(3) h=9,m=20: all monomials have n>=3 and b-n>=9", n_min >= 3 and bn_min >= 9, f"min n={n_min}, min(b-n)={bn_min}, monomials={cnt}")
report("(3) gamma = (b-n)+j(m-1-h)-3/2 >= 15/2+10j", all((bn_min + j * (20 - 1 - 9) - 1.5) >= 7.5 + 10 * j for j in range(10)))
n_c, bn_c, _ = exponents(10, 20)
report("(3) negative control h=10: b-n>=9 fails", bn_c < 9, f"min(b-n)={bn_c}")

# (4) shifted distribution normalization (numerical velocity integral)
def check_shifted(N, gam, Rv=0.8, pv=0.1, tau=0.3):
    E0v = 0.0
    U = E0v - tau - pv / (2 * Rv ** 2)  # tau = E0 - U - p/(2R^2)
    K = (gam + 1) / (2 * np.pi * 2 ** (N + 0.5) * Beta(N + 0.5, gam + 2))

    # integrate over v_phi (L=R v_phi), and (v_R, v_z) analytically in polar form numerically
    def inner(vphi):
        L = Rv * vphi
        if L * L <= pv:
            return 0.0
        base = E0v - U - vphi ** 2 / 2
        if base <= 0:
            return 0.0
        f_mer = quad(lambda q: 2 * np.pi * q * (base - q * q / 2) ** gam, 0, np.sqrt(2 * base))[0]
        return K * abs(L) * (L * L - pv) ** (N - 0.5) * f_mer
    lim = np.sqrt(2 * (E0v - U))
    val = quad(inner, -lim, lim, limit=200, points=[-np.sqrt(pv) / Rv, np.sqrt(pv) / Rv])[0]
    Bexp = gam + N + 1.5
    return val, Rv ** (2 * N) * tau ** Bexp


errs = []
for N, gam in [(3, 7.5), (4, 9.0), (6, 17.5)]:
    v, target = check_shifted(N, gam)
    errs.append(abs(v / target - 1))
    print(f"   N={N} gamma={gam}: velocity integral={v:.10e} target R^2N tau^B={target:.10e}")
report("(4) Beta-function normalization of shifted distribution", max(errs) < 1e-7, f"max rel err={max(errs):.1e}")
v, target = check_shifted(3, 7.5)
report("(4) negative control: B(N+1/2,gamma+1) instead of B(N+1/2,gamma+2) mismatches",
       abs(v * Beta(3.5, 9.5) / Beta(3.5, 8.5) / target - 1) > 1e-2)

# (5) zero net mass of Delta W for a compactly supported W (axisymmetric, numeric)
Rg = np.linspace(0.0, 2.0, 801); Zg = np.linspace(-1.5, 1.5, 1201)
RR, ZZ = np.meshgrid(Rg, Zg, indexing="ij")
d0g = np.maximum(0.2 - ((RR - 1.0) ** 2 + ZZ ** 2), 0.0)
Wg = RR ** 18 * d0g ** 20
dR = Rg[1] - Rg[0]; dZ = Zg[1] - Zg[0]
WR = np.gradient(Wg, dR, axis=0); WZZ = np.gradient(np.gradient(Wg, dZ, axis=1), dZ, axis=1)
lapW = np.gradient(RR * WR, dR, axis=0) / np.where(RR > 0, RR, 1) + WZZ
mass = np.sum(lapW * RR) * dR * dZ * 2 * np.pi
scale = np.sum(np.abs(lapW) * RR) * dR * dZ * 2 * np.pi
report("(5) int Delta W dx = 0 (compact support => no monopole, zero exterior field)", abs(mass) < 1e-6 * scale, f"net/abs={mass/scale:.1e}")

# (6) period expansions
alpha, beta_ = 0.7, -0.4
P_h = 2 * np.pi / np.sqrt(2 * alpha)
u_star = lambda ss: alpha * ss + beta_ * ss ** 2  # U_c = 0
Ustar = lambda rr: u_star(rr * rr)
devd, devc = [], []
for z in (1e-3, 2e-3, 4e-3):
    ss_a = (-alpha + np.sqrt(alpha ** 2 + 4 * beta_ * z)) / (2 * beta_)
    ra = np.sqrt(ss_a)
    Pd = 4 * quad(lambda th: ra * np.cos(th) / np.sqrt(2 * (z - Ustar(ra * np.sin(th)))), 0, np.pi / 2, limit=200)[0]
    # circular: z = u(s)+s u'(s) -> 2 alpha s + 3 beta s^2 = z
    sc = (-2 * alpha + np.sqrt(4 * alpha ** 2 + 12 * beta_ * z)) / (6 * beta_)
    Pc = 2 * np.pi / np.sqrt(2 * (alpha + 2 * beta_ * sc))
    devd.append((Pd / P_h - 1) / (-3 * beta_ * z / (4 * alpha ** 2)) - 1)
    devc.append((Pc / P_h - 1) / (-beta_ * z / (2 * alpha ** 2)) - 1)
report("(6) diameter period coefficient -3 beta/(4 alpha^2)", max(abs(np.array(devd))) < 0.02, f"rel dev of coefficient {np.round(devd,4)}")
report("(6) circular period coefficient -beta/(2 alpha^2)", max(abs(np.array(devc))) < 0.02, f"rel dev {np.round(devc,4)}")
report("(6) B_d > B_c > 0 for small z (beta<0): P_d > P_c", -3 * beta_ / 4 > -beta_ / 2)
swapped = (Pd / P_h - 1) / (-beta_ * z / (2 * alpha ** 2)) - 1
report("(6) negative control: swapped coefficient mismatches", abs(swapped) > 0.3, f"rel dev {swapped:.3f}")
print("RESULT t06:", "ALL PASS" if ok_all else "SOME FAIL")
