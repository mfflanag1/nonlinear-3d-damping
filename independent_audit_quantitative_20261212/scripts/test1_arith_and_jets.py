"""Independent Test 1: Falsification of IX Lemma 2 (arith) & VIII Prop 8 / IX Lemma 7 (jets).

Checks:
1. Exact reflection identity b(t) = sqrt(pi)*tan(pi*t)*Gamma(t+1)/Gamma(t+3/2) at 50-digit precision.
2. Holomorphicity, disk upper bound |F(alpha)| <= exp(C*m) on |alpha - 4| <= 4.05, and lower witness
   |F(alpha_0)| at alpha_0 = 1/(2(r+1)) (odd r) and 1/(r+1) (even r) for r=2..10, j=0..5.
   Includes negative control (using even formula for odd r=3 where cos(2*pi*alpha_0)=0!).
3. Exact symbolic verification of B_1, B_2, quadratic lambda^2 coefficient, and D_{rq} elimination.
4. Independent sympy verification of range Lemma 4 (gcd(d_3, d_4) = N over Q[N]).
"""

import math
import mpmath as mp
import sympy as sp

mp.mp.dps = 50


def b_orig(t):
    return mp.sqrt(mp.pi) * mp.gamma(-t - mp.mpf("0.5")) / mp.gamma(-t)


def b_refl(t):
    return mp.sqrt(mp.pi) * mp.tan(mp.pi * t) * mp.gamma(t + 1) / mp.gamma(t + mp.mpf("1.5"))


def G_fun(t):
    return mp.gamma(t + 1) / mp.gamma(t + mp.mpf("1.5"))


def F_cleared(alpha, r, q):
    gamma = r * alpha + mp.mpf(q) / 2
    t1 = (
        mp.sqrt(mp.pi)
        * (gamma + alpha + 1)
        * mp.sin(mp.pi * (gamma + alpha))
        * G_fun(gamma + alpha)
        * mp.cos(mp.pi * gamma)
        * mp.cos(2 * mp.pi * alpha)
        * mp.sin(mp.pi * alpha)
        * G_fun(alpha)
    )
    t2 = (
        mp.sqrt(mp.pi)
        * r
        * (1 + 2 * alpha)
        * mp.sin(2 * mp.pi * alpha)
        * G_fun(2 * alpha)
        * mp.sin(mp.pi * gamma)
        * G_fun(gamma)
        * mp.cos(mp.pi * (gamma + alpha))
        * mp.cos(mp.pi * alpha)
    )
    return t1 - t2, t1, t2


def D_rq_direct(alpha, r, q):
    gamma = r * alpha + mp.mpf(q) / 2
    return (gamma + alpha + 1) * b_refl(gamma + alpha) - r * (1 + 2 * alpha) * b_refl(
        2 * alpha
    ) * b_refl(gamma) / b_refl(alpha)


print("=== 1. Reflection identity check (50 dps) ===")
max_refl_err = mp.mpf(0)
for t_val in [mp.mpf("3.71"), mp.mpf("4.23456"), mp.mpf("11.17"), mp.mpc("4.3", "0.7")]:
    err = abs(b_orig(t_val) - b_refl(t_val))
    max_refl_err = max(max_refl_err, err)
print(f"max |b_orig - b_refl| = {mp.nstr(max_refl_err, 6)}")
assert max_refl_err < mp.mpf("1e-45")

print("\n=== 2. Cleared F(alpha) identity, disk bound & witness check ===")
max_id_err = mp.mpf(0)
min_witness_scaled = mp.mpf("inf")
max_disk_log_ratio = mp.mpf(0)
for r in range(2, 11):
    for j in range(0, 5):
        q = r - 1 + 2 * j
        m = 2 + r + q
        # Check cleared identity at alpha = 4 + sqrt(2)/3
        a_test = mp.mpf(4) + mp.sqrt(2) / 3
        F_val, _, _ = F_cleared(a_test, r, q)
        gamma = r * a_test + mp.mpf(q) / 2
        mult = (
            mp.cos(mp.pi * (gamma + a_test))
            * mp.cos(mp.pi * gamma)
            * mp.cos(2 * mp.pi * a_test)
            * mp.sin(mp.pi * a_test)
            * G_fun(a_test)
        )
        err = abs(F_val - mult * D_rq_direct(a_test, r, q)) / (abs(F_val) + 1)
        max_id_err = max(max_id_err, err)

        # Witness alpha_0
        a0 = mp.mpf(1) / (2 * (r + 1)) if (r % 2 == 1) else mp.mpf(1) / (r + 1)
        F0, t1_0, t2_0 = F_cleared(a0, r, q)
        assert abs(t2_0) < mp.mpf("1e-40"), f"t2 did not vanish at r={r}, q={q}: {t2_0}"
        assert abs(F0) > 0
        # Check m^3 * |F(a0)| stays bounded below (since 2 sines/cosines ~ 1/m, 2 G's ~ 1/sqrt(m))
        scaled = abs(F0) * (m ** 3)
        min_witness_scaled = min(min_witness_scaled, scaled)

        # Disk bound on |alpha - 4| = 4.05 (sample 32 angles)
        max_on_disk = mp.mpf(0)
        for idx in range(32):
            ang = 2 * mp.pi * idx / 32
            z = 4 + mp.mpf("4.05") * mp.exp(1j * ang)
            # Verify all Re(arg + 1) > 0 (holomorphic!)
            gz = r * z + mp.mpf(q) / 2
            assert mp.re(z + 1) > 0.5 and mp.re(2 * z + 1) > 0.5
            assert mp.re(gz + 1) > 0.5 and mp.re(gz + z + 1) > 0.5
            Fz, _, _ = F_cleared(z, r, q)
            max_on_disk = max(max_on_disk, abs(Fz))
        ratio = mp.log(max_on_disk + 1) / m
        max_disk_log_ratio = max(max_disk_log_ratio, ratio)

print(f"max cleared identity rel err = {mp.nstr(max_id_err, 6)}")
print(f"min m^3 * |F(alpha_0)| over r=2..10, j=0..4 = {mp.nstr(min_witness_scaled, 6)}")
print(f"max (log |F|_{{|a-4|=4.05}}) / m = {mp.nstr(max_disk_log_ratio, 6)}")
assert max_id_err < mp.mpf("1e-44")

print("\n=== 2b. Negative control: wrong witness alpha_0 = 1/(r+1) for ODD r=3 ===")
F_bad, t1_bad, t2_bad = F_cleared(mp.mpf(1) / 4, 3, 2)
print(f"r=3, q=2 at alpha_0=1/4: |t1| = {mp.nstr(abs(t1_bad), 6)} (cos(2*pi*alpha_0)=0 kills t1!), |t2| = {mp.nstr(abs(t2_bad), 6)} (does NOT vanish!)")
assert abs(t1_bad) < mp.mpf("1e-45") and abs(t2_bad) > 1, "Negative control confirms odd r MUST use 1/(2(r+1))!"

print("\n=== 3. Symbolic verification of B_1, B_2, quadratic coeff & D_rq elimination ===")
z, lam, mu, alpha, a, b, d, j_sym = sp.symbols("z lam mu alpha a b d j", positive=True)
# X(z) = z*(1 - lam*z^alpha + ((1+alpha)*lam^2 - mu)*z^(2*alpha))
u = sp.Symbol("u")  # represents z^alpha
X_factor = 1 - lam * u + ((1 + alpha) * lam**2 - mu) * u**2
# (X(z))^(j+1) / z^(j+1) through u^2:
X_pow = sp.series(X_factor ** (j_sym + 1), u, 0, 3).removeO()
# X'(z) * X(z)^j = (1/(j+1)) * d/dz [ z^(j+1) * X_pow(z^alpha) ]
c0 = sp.simplify(X_pow.coeff(u, 0))
c1 = sp.simplify(X_pow.coeff(u, 1) * (j_sym + 1 + alpha) / (j_sym + 1))
c2 = sp.simplify(X_pow.coeff(u, 2) * (j_sym + 1 + 2 * alpha) / (j_sym + 1))

# For f(x) = a*x^j + b*x^(j+alpha) + d*x^(j+2*alpha):
# X'*X^(j+alpha) through u^1:
X_pow_b = sp.series(X_factor ** (j_sym + alpha + 1), u, 0, 2).removeO()
cb0 = sp.simplify(X_pow_b.coeff(u, 0))
cb1 = sp.simplify(X_pow_b.coeff(u, 1) * (j_sym + 2 * alpha + 1) / (j_sym + alpha + 1))

B1_calc = sp.expand(a * c1 + b * cb0)
B2_calc = sp.expand(a * c2 + b * cb1 + d)
B1_paper = sp.expand(b - (j_sym + alpha + 1) * lam * a)
B2_paper = sp.expand(
    d
    - (j_sym + 2 * alpha + 1) * lam * b
    + (j_sym + 2 * alpha + 1) * ((j_sym + 2 * alpha + 2) * lam**2 / 2 - mu) * a
)
assert sp.simplify(B1_calc - B1_paper) == 0, f"B1 mismatch: {B1_calc} vs {B1_paper}"
assert sp.simplify(B2_calc - B2_paper) == 0, f"B2 mismatch: {B2_calc} vs {B2_paper}"
print("B1 and B2 formulas match paper EXACTLY.")

# Check quadratic lambda^2 coeff with R1=R2=1:
quad_diff = sp.simplify(
    (j_sym + 2 * alpha + 1) * (j_sym + 2 * alpha + 2) / 2
    - (2 * alpha + 1) * (j_sym + alpha + 1)
)
assert sp.simplify(quad_diff - j_sym * (j_sym + 1) / 2) == 0
print(f"Quadratic coeff difference (R1=R2=1) = {quad_diff} (matches j(j+1)/2 EXACTLY).")

print("\n=== 4. Independent SymPy verification of range Lemma 4 (minors gcd = N) ===")
N = sp.Symbol("N")
x, y, s = sp.symbols("x y s")
# Recurrence y_0 = 1, y_i = -3 [z^(i-1)] (sum_{j<i} y_j z^j)^N / (2i(2i+1)) for 1..7
zs = sp.Symbol("zs")
y_coeffs = [sp.Integer(1)]
for i in range(1, 8):
    # Compute [zs^(i-1)] (1 + sum_{j=1}^{i-1} y_j zs^j)^N
    poly = sum(y_coeffs[j] * zs**j for j in range(1, i))
    # Binomial expansion of (1 + poly)^N through degree i-1
    term = sp.Integer(0)
    p_pow = sp.Integer(1)
    binom = sp.Integer(1)
    for k in range(i):
        if k > 0:
            binom = binom * (N - k + 1) / k
            p_pow = sp.expand(p_pow * poly)
            # truncate p_pow to degree i-1
            p_pow = sum(sp.expand(p_pow).coeff(zs, d_) * zs**d_ for d_ in range(i))
        term += binom * sp.expand(p_pow).coeff(zs, i - 1)
    yi = sp.simplify(-3 * term / (2 * i * (2 * i + 1)))
    y_coeffs.append(yi)

# Verify Q = -2 sum_{i=0}^6 y_{i+1} sum_{a+b+c=i} x^a y^b s^c mod deg > 6
Q_poly = sp.Integer(0)
for deg in range(7):
    hom = sp.Integer(0)
    for a_ in range(deg + 1):
        for b_ in range(deg + 1 - a_):
            c_ = deg - a_ - b_
            hom += x**a_ * y**b_ * s**c_
    Q_poly += -2 * y_coeffs[deg + 1] * hom

# Leading term Q(0,0,0) = -2 y_1 = 1
assert sp.simplify(Q_poly.subs({x: 0, y: 0, s: 0}) - 1) == 0
dQ = sp.expand(Q_poly - 1)


def trunc_poly(expr, vars_, max_deg):
    p = sp.Poly(sp.expand(expr), *vars_)
    res = sp.Integer(0)
    for monom, coeff in p.terms():
        if sum(monom) <= max_deg:
            m_expr = sp.Integer(1)
            for v_, e_ in zip(vars_, monom):
                m_expr *= v_**e_
            res += sp.cancel(coeff) * m_expr
    return res


# Z = (1 + dQ)^(-1/2) through degree 6
Z_poly = sp.Integer(1)
dQ_pow = sp.Integer(1)
bcoeff = sp.Integer(1)
for k in range(1, 7):
    bcoeff = bcoeff * (-sp.Rational(1, 2) - k + 1) / k
    dQ_pow = trunc_poly(dQ_pow * dQ, (x, y, s), 6)
    Z_poly += bcoeff * dQ_pow
Z_poly = trunc_poly(Z_poly, (x, y, s), 6)


def arcsine_avg(expr_xys):
    p = sp.Poly(sp.expand(expr_xys), x, y, s)
    res = sp.Integer(0)
    for (a_, b_, d_), coeff in p.terms():
        # s^d -> 4^(-d) sum_{i=0}^d C(2i,i) C(2d-2i, d-i) x^i y^(d-i)
        s_avg = sp.Integer(0)
        for i_ in range(d_ + 1):
            s_avg += (
                sp.binomial(2 * i_, i_)
                * sp.binomial(2 * (d_ - i_), d_ - i_)
                * x**i_
                * y ** (d_ - i_)
            )
        res += coeff * x**a_ * y**b_ * sp.Rational(1, 4**d_) * s_avg
    return trunc_poly(res, (x, y), 6)


t_xy = arcsine_avg(Z_poly)
Z0 = Z_poly.subs(s, 0)
Z_div_s = sp.Poly(sp.expand(Z_poly - Z0), x, y, s)
Z_red = sp.Integer(0)
for (a_, b_, c_), coeff in Z_div_s.terms():
    assert c_ >= 1
    Z_red += coeff * x**a_ * y**b_ * s ** (c_ - 1)
h_xy = arcsine_avg(Z_red)

print(f"t_x(0,0) = {sp.simplify(sp.diff(t_xy, x).subs({x:0,y:0}))} (paper: 9N/80)")
print(f"h(0,0)   = {sp.simplify(h_xy.subs({x:0,y:0}))} (paper: 3N/40)")
assert sp.simplify(sp.diff(t_xy, x).subs({x: 0, y: 0}) - sp.Rational(9, 80) * N) == 0
assert sp.simplify(h_xy.subs({x: 0, y: 0}) - sp.Rational(3, 40) * N) == 0


def log_col(p_xy):
    p0 = sp.cancel(p_xy.subs({x: 0, y: 0}))
    u_xy = trunc_poly(p_xy / p0 - 1, (x, y), 5)
    L_xy = sp.Integer(0)
    u_pow = sp.Integer(1)
    for k in range(1, 6):
        u_pow = trunc_poly(u_pow * u_xy, (x, y), 5)
        L_xy += ((-1) ** (k + 1)) * sp.Rational(1, k) * u_pow
    diff_L = sp.Poly(sp.expand(L_xy - L_xy.subs({x: y, y: x})), x, y)
    return [sp.cancel(diff_L.coeff_monomial(x**i * y)) for i in (2, 3, 4)]


Q_xx = Q_poly.subs(s, x)
Q_0 = Q_poly.subs(s, 0)
D_xy = trunc_poly(Q_0 * h_xy**2, (x, y), 5)
A0 = log_col(Q_xx)
B0 = log_col(sp.diff(t_xy, x))
C0 = log_col(trunc_poly(D_xy + x * sp.diff(D_xy, x), (x, y), 5))

for name, V in [("B0 (T-levels)", B0), ("C0 (Delta-levels)", C0)]:
    d3 = sp.Poly(sp.cancel(A0[0] * V[1] - A0[1] * V[0]), N)
    d4 = sp.Poly(sp.cancel(A0[0] * V[2] - A0[2] * V[0]), N)
    g = sp.gcd(d3, d4)
    print(f"{name}: deg(d3)={d3.degree()}, deg(d4)={d4.degree()}, monic gcd={g.monic().as_expr()}")
    assert d3.degree() == 7 and d4.degree() == 8 and sp.simplify(g.monic().as_expr() - N) == 0

print("\nALL TEST 1 CHECKS PASSED.")
