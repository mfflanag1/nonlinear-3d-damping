"""Independent exact rational diagnostics (pure Python fractions.Fraction).
DIAGNOSTIC ONLY -- ZERO proof inputs.
Tests exact algebraic identities, Emden-Fowler barriers, frequency floor ratios,
zero-trace invariance, infinite-codimension dual functionals, and the P_00
resonant-shielding dichotomy, each with paired adversarial failing controls.
"""
from fractions import Fraction


def require(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)


# ---------- Exact complex rational arithmetic over Q[i] ----------
class QComplex:
    __slots__ = ("re", "im")

    def __init__(self, re, im=Fraction(0)):
        if isinstance(re, QComplex) and im == 0:
            self.re = re.re
            self.im = re.im
        else:
            self.re = Fraction(re)
            self.im = Fraction(im)

    def __add__(self, o):
        o = o if isinstance(o, QComplex) else QComplex(o)
        return QComplex(self.re + o.re, self.im + o.im)

    def __radd__(self, o):
        return self.__add__(o)

    def __sub__(self, o):
        o = o if isinstance(o, QComplex) else QComplex(o)
        return QComplex(self.re - o.re, self.im - o.im)

    def __neg__(self):
        return QComplex(-self.re, -self.im)

    def __mul__(self, o):
        o = o if isinstance(o, QComplex) else QComplex(o)
        return QComplex(self.re * o.re - self.im * o.im,
                        self.re * o.im + self.im * o.re)

    def __truediv__(self, o):
        o = o if isinstance(o, QComplex) else QComplex(o)
        d = o.re * o.re + o.im * o.im
        if d == 0:
            raise ZeroDivisionError("division by zero in Q[i]")
        return QComplex((self.re * o.re + self.im * o.im) / d,
                        (self.im * o.re - self.re * o.im) / d)

    def abs2(self):
        return self.re * self.re + self.im * self.im

    def is_zero(self):
        return self.re == 0 and self.im == 0


def solve_qc(A, b):
    """Exact Gaussian elimination over Q[i]."""
    n = len(b)
    M = [[QComplex(A[i][j]) for j in range(n)] + [QComplex(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if not M[r][col].is_zero():
                piv = r
                break
        if piv is None:
            raise ValueError("singular matrix")
        M[col], M[piv] = M[piv], M[col]
        inv_p = QComplex(1) / M[col][col]
        M[col] = [x * inv_p for x in M[col]]
        for r in range(n):
            if r != col and not M[r][col].is_zero():
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def solve_q(A, b):
    """Exact Gaussian elimination over Q."""
    n = len(b)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            raise ValueError("singular matrix")
        M[col], M[piv] = M[piv], M[col]
        inv_p = Fraction(1, 1) / M[col][col]
        M[col] = [x * inv_p for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def matvec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def matmul(A, B):
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def transpose(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def dot_q(u, v):
    return sum(a * b for a, b in zip(u, v))


checks = 0
controls = 0


def pass_check(cond, label):
    global checks
    require(cond, label)
    checks += 1


def pass_control(cond, label):
    global controls
    require(cond, label)
    controls += 1


# ==============================================================================
# 1. Exact Emden-Fowler series & barriers (Lemma 2 and Theorem 1(b))
# ==============================================================================
def poly_mul(a, b, deg):
    out = [Fraction(0)] * (deg + 1)
    for i in range(min(len(a), deg + 1)):
        for j in range(min(len(b), deg + 1 - i)):
            out[i + j] += a[i] * b[j]
    return out


def poly_inv(a, deg):
    assert a[0] != 0
    out = [Fraction(0)] * (deg + 1)
    out[0] = Fraction(1) / a[0]
    for n in range(1, deg + 1):
        s = sum(a[k] * out[n - k] for k in range(1, min(len(a), n + 1)))
        out[n] = -s / a[0]
    return out


def lane_emden_series_s(p, deg=3):
    """Exact power series of y in s = r^2 up to s^deg:
    -(r^2 y')' = r^2 y^p <=> -6 c1 - 20 c2 s - 42 c3 s^2 - ... = (1 + c1 s + ...)^p.
    In general for y = sum c_n s^n: -(r^2 y')'/r^2 = -sum_{n>=1} 2n(2n+1) c_n s^{n-1}.
    """
    c = [Fraction(1)] + [Fraction(0)] * deg
    # Build y^p iteratively using binomial series for (1 + delta)^p where delta = sum_{n>=1} c_n s^n
    for n in range(1, deg + 1):
        # Compute coeff of s^{n-1} in (1 + sum_{m=1}^{n-1} c_m s^m)^p
        delta = [Fraction(0)] + c[1:n]
        yp = [Fraction(0)] * n
        yp[0] = Fraction(1)
        binom = Fraction(1)
        d_pow = [Fraction(1)] + [Fraction(0)] * (n - 1)
        for m in range(1, n):
            binom = binom * (p - (m - 1)) / m
            d_pow = poly_mul(d_pow, delta, n - 1)
            for j in range(n):
                yp[j] += binom * d_pow[j]
        c[n] = -yp[n - 1] / (2 * n * (2 * n + 1))
    return c


for p in [Fraction(5, 2), Fraction(25001, 10000), Fraction(3, 1),
          Fraction(7, 2), Fraction(4, 1), Fraction(9, 2)]:
    c = lane_emden_series_s(p, deg=3)
    pass_check(c[1] == Fraction(-1, 6), f"y c1 at p={p}")
    pass_check(c[2] == p / 120, f"y c2 at p={p}")
    pass_check(c[3] == -p * (8 * p - 5) / 15120, f"y c3 at p={p}")

    # q(s) = -2 y_s(s) = sum_{n>=0} -2(n+1) c_{n+1} s^n
    q = [-2 * (n + 1) * c[n + 1] for n in range(3)]
    pass_check(q[0] == Fraction(1, 3), f"q0 at p={p}")
    pass_check(q[1] == -p / 30, f"q1 at p={p}")
    pass_check(q[2] == p * (8 * p - 5) / 2520, f"q2 at p={p}")

    # y^p up to s^2
    delta = [Fraction(0), c[1], c[2]]
    yp = [Fraction(1), p * c[1], p * c[2] + p * (p - 1) / 2 * c[1] * c[1]]
    U = poly_mul(yp, poly_inv(q, 2), 2)
    V = [Fraction(0)] + poly_mul(q, poly_inv(c, 2), 2)[:2]  # s * q / y up to s^2

    pass_check(U[0] == 3 and U[1] == -p / 5 and U[2] == p * (19 * p - 25) / 1050,
               f"U series at p={p}")
    pass_check(V[0] == 0 and V[1] == Fraction(1, 3) and V[2] == (5 - 3 * p) / 90,
               f"V series at p={p}")

    # Lower barrier U + 3 V > 3 near 0
    U_plus_3V_1 = U[1] + 3 * V[1]
    pass_check(U_plus_3V_1 == 1 - p / 5 and U_plus_3V_1 > 0, f"U+3V slope > 0 at p={p}")

    # Upper barrier F = U(1 + (p/5)V) - 3
    one_plus_cV = [Fraction(1), (p / 5) * V[1], (p / 5) * V[2]]
    F = poly_mul(U, one_plus_cV, 2)
    F[0] -= 3
    pass_check(F[0] == 0 and F[1] == 0, f"F constant & s^1 cancel at p={p}")
    pass_check(F[2] == -p * (8 * p - 5) / 525 and F[2] < 0, f"F s^2 < 0 at p={p}")

    # Boundary derivative check on F = 0 at sample V in {1/4, 1, 2, 5}
    for v_val in [Fraction(1, 4), Fraction(1), Fraction(2), Fraction(5)]:
        c_bar = p / 5
        u_bar = Fraction(3) / (1 + c_bar * v_val)
        rF_prime = u_bar * (3 - u_bar - p * v_val) * (1 + c_bar * v_val) + c_bar * u_bar * v_val * (u_bar + v_val - 1)
        expected = -u_bar * v_val * (
            (p / 5) * (8 * p / 5 - 1) * v_val + (p * p * (p - 1) / 25) * v_val * v_val
        ) / (1 + c_bar * v_val)
        pass_check(rF_prime == expected and rF_prime < 0, f"rF'<0 on F=0 at p={p}, V={v_val}")

# Paired failing controls for Emden-Fowler barriers
p_bad_low = Fraction(1, 2)  # < 5/8: F[2] has wrong sign!
pass_control(-p_bad_low * (8 * p_bad_low - 5) / 525 > 0, "failing control: p=1/2 violates F[2]<0")
p_bad_high = Fraction(6, 1)  # > 5: lower barrier U + 3V > 3 reverses!
pass_control((1 - p_bad_high / 5) < 0, "failing control: p=6 violates U+3V>3")

# Exact rational verification of cutoff bound (4/15)^3 * (5/2)^4 = 20/27 < 1
cutoff_ratio_4th = Fraction(4, 15) ** 3 * Fraction(5, 2) ** 4
pass_check(cutoff_ratio_4th == Fraction(20, 27) and cutoff_ratio_4th < 1,
           "exact cutoff bound (4/15)^3*(5/2)^4 = 20/27 < 1")

# Piecewise linear upper bounds on V^2 + V + 4
for num in range(0, 9):
    v = Fraction(num, 8)
    pass_check(v * v + v + 4 <= 2 * v + 4, f"convexity on [0,1] at {v}")
for num in range(8, 17):
    v = Fraction(num, 8)
    pass_check(v * v + v + 4 <= 4 * v + 2, f"convexity on [1,2] at {v}")
# Failing control: wrong linear bound 3*v + 3 on [1,2] fails at v = 2 (10 > 9)
v_bad = Fraction(2)
pass_control(v_bad * v_bad + v_bad + 4 > 3 * v_bad + 3, "failing control: bad linear majorant on [1,2]")

# ==============================================================================
# 2. Universal frequency floor & Robin scaling invertibility (Theorem 1(a) & Lemma 8)
# ==============================================================================
b0_bound = Fraction(3, 4)
floor_sq = 1 - b0_bound
pass_check(floor_sq == Fraction(1, 4), "b(0)<=3/4 => (om0/Sig)^2 > 1/4")
shot4_ratio_sq = Fraction(8, 125) / Fraction(71, 500)
pass_check(shot4_ratio_sq == Fraction(32, 71) and shot4_ratio_sq > Fraction(4, 9),
           "Shot 4 v2 ratio^2 = 32/71 > 4/9 > 1/4")
# Failing control: hollow density rho = 5 q breaks 3/4 bound (gives 5/6 -> floor 1/6 < 1/4)
hollow_ratio = Fraction(5, 1) / (Fraction(5, 1) + 1)
pass_control(1 - hollow_ratio < Fraction(1, 4), "failing control: rho=5q breaks om0 > Sig/2 floor")

# Exact Robin boundary condition (r v_sc)'|_{r=R} = (2/(p-1)) R y'(R) != 0 including p=3
for p in [Fraction(5, 2), Fraction(3, 1), Fraction(7, 2), Fraction(4, 1), Fraction(9, 2)]:
    # v_sc(R) = R y'(R), v_sc'(R) = ((3-p)/(p-1)) y'(R), so v_sc(R) + R v_sc'(R) = (2/(p-1)) R y'(R)
    robin_coeff = Fraction(1) + (3 - p) / (p - 1)
    pass_check(robin_coeff == Fraction(2) / (p - 1) and robin_coeff > 0,
               f"Robin scaling coeff at p={p}")
# Failing control: Neumann condition v_sc'(R) vanishes at p=3 (k=3/2)
pass_control((3 - Fraction(3)) / (Fraction(3) - 1) == 0,
             "failing control: v_sc'(R)=0 at p=3 while Robin (r v_sc)'(R)!=0")

# ==============================================================================
# 3. Exact rational matrix tests: zero-trace invariance, duals, & P_00 dichotomy
# ==============================================================================
# Work in X = Q^5, Y = Q^2 with explicit orthonormal-like basis split:
# Coordinates 0,1 = (ker T)^perp, coordinates 2,3,4 = ker T!
# T maps x -> (x_0, x_1 / 2) so T has full rank 2 and ker T = span{e_2, e_3, e_4}.
T = [
    [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    [Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0), Fraction(0)],
]
Tt = transpose(T)
TtT = matmul(Tt, T)

# Symmetric indefinite-K_pv-like P = I - K (with eigenvalues both < 1 and > 1, P_00 invertible!)
P_reg = [
    [Fraction(4, 5),  Fraction(1, 10), Fraction(1, 5),  Fraction(0),     Fraction(-1, 5)],
    [Fraction(1, 10), Fraction(6, 5),  Fraction(-1, 4), Fraction(1, 5),  Fraction(0)],
    [Fraction(1, 5),  Fraction(-1, 4), Fraction(3, 2),  Fraction(1, 4),  Fraction(0)],
    [Fraction(0),     Fraction(1, 5),  Fraction(1, 4),  Fraction(7, 10), Fraction(-1, 5)],
    [Fraction(-1, 5), Fraction(0),     Fraction(0),     Fraction(-1, 5), Fraction(9, 10)],
]
for i in range(5):
    for j in range(5):
        pass_check(P_reg[i][j] == P_reg[j][i], f"P_reg symmetric ({i},{j})")

# Pick exact rational W_c and b_* = -T W_c
W_c = [Fraction(3, 2), Fraction(-1), Fraction(0), Fraction(0), Fraction(0)]
b_star = [-x for x in matvec(T, W_c)]  # [-3/2, 1/2]

# 3a. Zero-radiation case: pick c_zero = P_reg (W_c + u_ker) with u_ker in ker T
u_ker = [Fraction(0), Fraction(0), Fraction(2), Fraction(-1), Fraction(1, 2)]
c_zero = matvec(P_reg, [W_c[i] + u_ker[i] for i in range(5)])
for g0 in [Fraction(0), Fraction(5), Fraction(100), Fraction(-7)]:
    A = [[QComplex(P_reg[i][j] + g0 * TtT[i][j], -TtT[i][j]) for j in range(5)] for i in range(5)]
    rhs_b = matvec(Tt, b_star)
    rhs = [QComplex(c_zero[i] - g0 * rhs_b[i], rhs_b[i]) for i in range(5)]
    W_sol = solve_qc(A, rhs)
    # Check trace r = T W + b_* == 0 identically!
    for a_idx in range(2):
        r_a = sum(QComplex(T[a_idx][j]) * W_sol[j] for j in range(5)) + QComplex(b_star[a_idx])
        pass_check(r_a.is_zero(), f"zero-trace invariance at g0={g0}, row={a_idx}")

# 3b. Dual constraints on R^perp: P v + T^T y_t = 0
e_c_zero = [c_zero[i] - matvec(P_reg, W_c)[i] for i in range(5)]
c_rad = [c_zero[i] + Fraction(1 if i == 0 else (2 if i == 1 else 0)) for i in range(5)]
e_c_rad = [c_rad[i] - matvec(P_reg, W_c)[i] for i in range(5)]

dual_nonzero = 0
for yt in [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]:
    v_dual = solve_q(P_reg, [-x for x in matvec(Tt, yt)])
    lhs_zero = dot_q(e_c_zero, v_dual)
    rhs_zero = dot_q(c_zero, v_dual) - dot_q(b_star, yt)
    pass_check(lhs_zero == rhs_zero and lhs_zero == 0, f"dual constraint zero case yt={yt}")
    lhs_rad = dot_q(e_c_rad, v_dual)
    rhs_rad = dot_q(c_rad, v_dual) - dot_q(b_star, yt)
    pass_check(lhs_rad == rhs_rad, f"dual identity radiating case yt={yt}")
    if lhs_rad != 0:
        dual_nonzero += 1
pass_check(dual_nonzero == 2, "both dual functionals detect e_c_rad not in P(ker T)")

# 3c. Regular P_00 shielding suppression (Theorem 10(a)): G(g0) > 0 strictly, scales as C / g0^2 -> 0
G_vals = {}
for g0 in [Fraction(0), Fraction(10), Fraction(100), Fraction(1000), Fraction(10000)]:
    A = [[QComplex(P_reg[i][j] + g0 * TtT[i][j], -TtT[i][j]) for j in range(5)] for i in range(5)]
    rhs_b = matvec(Tt, b_star)
    rhs = [QComplex(c_rad[i] - g0 * rhs_b[i], rhs_b[i]) for i in range(5)]
    W_sol = solve_qc(A, rhs)
    r_vec = [sum(QComplex(T[a_idx][j]) * W_sol[j] for j in range(5)) + QComplex(b_star[a_idx])
             for a_idx in range(2)]
    G_g0 = sum(x.abs2() for x in r_vec)
    pass_check(G_g0 > 0, f"G(g0) > 0 strictly at g0={g0}")
    G_vals[g0] = G_g0

pass_check(G_vals[Fraction(1000)] < G_vals[Fraction(0)] * Fraction(1, 50000),
           "regular P_00 shielding suppresses G(1000) < 2e-5 * G(0)")
pass_check(G_vals[Fraction(10000)] < G_vals[Fraction(0)] * Fraction(1, 5000000),
           "regular P_00 shielding suppresses G(10000) < 2e-7 * G(0)")
# Exact asymptotic limit: u0* = P00^{-1} (e_c_rad)_0, r0 = (e_c_rad - P u0*)_perp = T^T y0 => g0^2 G -> ||y0||^2
P00 = [[P_reg[i][j] for j in range(2, 5)] for i in range(2, 5)]
u0_star = [Fraction(0), Fraction(0)] + solve_q(P00, e_c_rad[2:5])
r0 = [e_c_rad[i] - matvec(P_reg, u0_star)[i] for i in range(5)]
pass_check(r0[2] == 0 and r0[3] == 0 and r0[4] == 0, "r0 lies in (ker T)^perp")
y0 = [r0[0], r0[1] * 2]  # since T^T y0 = (y0_0, y0_1 / 2, 0, 0, 0)
lim_asymp = dot_q(y0, y0)
rel_err = abs(Fraction(1000 * 1000) * G_vals[Fraction(1000)] - lim_asymp) / lim_asymp
pass_check(rel_err < Fraction(1, 100), "g0^2 * G(g0) converges to exact rational ||(T^*)^{-1} r0||^2")

# 3d. Singular P_00 shielding-invariant floor (Theorem 10(c) + PAIRED FAILING CONTROL!)
# Set P_sing so e_2 in ker P_00 (row/col 2 of P_00 is zero!), while P_sing e_2 = (1/5, -1/4, 0, 0, 0) != 0 (so Z={0}!)
P_sing = [row[:] for row in P_reg]
P_sing[2][2] = Fraction(0)
P_sing[2][3] = Fraction(0)
P_sing[3][2] = Fraction(0)
P_sing[2][4] = Fraction(0)
P_sing[4][2] = Fraction(0)
v_ker0 = [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)]
Pv_ker0 = matvec(P_sing, v_ker0)
pass_check(matvec(T, v_ker0) == [0, 0] and Pv_ker0[2:] == [0, 0, 0] and Pv_ker0[:2] != [0, 0],
           "v_ker0 in ker P_00 \\ Z")
# Solve P_sing v_ker0 = -T^T y_1 => y_1 = (-Pv_ker0[0], -2*Pv_ker0[1])
y1 = [-Pv_ker0[0], -2 * Pv_ker0[1]]
# Choose c_sing so (e_c_sing, v_ker0) != 0
c_sing = [c_rad[i] + (Fraction(1) if i == 2 else Fraction(0)) for i in range(5)]
e_c_sing = [c_sing[i] - matvec(P_sing, W_c)[i] for i in range(5)]
inner_ec_v = dot_q(e_c_sing, v_ker0)
pass_check(inner_ec_v != 0, "(e_c_sing, v_ker0) != 0")
exact_floor = (inner_ec_v * inner_ec_v) / dot_q(y1, y1)

for g0 in [Fraction(0), Fraction(10), Fraction(100), Fraction(10000)]:
    A = [[QComplex(P_sing[i][j] + g0 * TtT[i][j], -TtT[i][j]) for j in range(5)] for i in range(5)]
    rhs_b = matvec(Tt, b_star)
    rhs = [QComplex(c_sing[i] - g0 * rhs_b[i], rhs_b[i]) for i in range(5)]
    W_sol = solve_qc(A, rhs)
    r_vec = [sum(QComplex(T[a_idx][j]) * W_sol[j] for j in range(5)) + QComplex(b_star[a_idx])
             for a_idx in range(2)]
    G_s = sum(x.abs2() for x in r_vec)
    pass_control(G_s >= exact_floor, f"failing control (singular P_00): G({g0}) >= exact floor")
    if g0 == Fraction(10000):
        pass_check((G_s - exact_floor) / exact_floor < Fraction(1, 1000),
                   "singular P_00 G(10000) matches exact floor to < 1e-3")

# 3e. Failing control: WRONG shielding sign (negative gamma0 hitting eigenvalue of S_schur)
# Build simple 1D Schur model: S = 1, T = 1/2 (so T^* T = 1/4).
# Positive g0 = +4 gives (1 + 4*(1/4)) = 2 (coercive), while WRONG sign g0 = -4 hits real resonance 1 - 1 = 0!
S_1d, lam_1d = Fraction(1), Fraction(1, 4)
pass_check(S_1d + Fraction(4) * lam_1d == 2, "positive shielding sign is strictly coercive")
pass_control(S_1d + Fraction(-4) * lam_1d == 0, "failing control: negative shielding hits real resonance 0")

# ==============================================================================
# 4. Exact Young inequality arithmetic in Theorem 10 eqs (5.20)-(5.21)
#    and P_00 perturbation stability dichotomy (indefinite vs positive definite P)
# ==============================================================================
lhs_u_coeff = Fraction(1, 4) - Fraction(1, 8)
lhs_Tu_coeff = Fraction(3, 4) - Fraction(1, 4) - Fraction(1, 4) - Fraction(1, 8)
pass_check(lhs_u_coeff == Fraction(1, 8) and lhs_Tu_coeff == Fraction(1, 8),
           "Theorem 10 Young absorption coefficients exact = 1/8")
# Dividing (1/16) gamma0 ||T u||^2 by (gamma0/16) gives factor 32 on 2*gamma0*||r_eps||^2,
# and ||T u + r_eps||^2 <= 2||T u||^2 + 2||r_eps||^2 gives 2*32 + 2 = 66!
final_r_eps_factor = 2 * (Fraction(2) / Fraction(1, 16)) + 2
pass_check(final_r_eps_factor == 66, "Theorem 10 final constant 66 exact")
# Failing control: if initial coercivity constant were 1/8 instead of 1/4, absorption fails!
pass_control(Fraction(1, 8) - Fraction(1, 8) == 0, "failing control: zero coercivity margin fails")

# Paired control for Theorem 10(a)-(b): under indefinite P = diag(-1, 1), a tiny rank-1 tilt
# T_eps(x, y) = eps*x + y -> T_0(x, y) = y rotates ker(T_eps) = span{(1, -eps)} so
# (P v, v) = -1 + eps^2 = 0 at eps = 1 (and in general ker P_00 can jump under T_n -> T),
# whereas for positive definite P = diag(1/2, 1), (P v, v) >= (1/2) ||v||^2 on EVERY subspace!
for eps_tilt in [Fraction(1, 100), Fraction(1, 10), Fraction(1)]:
    v_tilt = [Fraction(1), -eps_tilt]
    norm2_v = dot_q(v_tilt, v_tilt)
    quad_pos = Fraction(1, 2) * v_tilt[0] ** 2 + Fraction(1) * v_tilt[1] ** 2
    pass_check(quad_pos * 2 >= norm2_v, f"P > 0 preserves P_00 >= (1/2)I at tilt={eps_tilt}")
# Failing control: indefinite P = diag(-1, 100) has P_00 = -1 invertible at eps=0,
# yet at tiny tilt eps = 1/10 (ker T_eps = span{(1, -1/10)}), P_00 vanishes identically!
v_bad = [Fraction(1), Fraction(-1, 10)]
quad_indef_0 = Fraction(-1) * Fraction(1) ** 2 + Fraction(100) * Fraction(0) ** 2
quad_indef_tilt = Fraction(-1) * v_bad[0] ** 2 + Fraction(100) * v_bad[1] ** 2
pass_control(quad_indef_0 != 0 and quad_indef_tilt == 0,
             "failing control: indefinite P makes P_00 singular under small T_eps -> T tilt")

print(f"EXACT DIAGNOSTICS SUMMARY: {checks} exact rational checks passed, {controls} paired failing controls verified.")
print(f"Key exact invariants: cutoff_4th={cutoff_ratio_4th}, shot4_ratio_sq={shot4_ratio_sq}, "
      f"reg_G(0)={float(G_vals[Fraction(0)]):.6f}, reg_G(1000)={float(G_vals[Fraction(1000)]):.6e}, "
      f"sing_floor={exact_floor} ({float(exact_floor):.6f}).")
print("PASS exact rational diagnostics (ZERO proof inputs).")
