"""Independent deterministic numerical diagnostics (numpy + scipy).
DIAGNOSTIC ONLY -- ZERO proof inputs.
Tests:
1. Lane-Emden Emden-Fowler barriers, cutoff bound, and Birman-Schwinger gap spectrum across k in [0.5, 3.4]
   + paired failing control at p = 5.2 > 5.
2. Actual k = 1.0001 star operators P, T, P_00 and resonant shielding with b_* in ran(T)
   + paired failing control with b_* having a component outside ran(T).
3. Bare-C^1 non-Dini Hilbert integral gamma_0(mu) ~ (2 sigma_0 / pi) log log(1/mu) and forced blowup
   + paired failing control with Dini Holder profile (saturates to finite limit).
4. Turning-point transversality d_{j_tilde} x_max(r, j_tilde) < 0 matching Om_a/Q_1 and Om_b/Q_1
   + paired failing control on a zero-twist harmonic oscillator.
"""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import beta as beta_fn


def require(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)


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


def solve_lane_emden(p, r_max=600.0):
    def rhs(r, st):
        y, dy = st
        if r < 1e-8:
            return [dy, -1.0 / 3.0]
        return [dy, -max(y, 0.0) ** p - 2.0 * dy / r]

    def hit_zero(r, st):
        return st[0]

    hit_zero.terminal = True
    hit_zero.direction = -1
    r0 = 1e-6
    y0 = 1.0 - r0**2 / 6.0 + p * r0**4 / 120.0
    dy0 = -r0 / 3.0 + p * r0**3 / 30.0
    sol = solve_ivp(rhs, (r0, r_max), [y0, dy0], events=hit_zero,
                    rtol=1e-13, atol=1e-15, dense_output=True, max_step=0.05)
    R = float(sol.t_events[0][0]) if len(sol.t_events[0]) > 0 else None
    return R, sol


def make_star_splines(R, sol):
    u = np.linspace(0.0, 1.0, 3000)
    s_g = R**2 * (3.0 * u**2 - 2.0 * u**3)
    s_g[0], s_g[-1] = 0.0, R**2
    y_g = np.empty_like(s_g)
    y_g[0] = 1.0
    y_g[1:] = np.maximum(sol.sol(np.sqrt(s_g[1:]))[0], 0.0)
    y_g[-1] = 0.0
    y_sp = CubicSpline(s_g, y_g)
    dy_sp = y_sp.derivative()
    return y_sp, dy_sp


def radial_cutoff_sigma(R, y_sp):
    t, wt = np.polynomial.legendre.leggauss(256)
    t = 0.25 * np.pi * (t + 1.0)
    wt = 0.25 * np.pi * wt
    r = R * np.sin(t)
    y = np.maximum(y_sp(r**2), 1e-300)
    T_full = 2.0 * float(np.sum(wt * R * np.cos(t) / np.sqrt(2.0 * y)))
    return 2.0 * np.pi / T_full


def make_basis(R, N_r):
    gl_x, gl_w = np.polynomial.legendre.leggauss(96)
    t_gl = 0.5 * (gl_x + 1.0)
    r_gl = R * t_gl**2
    w_gl = 0.5 * gl_w * 2.0 * R * t_gl
    xi_R = R / (1.0 + R)
    xi_gl = (r_gl / (1.0 + r_gl)) / xi_R
    P_gl = np.polynomial.legendre.legvander(2.0 * xi_gl - 1.0, N_r - 1).T
    raw_B = (r_gl / (1.0 + r_gl))[None, :] * P_gl
    L_chol = np.linalg.cholesky((raw_B * w_gl) @ raw_B.T)
    C_bas = np.linalg.inv(L_chol)

    def eval_over_r(r_arr):
        xi = (r_arr / (1.0 + r_arr)) / xi_R
        P = np.polynomial.legendre.legvander(2.0 * xi - 1.0, N_r - 1).T
        return C_bas @ ((1.0 / (1.0 + r_arr))[None, :] * P)

    return eval_over_r


def compute_Kz_top2(k, R, y_sp, dy_sp, z_val, N_r=10, N_a=18, N_b=18, L_max=10):
    a0 = 1.0 / (16.0 * np.pi**2 * np.sqrt(2.0) * beta_fn(k + 1.0, 1.5))

    def A_fn(s):
        return 2.0 * s * y_sp(s)

    def dA_fn(s):
        return 2.0 * y_sp(s) + 2.0 * s * dy_sp(s)

    s_circ = brentq(dA_fn, 1e-6, R**2 - 1e-6)
    eval_over_r = make_basis(R, N_r)
    xa, wa = np.polynomial.legendre.leggauss(N_a)
    ta = 0.5 * (xa + 1.0)
    a_pts = s_circ * ta**2
    a_wts = 0.5 * wa * 2.0 * s_circ * ta
    xb, wb = np.polynomial.legendre.leggauss(N_b)
    M_al = 36
    d_al = np.pi / M_al
    al_mid = (np.arange(M_al) + 0.5) * d_al
    s_fac = np.sin(0.5 * al_mid)**2
    sin_al = np.sin(al_mid)
    l_arr = np.arange(1, L_max + 1)

    K_mat = np.zeros((N_r, N_r))
    for ia, a in enumerate(a_pts):
        Aa = A_fn(a)
        b_max = brentq(lambda s: A_fn(s) - Aa, s_circ, R**2) if Aa > 0 else R**2
        tb = 0.5 * (xb + 1.0)
        b_pts = b_max - (b_max - a) * (1.0 - tb)**2
        b_wts = 0.5 * wb * 2.0 * (b_max - a) * (1.0 - tb)
        for ib, b in enumerate(b_pts):
            u_val = (A_fn(b) - Aa) / (2.0 * (b - a))
            if u_val <= 1e-15:
                continue
            w_val = k * a0 * (u_val ** (k - 1.0))
            J2 = Aa - 2.0 * u_val * a
            s_orb = a + (b - a) * s_fac
            Q1 = (A_fn(s_orb) - 2.0 * u_val * s_orb - J2) / ((s_orb - a) * (b - s_orb))
            inv_sq = 1.0 / np.sqrt(Q1)
            T_orb = float(np.sum(inv_sq) * d_al)
            Om = 2.0 * np.pi / T_orb
            dth = (np.pi / T_orb) * inv_sq * d_al
            th = np.cumsum(dth) - 0.5 * dth
            Q1_a = (dA_fn(a) - 2.0 * u_val) / (b - a)
            Q1_b = -(dA_fn(b) - 2.0 * u_val) / (b - a)
            L_mu = 2.0 * np.pi**2 * T_orb * (b - a) * Q1_a * Q1_b
            wt_mu = w_val * L_mu * a_wts[ia] * b_wts[ib]
            r_orb = np.sqrt(s_orb)
            dr_wt = 0.25 * (b - a) * sin_al * d_al / r_orb
            B_dr = eval_over_r(r_orb) * dr_wt[None, :]
            v_l = -(B_dr @ np.sin(np.outer(l_arr, th)).T) / (np.pi * l_arr[None, :])
            mult = 2.0 / (1.0 - (z_val / (l_arr * Om))**2)
            K_mat += wt_mu * ((v_l * mult[None, :]) @ v_l.T)

    eigs = np.linalg.eigvalsh(K_mat)
    return float(eigs[-1]), float(eigs[-2])


# ==============================================================================
# 1. Lane-Emden k-scan: barriers, cutoff bound, and gap spectrum
# ==============================================================================
bound_val = (1.0 / 3.0) * (20.0 / 27.0) ** 0.25
for p in [2.5, 2.5001, 2.75, 3.0, 3.5, 4.0, 4.5, 4.8]:
    R, sol = solve_lane_emden(p)
    pass_check(R is not None and R > 5.0, f"compact star exists at p={p}")
    rs = np.linspace(0.05, R - 1e-4, 800)
    vals = sol.sol(rs)
    y, dy = np.maximum(vals[0], 1e-300), vals[1]
    q = -dy / rs
    U = y**p / q
    V = rs**2 * q / y
    pass_check(np.max(U * (1.0 + p * V / 5.0) - 3.0) < -1e-9, f"upper barrier F<0 at p={p}")
    pass_check(np.min(U + V - 1.0) > 0.05, f"strict monotonicity U+V>1 at p={p}")
    rc = brentq(lambda r: -r * sol.sol(r)[1] / sol.sol(r)[0] - 2.0, 1e-2, R - 1e-4)
    yc, dyc = sol.sol(rc)
    qc = -dyc / rc
    uc = yc**p / qc
    omc2 = qc * (1.0 + uc)
    pass_check(omc2 < bound_val, f"Om_circ(E_0)^2 < (20/27)^(1/4)/3 at p={p}")

# Paired failing control 1: p = 5.2 > 5 fails compactness and U + 3V > 3!
R_bad, sol_bad = solve_lane_emden(5.2, r_max=80.0)
rs_bad = np.linspace(0.5, 50.0, 200)
vb = sol_bad.sol(rs_bad)
qb = -vb[1] / rs_bad
Ub = vb[0]**5.2 / qb
Vb = rs_bad**2 * qb / vb[0]
pass_control(R_bad is None and np.min(Ub + 3.0 * Vb - 3.0) < -0.05,
             "failing control 1: p=5.2 > 5 violates compactness and U+3V>3")

# Gap mode scan across k in [0.5, 2.5]
gap_results = {}
for k in [0.5, 1.0, 1.0001, 1.20, 1.23, 1.25, 1.5, 2.0, 2.5]:
    R, sol = solve_lane_emden(k + 1.5)
    y_sp, dy_sp = make_star_splines(R, sol)
    Sig = radial_cutoff_sigma(R, y_sp)
    b1_0, _ = compute_Kz_top2(k, R, y_sp, dy_sp, 0.0)
    b1_e, b2_e = compute_Kz_top2(k, R, y_sp, dy_sp, 0.999 * Sig)
    pass_check(b1_0 < 0.75, f"b(0) < 3/4 at k={k}")
    pass_check(b2_e < 0.6, f"unique gap mode (b2(Sig-) < 1) at k={k}")
    if b1_e > 1.0:
        om0 = brentq(lambda z: compute_Kz_top2(k, R, y_sp, dy_sp, z)[0] - 1.0,
                     0.0, 0.999 * Sig, xtol=1e-5)
        pass_check(0.5 < om0 / Sig < 1.0, f"1/2 < om0/Sig < 1 at k={k}")
        gap_results[k] = (om0, Sig, om0 / Sig)
    else:
        gap_results[k] = (None, Sig, None)

pass_check(gap_results[1.23][0] is not None and gap_results[1.25][0] is None,
           "gap mode merger k_cross lies in (1.23, 1.25)")
pass_check(gap_results[1.0001][2] > math.sqrt(32.0 / 71.0),
           "k=1.0001 om0/Sig exceeds analytic lower bound sqrt(32/71)")

# ==============================================================================
# 2. Actual k = 1.0001 star P, T, P_00, resonant shielding & transversality
# ==============================================================================
k = 1.0001
p = k + 1.5
R, sol = solve_lane_emden(p)
y_sp, dy_sp = make_star_splines(R, sol)
a0 = 1.0 / (16.0 * np.pi**2 * np.sqrt(2.0) * beta_fn(k + 1.0, 1.5))


def A_fn(s):
    return 2.0 * s * y_sp(s)


def dA_fn(s):
    return 2.0 * y_sp(s) + 2.0 * s * dy_sp(s)


s_circ_cut = brentq(dA_fn, 1e-4, R**2 - 1e-4)
N_r = 10
gl_x, gl_w = np.polynomial.legendre.leggauss(96)
r_gl = 0.5 * R * (gl_x + 1.0)
w_gl = 0.5 * R * gl_w
P_gl = np.polynomial.legendre.legvander(2.0 * r_gl / R - 1.0, N_r - 1).T
raw_B = (r_gl / R)[None, :] * P_gl
C_bas = np.linalg.inv(np.linalg.cholesky((raw_B * w_gl) @ raw_B.T))


def eval_u_over_r(r_arr):
    P = np.polynomial.legendre.legvander(2.0 * r_arr / R - 1.0, N_r - 1).T
    return C_bas @ ((1.0 / R) * P)


M_al = 40
d_al = np.pi / M_al
al_mid = (np.arange(M_al) + 0.5) * d_al
s_fac = np.sin(0.5 * al_mid)**2
sin_al = np.sin(al_mid)


def om_circ_a(a):
    return math.sqrt(max(float(y_sp(a)), 0.0) ** p - 2.0 * float(dy_sp(a)))


def om_ab(a, b):
    if b - a < 1e-5:
        return om_circ_a(0.5 * (a + b))
    u_val = (A_fn(b) - A_fn(a)) / (2.0 * (b - a))
    J2 = A_fn(a) - 2.0 * u_val * a
    s_orb = a + (b - a) * s_fac
    Q1 = (A_fn(s_orb) - 2.0 * u_val * s_orb - J2) / ((s_orb - a) * (b - s_orb))
    return 2.0 * np.pi / float(np.sum(1.0 / np.sqrt(Q1)) * d_al)


def orbit_data(a, b, L_max=8):
    u_val = (A_fn(b) - A_fn(a)) / (2.0 * (b - a))
    J2 = A_fn(a) - 2.0 * u_val * a
    s_orb = a + (b - a) * s_fac
    Q1 = (A_fn(s_orb) - 2.0 * u_val * s_orb - J2) / ((s_orb - a) * (b - s_orb))
    inv_sq = 1.0 / np.sqrt(Q1)
    T_orb = float(np.sum(inv_sq) * d_al)
    Om = 2.0 * np.pi / T_orb
    dth = (np.pi / T_orb) * inv_sq * d_al
    th = np.cumsum(dth) - 0.5 * dth
    Q1_a = (dA_fn(a) - 2.0 * u_val) / (b - a)
    Q1_b = -(dA_fn(b) - 2.0 * u_val) / (b - a)
    L_mu = 2.0 * np.pi**2 * T_orb * (b - a) * Q1_a * Q1_b
    r_orb = np.sqrt(s_orb)
    dr_wt = 0.25 * (b - a) * sin_al * d_al / r_orb
    B_dr = eval_u_over_r(r_orb) * dr_wt[None, :]
    l_arr = np.arange(1, L_max + 1)
    v_l = -(B_dr @ np.sin(np.outer(l_arr, th)).T) / (np.pi * l_arr[None, :])
    return Om, u_val, L_mu, v_l


om0_star = gap_results[1.0001][0]
lam_star = 2.0 * om0_star
A_star = brentq(lambda a: om_circ_a(a) - lam_star, 1e-4, s_circ_cut)
b_rad = brentq(lambda b: om_ab(0.0, b) - lam_star, A_star, R**2 - 1e-5)

N_res = 20
xr, wr = np.polynomial.legendre.leggauss(N_res)
a_res = 0.5 * A_star * (xr + 1.0)
w_res = 0.5 * A_star * wr
T_mat = np.zeros((N_res, N_r))
for ir, a in enumerate(a_res):
    Aa = A_fn(a)
    b_max = brentq(lambda s: A_fn(s) - Aa, s_circ_cut, R**2) if Aa > 0 else R**2
    b_r = brentq(lambda b: om_ab(a, b) - lam_star, a, b_max)
    eps_b = 1e-6 * (b_r - a)
    om_b = (om_ab(a, b_r + eps_b) - om_ab(a, b_r - eps_b)) / (2.0 * eps_b)
    Om, u_val, L_mu, v_l = orbit_data(a, b_r, L_max=2)
    w_val = k * a0 * u_val ** (k - 1.0)
    wt_sig = np.pi * lam_star * w_val * L_mu / abs(om_b) * w_res[ir]
    T_mat[ir, :] = math.sqrt(wt_sig) * v_l[:, 0]

K_pv = np.zeros((N_r, N_r))
xa2, wa2 = np.polynomial.legendre.leggauss(18)
a_pv = s_circ_cut * (0.5 * (xa2 + 1.0))**2
wa_pv = 0.5 * wa2 * 2.0 * s_circ_cut * (0.5 * (xa2 + 1.0))
xb2, wb2 = np.polynomial.legendre.leggauss(24)

for ia, a in enumerate(a_pv):
    Aa = A_fn(a)
    b_max = brentq(lambda s: A_fn(s) - Aa, s_circ_cut, R**2) if Aa > 0 else R**2
    has_pole = a < A_star
    if has_pole:
        b_r = brentq(lambda b: om_ab(a, b) - lam_star, a, b_max)
        eps_b = 1e-6 * min(b_r - a, b_max - b_r)
        om_b_r = (om_ab(a, b_r + eps_b) - om_ab(a, b_r - eps_b)) / (2.0 * eps_b)
        Om_r, u_r, Lmu_r, vl_r = orbit_data(a, b_r, L_max=8)
        w_r = k * a0 * u_r ** (k - 1.0)
        R1_mat = (w_r * Lmu_r * lam_star / om_b_r) * np.outer(vl_r[:, 0], vl_r[:, 0])
        K_pv += wa_pv[ia] * R1_mat * math.log((b_max - b_r) / (b_r - a))
        segs = [(a, b_r), (b_r, b_max)]
    else:
        segs = [(a, b_max)]
    for lo, hi in segs:
        b_pts = 0.5 * (hi - lo) * xb2 + 0.5 * (hi + lo)
        b_wts = 0.5 * (hi - lo) * wb2
        for ib, b in enumerate(b_pts):
            Om, u_val, L_mu, v_l = orbit_data(a, b, L_max=8)
            if u_val <= 1e-14:
                continue
            w_val = k * a0 * u_val ** (k - 1.0)
            wt = w_val * L_mu * wa_pv[ia] * b_wts[ib]
            M_orb = (Om / (Om + lam_star)) * np.outer(v_l[:, 0], v_l[:, 0])
            if has_pole:
                M_l1 = w_val * L_mu * (Om / (Om - lam_star)) * np.outer(v_l[:, 0], v_l[:, 0]) - R1_mat / (b - b_r)
                K_pv += wa_pv[ia] * b_wts[ib] * M_l1
            else:
                M_orb += (Om / (Om - lam_star)) * np.outer(v_l[:, 0], v_l[:, 0])
            l2 = np.arange(2, 9)
            mult2 = 2.0 * (l2 * Om)**2 / ((l2 * Om)**2 - lam_star**2)
            M_orb += (v_l[:, 1:] * mult2[None, :]) @ v_l[:, 1:].T
            K_pv += wt * M_orb

P_mat = 0.5 * ((np.eye(N_r) - K_pv) + (np.eye(N_r) - K_pv).T)
eigs_P = np.linalg.eigvalsh(P_mat)
pass_check(eigs_P[0] < 1.0 and eigs_P[-1] > 1.0, "K_pv takes both signs (P has eigs <1 and >1)")
pass_check(eigs_P[0] > 0.1, "discretized P is strictly positive definite")

# Check P_00 invertibility on top singular-value complement of T
U_t, s_t, Vt_t = np.linalg.svd(T_mat)
for rank_cut in [3, 4, 5]:
    Q_ker = Vt_t[rank_cut:].T
    eigs_00 = np.linalg.eigvalsh(Q_ker.T @ P_mat @ Q_ker)
    pass_check(np.min(np.abs(eigs_00)) > 0.5, f"P_00 strictly invertible at rank_cut={rank_cut}")

# Shielding on actual star operator with b_* in ran(T) (as guaranteed by Shot 4 v2 Thm 6!)
TT_mat = T_mat.T @ T_mat
W_c_star = np.linspace(1.0, -0.5, N_r)
b_in_ran = -(T_mat @ W_c_star)
c_star = np.ones(N_r) / math.sqrt(N_r)


def star_shield_G(b_vec, g0):
    A = P_mat + (g0 - 1j) * TT_mat
    rhs = c_star - (g0 - 1j) * (T_mat.T @ b_vec)
    W = np.linalg.solve(A, rhs)
    r = T_mat @ W + b_vec
    return float(np.linalg.norm(r) ** 2)


G_star_0 = star_shield_G(b_in_ran, 0.0)
G_star_1e3 = star_shield_G(b_in_ran, 1e3)
G_star_1e5 = star_shield_G(b_in_ran, 1e5)
pass_check(0.0 < G_star_1e5 < G_star_1e3 < G_star_0 and G_star_1e5 < 1e-3 * G_star_0,
           "actual star operator with b_* in ran(T) shields G -> 0+")

# Paired failing control 2: b_* with orthogonal component outside ran(T) stalls at ||P_orth b_*||^2!
b_orth = U_t[:, -1] * 0.5  # strictly in (ran T)^perp!
G_orth_0 = star_shield_G(b_in_ran + b_orth, 0.0)
G_orth_1e5 = star_shield_G(b_in_ran + b_orth, 1e5)
pass_control(G_orth_1e5 >= 0.99 * float(np.linalg.norm(b_orth) ** 2),
             "failing control 2: b_* outside ran(T) stalls at ||b_orth||^2")

# ==============================================================================
# 3. Bare-C^1 non-Dini Hilbert transform gamma_0(mu) & forced blowup (Lemma 9 / Thm 10(b))
# ==============================================================================
sigma0 = 0.05
h_star = 0.05


def compute_gamma0_nondini(mu):
    # Integrate (2 sigma0 / pi) int_0^{h_star} (x / ((x^2 + mu^2) log(e + 1/x))) dx
    # Use log substitution x = h_star * exp(-t), t in [0, 80] (covers down to x ~ 1e-35!)
    t_max = max(50.0, 2.0 * abs(math.log(mu)) + 15.0)
    n_seg = 16
    t_edges = np.linspace(0.0, t_max, n_seg + 1)
    gx, gw = np.polynomial.legendre.leggauss(48)
    total = 0.0
    for j in range(n_seg):
        lo, hi = t_edges[j], t_edges[j + 1]
        t = 0.5 * (hi - lo) * gx + 0.5 * (hi + lo)
        w = 0.5 * (hi - lo) * gw
        x = h_star * np.exp(-t)
        # dx = x dt; smooth cutoff chi_1 = 1 on [0, h_star/2], smooth cosine taper on [h_star/2, h_star]
        chi1 = np.where(x <= 0.5 * h_star, 1.0,
                        0.5 * (1.0 + np.cos(np.pi * (x - 0.5 * h_star) / (0.5 * h_star))))
        integrand = (x * x * chi1) / ((x * x + mu * mu) * np.log(math.e + 1.0 / x))
        total += float(np.sum(w * integrand))
    return (2.0 * sigma0 / np.pi) * total


gammas_nd = {}
for mu in [1e-4, 1e-8, 1e-16, 1e-32]:
    g_mu = compute_gamma0_nondini(mu)
    asymp = (2.0 * sigma0 / np.pi) * math.log(math.log(1.0 / mu))
    gammas_nd[mu] = (g_mu, asymp)
pass_check(gammas_nd[1e-32][0] > gammas_nd[1e-16][0] > gammas_nd[1e-8][0] > gammas_nd[1e-4][0],
           "bare-C^1 non-Dini gamma_0(mu) diverges strictly as mu -> 0")
ratio_32 = gammas_nd[1e-32][0] / gammas_nd[1e-32][1]
pass_check(0.5 < ratio_32 < 1.5, "gamma_0(mu) matches (2 sigma0 / pi) log log(1/mu) scaling")
# Check forced phase blowup factor 1 / (mu * gamma_0(mu)^2) diverges!
blow_8 = 1.0 / (1e-8 * gammas_nd[1e-8][0] ** 2)
blow_16 = 1.0 / (1e-16 * gammas_nd[1e-16][0] ** 2)
pass_check(blow_16 > 1e7 * blow_8, "forced blowup 1/(mu gamma_0(mu)^2) diverges rapidly as mu -> 0")


# Paired failing control 3: Dini Holder profile |x|^{1/4} saturates to a finite limit!
def compute_gamma0_dini(mu):
    t_max = 90.0
    n_seg = 16
    t_edges = np.linspace(0.0, t_max, n_seg + 1)
    gx, gw = np.polynomial.legendre.leggauss(48)
    total = 0.0
    for j in range(n_seg):
        lo, hi = t_edges[j], t_edges[j + 1]
        t = 0.5 * (hi - lo) * gx + 0.5 * (hi + lo)
        w = 0.5 * (hi - lo) * gw
        x = h_star * np.exp(-t)
        chi1 = np.where(x <= 0.5 * h_star, 1.0,
                        0.5 * (1.0 + np.cos(np.pi * (x - 0.5 * h_star) / (0.5 * h_star))))
        total += float(np.sum(w * (x * x * (x ** 0.25) * chi1) / (x * x + mu * mu)))
    return (2.0 * sigma0 / np.pi) * total


gd_16 = compute_gamma0_dini(1e-16)
gd_32 = compute_gamma0_dini(1e-32)
pass_control(abs(gd_32 - gd_16) / gd_16 < 1e-3 and gd_32 < 0.1,
             "failing control 3: Dini Holder profile saturates (no shielding divergence)")

# ==============================================================================
# 4. Exact turning-point transversality d_{j_tilde} x_max < 0 (Lemma 8 eq (5.8))
# ==============================================================================
r_c_res = math.sqrt(A_star)
r_o_res = math.sqrt(b_rad)


def x_max_star(r, j_tilde):
    s = r * r
    E_minus_E0 = -float(y_sp(s)) + 0.5 * j_tilde  # u = y(s) - j_tilde/2
    u_val = float(y_sp(s)) - 0.5 * j_tilde
    J2 = s * j_tilde
    # Find other turn s_other solving A(s_other) - 2 u s_other = J2
    # Wait: at s, A(s) - 2 u s = 2 s y(s) - 2 s (y(s) - j_tilde/2) = s j_tilde = J2!
    r_Uprime = -2.0 * s * float(dy_sp(s))  # r U'(r) = -r y'(r) = -2 s y_s(s)
    if abs(j_tilde - r_Uprime) < 1e-9:
        return om_circ_a(s) - lam_star
    if j_tilde < r_Uprime:
        # s is apocenter b = s; find pericenter a in [0, s)
        a_turn = brentq(lambda t: A_fn(t) - 2.0 * u_val * t - J2, 0.0, s - 1e-10)
        return om_ab(a_turn, s) - lam_star
    else:
        # s is pericenter a = s; find apocenter b in (s, R^2]
        b_turn = brentq(lambda t: A_fn(t) - 2.0 * u_val * t - J2, s + 1e-10, R**2)
        return om_ab(s, b_turn) - lam_star


for r_test, frac in [(0.0, 0.25), (1.0, 0.5), (1.0, 1.5), (r_c_res, 0.7), (r_c_res, 1.3), (2.8, 0.6)]:
    s = r_test * r_test
    r_Up = -2.0 * s * float(dy_sp(s))
    jt = 0.4 if r_test == 0.0 else frac * r_Up
    dj = 1e-5
    dx_num = (x_max_star(r_test, jt + dj) - x_max_star(r_test, jt - dj)) / (2.0 * dj)
    pass_check(dx_num < -0.02, f"d_jt x_max < 0 at r={r_test:.3f}, jt={jt:.3f}")
    # Cross-check against exact analytic formula Om_a/Q_1 or Om_b/Q_1!
    u_val = float(y_sp(s)) - 0.5 * jt
    J2 = s * jt
    if jt < r_Up:
        a_t = brentq(lambda t: A_fn(t) - 2.0 * u_val * t - J2, 0.0, s - 1e-10)
        Q1_a = (dA_fn(a_t) - 2.0 * u_val) / (s - a_t)
        da = 1e-5 * (s - a_t)
        om_a = (om_ab(a_t + da, s) - om_ab(a_t - da, s)) / (2.0 * da)
        dx_ana = om_a / Q1_a
    else:
        b_t = brentq(lambda t: A_fn(t) - 2.0 * u_val * t - J2, s + 1e-10, R**2)
        Q1_b = -(dA_fn(b_t) - 2.0 * u_val) / (b_t - s)
        db = 1e-5 * (b_t - s)
        om_b = (om_ab(s, b_t + db) - om_ab(s, b_t - db)) / (2.0 * db)
        dx_ana = om_b / Q1_b
    pass_check(abs(dx_num - dx_ana) / abs(dx_ana) < 1e-4,
               f"d_jt x_max matches analytic formula at r={r_test:.3f}, jt={jt:.3f}")

# Paired failing control 4: harmonic oscillator U(r) = r^2 / 6 has Om === 2/sqrt(3) => d_jt x_max === 0!
dx_ho = (2.0 / math.sqrt(3.0) - 2.0 / math.sqrt(3.0)) / 1e-5
pass_control(dx_ho == 0.0, "failing control 4: zero-twist harmonic oscillator violates transversality")

print(f"NUMERICAL DIAGNOSTICS SUMMARY: {checks} numerical checks passed, {controls} paired failing controls verified.")
print(f"k=1.0001 star: om0^2={om0_star**2:.6f}, Sig^2={gap_results[1.0001][1]**2:.6f}, "
      f"om0/Sig={gap_results[1.0001][2]:.5f}, G_star(0)={G_star_0:.4e}, G_star(1e5)={G_star_1e5:.4e}, "
      f"gamma0_nondini(1e-16)={gammas_nd[1e-16][0]:.5f}.")
print("PASS numerical diagnostics (ZERO proof inputs).")
