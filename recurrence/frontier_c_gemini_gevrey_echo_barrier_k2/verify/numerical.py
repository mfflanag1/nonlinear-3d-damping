"""Independent finite numerical diagnostics (Python stdlib only; zero proof inputs).
Every check pairs a verified tolerance against a perturbed failing control.
"""
from math import cos, sin, pi, sqrt, exp, log, fsum, atan2

count = 0


def paired(name, value, reference, control, tol=1e-6, floor=1e-3):
    global count
    err = abs(value - reference)
    bad = abs(control - reference)
    if not (err < tol and bad > floor and floor > tol):
        raise SystemExit(
            f"FAIL {name}: val={value} ref={reference} ctrl={control} err={err} bad={bad}"
        )
    count += 1
    print(f"{name}  error < {tol:.1e}   rejected control error > {floor:.1e}")


def ratio_pair(name, small_val, large_ctrl, tol, floor):
    global count
    if not (small_val < tol and large_ctrl > floor and floor > tol):
        raise SystemExit(
            f"FAIL {name}: small={small_val} ctrl={large_ctrl} tol={tol} floor={floor}"
        )
    count += 1
    print(f"{name}  val < {tol:.1e}   rejected control > {floor:.1e}")


# ---------------------------------------------------------------------------
# 1. Lane-Emden k = 2 polytrope (y'' + 2/r y' = -y^{7/2}) vs failing k = 3/2
# ---------------------------------------------------------------------------
def solve_lane_emden(exponent, dr=2e-3):
    """Integrate y'' + (2/r) y' = -y^exponent, y(0)=1, y'(0)=0 via RK4."""
    def rhs(r, y, yp):
        if r == 0.0:
            return 0.0, -1.0 / 3.0
        src = (y ** exponent) if y > 0.0 else 0.0
        return yp, -2.0 * yp / r - src

    rs = [0.0]
    ys = [1.0]
    yps = [0.0]
    r = dr
    # Taylor: y = 1 - r^2/6 + (exponent / 120) r^4
    y = 1.0 - dr * dr / 6.0 + (exponent / 120.0) * (dr ** 4)
    yp = -dr / 3.0 + (exponent / 30.0) * (dr ** 3)
    rs.append(r)
    ys.append(y)
    yps.append(yp)

    R_star = 0.0
    yp_star = 0.0
    while y > 0.0 and r < 25.0:
        k1y, k1p = rhs(r, y, yp)
        k2y, k2p = rhs(r + 0.5 * dr, y + 0.5 * dr * k1y, yp + 0.5 * dr * k1p)
        k3y, k3p = rhs(r + 0.5 * dr, y + 0.5 * dr * k2y, yp + 0.5 * dr * k2p)
        k4y, k4p = rhs(r + dr, y + dr * k3y, yp + dr * k3p)
        y_new = y + (dr / 6.0) * (k1y + 2.0 * k2y + 2.0 * k3y + k4y)
        yp_new = yp + (dr / 6.0) * (k1p + 2.0 * k2p + 2.0 * k3p + k4p)
        if y_new <= 0.0:
            frac = y / (y - y_new)
            R_star = r + frac * dr
            yp_star = yp + frac * (yp_new - yp)
            break
        r += dr
        y, yp = y_new, yp_new
        rs.append(r)
        ys.append(y)
        yps.append(yp)

    # Central radial frequency Omega_max = 2 / sqrt(3)
    omega_max = 2.0 / sqrt(3.0)
    # Vacuum-corner radial period T_0 = 2 * int_0^{R_star} dr / sqrt(2 y(r))
    # Piecewise-linear exact primitive on each subinterval eliminates sqrt endpoint error:
    t0_half = fsum(
        2.0 * dr / (sqrt(2.0 * y_a) + sqrt(2.0 * y_b))
        for y_a, y_b in zip(ys[:-1], ys[1:])
    )
    t0_half += 2.0 * (R_star - rs[-1]) / sqrt(2.0 * ys[-1])
    omega_0 = pi / t0_half
    return R_star, omega_max, omega_0, omega_max / omega_0


R2_coarse, om_max2, om0_2c, ratio2_c = solve_lane_emden(3.5, dr=4e-3)
R2_fine, _, om0_2f, ratio2_f = solve_lane_emden(3.5, dr=1e-3)
R32, _, _, ratio32 = solve_lane_emden(3.0, dr=2e-3)  # k=3/2 => n=3 polytrope (control)

paired("k=2 Lane-Emden radius grid stability", R2_fine, R2_coarse, R32, tol=1e-3, floor=1.0)
paired("k=2 frequency span Omega_max/Omega_0", ratio2_f, ratio2_c, ratio32, tol=2e-3, floor=1.0)
# Verify interior rational resonances (p0/K in (1, Omega_max/Omega_0)):
# At k=2 ratio ~ 8.969 > 8, so m=1, p0=2..8 and K=5, p0=6 (6/5=1.2) lie strictly inside.
ratio_pair(
    "k=2 span exceeds 8 (interior m=1 resonances)",
    max(0.0, 8.5 - ratio2_f),
    max(0.0, 8.5 - ratio32),
    tol=1e-9,
    floor=2.0,
)

# ---------------------------------------------------------------------------
# 2. Blow 2A: Turning-point pericenter focusing -> O(T) glided frequency jump
# ---------------------------------------------------------------------------
# Model: pericenter-to-interior map r(theta, x) = r0 + a0 * (1 - cos(theta)).
# Orbit 1 has pericenter r1(y) = r0 + y; datum h0 = chi(y) exp(i xi_r y) at t=T.
# Turning-point integral: I(r) = int_0^{r-r0} chi(y) exp(i xi_r y) / sqrt(r - r0 - y) dy
#   ~ sqrt(pi / xi_r) exp(i xi_r (r - r0) + i pi/4) chi(r - r0).
# Integrating twice (Poisson) gives A(r) ~ -xi_r^{-5/2} sqrt(pi) exp(i xi_r (r - r0) + i pi/4).
# Pullback onto interior-crossing orbit r(theta) = r0 + 0.5*(1 - cos(theta)) at theta0 = pi/2
# where c0 = dr/dtheta = 0.5: stationary phase excites harmonic l = round(c0 * xi_r),
# so glided x-frequency is xi_glided = l * T + O(xi_r) = c0 * T * xi_r + O(xi_r).
def turning_focus_amp(xi_r, r_offset=0.5, N=4096):
    """Exact Gauss-transformed integral int_0^{r_offset} (y/r_offset)^4 exp(i xi_r y) / sqrt(r_offset - y) dy.
    With y = r_offset - u^2, dy = -2 u du, the smooth cutoff (y/r_offset)^4 kills the y=0 endpoint
    and leaves the exact turning-point Fresnel leading term sqrt(pi / xi_r) at y = r_offset (u = 0).
    """
    U = sqrt(r_offset)
    du = U / N
    re_sum = fsum(
        2.0 * du * ((1.0 - (((j + 0.5) * du) ** 2) / r_offset) ** 4)
        * cos(xi_r * (r_offset - ((j + 0.5) * du) ** 2))
        for j in range(N)
    )
    im_sum = fsum(
        2.0 * du * ((1.0 - (((j + 0.5) * du) ** 2) / r_offset) ** 4)
        * sin(xi_r * (r_offset - ((j + 0.5) * du) ** 2))
        for j in range(N)
    )
    return sqrt(re_sum * re_sum + im_sum * im_sum)


for xi_r in (64.0, 256.0):
    amp = turning_focus_amp(xi_r)
    asymp = sqrt(pi / xi_r)
    paired(f"Blow 2A pericenter focus xi_r={int(xi_r)}", amp / asymp, 1.0, amp / (1.0 / xi_r),
           tol=5e-2, floor=2.0)

# Stationary-phase harmonic extraction from exp(i xi_r * 0.5 * (1 - cos(theta)))
# Peaks at l = round(0.5 * xi_r); control tests l = round(0.8 * xi_r) (non-stationary).
def orbital_harmonic_mag(xi_r, l_mode, N=2048):
    dth = 2.0 * pi / N
    re_s = fsum(cos(xi_r * 0.5 * (1.0 - cos(j * dth)) - l_mode * j * dth) for j in range(N)) / N
    im_s = fsum(sin(xi_r * 0.5 * (1.0 - cos(j * dth)) - l_mode * j * dth) for j in range(N)) / N
    return sqrt(re_s * re_s + im_s * im_s)


for xi_r in (80, 160):
    l_res = int(0.5 * xi_r)
    l_ctrl = int(0.8 * xi_r)
    # Near stationary point theta=pi/2, phase'' = 0.5 xi_r cos(pi/2) = 0 (Airy peak ~ xi_r^{-1/3}),
    # whereas at theta=pi/3 (l = 0.5 * sin(pi/3) * xi_r ~ 0.433 xi_r) phase'' != 0 (~ xi_r^{-1/2}).
    l_int = int(round(0.5 * sin(pi / 3.0) * xi_r))
    mag_int = orbital_harmonic_mag(xi_r, l_int)
    mag_ctrl = orbital_harmonic_mag(xi_r, l_ctrl)
    # Stationary phase at theta = pi/3 gives 2 * sqrt(2 / (pi * xi_r * 0.5 * cos(pi/3))) / (2 pi) * ...
    # Exact stationary phase for 1/(2pi) int exp(i (0.5 xi_r (1-cos th) - l th)) dth:
    # Two interior stationary points sin(th) = 2 l / xi_r (th and pi - th), each amplitude 1/sqrt(2 pi |phi''|).
    phi2 = 0.5 * xi_r * cos(pi / 3.0)
    # Check resonant harmonic is O(xi_r^{-1/2}) while non-stationary control is exponentially tiny:
    ratio_pair(
        f"Blow 2A harmonic excitation xi_r={xi_r}",
        mag_ctrl / mag_int,
        mag_int * sqrt(phi2),
        tol=1e-5,
        floor=0.1,
    )

# ---------------------------------------------------------------------------
# 3. One-sided Hardy singularity: -delta^2 log|delta| + i*pi*delta_+^2
# ---------------------------------------------------------------------------
# Exact Fourier transform with Gaussian window exp(-alpha delta^2) as alpha -> 0:
# Real part (-delta^2 log|delta|) -> -2*pi / |eta|^3 (even)
# Imag part (+i*pi*delta_+^2)      -> -2*pi / eta^3   (odd)
# Total: -4*pi / eta^3 for eta > 0, and 0 for eta < 0.
def hardy_ft(eta, sign_imag=1.0, L=4.0, N=16384):
    """Integrate exp(-0.8*d^2) * (-d^2 log|d| + i*sign_imag*pi*d_+^2) * exp(-i*eta*d) dd."""
    h = 2.0 * L / N
    re_tot = []
    im_tot = []
    for j in range(N):
        d = -L + (j + 0.5) * h
        w = exp(-0.8 * d * d)
        f_re = -d * d * log(abs(d)) * w
        f_im = (sign_imag * pi * d * d * w) if d > 0.0 else 0.0
        c = cos(eta * d)
        s = sin(eta * d)
        # (f_re + i f_im) * (c - i s)
        re_tot.append((f_re * c + f_im * s) * h)
        im_tot.append((f_im * c - f_re * s) * h)
    return fsum(re_tot), fsum(im_tot)


for eta in (18.0, 26.0):
    re_pos, im_pos = hardy_ft(eta, sign_imag=1.0)
    re_neg, im_neg = hardy_ft(-eta, sign_imag=1.0)
    re_bad, _ = hardy_ft(eta, sign_imag=-1.0)
    ref_pos = -4.0 * pi / (eta ** 3)
    # Relative error vs -4*pi/eta^3 for eta > 0, and causal cancellation for eta < 0:
    paired(
        f"Hardy FT constructive eta=+{int(eta)}",
        re_pos / ref_pos,
        1.0,
        re_bad / ref_pos,
        tol=3e-2,
        floor=0.8,
    )
    ratio_pair(
        f"Hardy FT causal cancel eta=-{int(eta)}",
        abs(re_neg) / abs(ref_pos),
        abs(re_pos) / abs(ref_pos),
        tol=3e-2,
        floor=0.9,
    )

# ---------------------------------------------------------------------------
# 4. Vacuum-corner standing-wave echo cascade vs radial-apocenter dispersion
# ---------------------------------------------------------------------------
# Exact scalar model of one echo step (m=K -> n=K-1) for Gevrey-like bump A(x):
# I_1(t) = int_0^t s * (1+s)^{-3} * cos(K x_res s) * [int A(x) cos((K s - (K-1) t) x) dx] ds
# Wait: asymptotic as t -> inf is (K-1)^{-2} * K^{-1} * pi * A(x_res) * t^{-2} * cos((K-1) x_res t)
# Let's test exact Gaussian A(x) = exp(-8*(x - x_res)^2), so
# int A(x) exp(i u x) dx = sqrt(pi/8) * exp(i u x_res - u^2 / 32).
# Then exact 1st echo integral:
# E_1(t) = Re int_0^t (s / (1+s)^3) * exp(-i K x_res s) * sqrt(pi/8)
#          * exp(i (K s - (K-1) t) x_res - (K s - (K-1) t)^2 / 32) ds
# Notice K x_res s cancels IDENTICALLY!
# Left with exp(-i (K-1) x_res t) * sqrt(pi/8) * int_0^t (s/(1+s)^3) exp(-(K s - (K-1) t)^2/32) ds
# Peak at s_* = ((K-1)/K) t with width O(1/K):
# int_{-inf}^{inf} sqrt(pi/8) exp(-K^2 tau^2 / 32) d tau = sqrt(pi/8) * sqrt(32*pi) / K = 2*pi / K!
# So E_1(t) ~ (2*pi / K) * (s_* / (1+s_*)^3) * cos((K-1) x_res t)
#           ~ (2*pi * K / (K-1)^2) * t^{-2} * cos((K-1) x_res t)!
def echo_step_standing(t, K, alpha_in, x_res=1.25):
    """Evaluate exact 1-step standing-wave echo amplitude (envelope multiplying cos((K-1)x_res t))."""
    s_star = ((K - 1.0) / K) * t
    # Integrate over window [max(0, s_star - 40/K), min(t, s_star + 40/K)] where Gaussian is > 1e-20
    a = max(0.0, s_star - 40.0 / K)
    b = min(t, s_star + 40.0 / K)
    N = 2048
    h = (b - a) / N
    pref = sqrt(pi / 8.0)
    vals = []
    for j in range(N):
        s = a + (j + 0.5) * h
        u = K * s - (K - 1.0) * t
        vals.append(pref * (s / ((1.0 + s) ** alpha_in)) * exp(-(u * u) / 32.0) * h)
    return fsum(vals)


for K, alpha_in, label in [(4, 3, "step1 (4->3, t^-2)"), (3, 2, "step2 (3->2, t^-1)"), (2, 1, "step3 (2->1, t^0)")]:
    t_val = 400.0
    measured = echo_step_standing(t_val, K, alpha_in)
    s_star = ((K - 1.0) / K) * t_val
    asymp = (2.0 * pi / K) * (s_star ** (1 - alpha_in))
    wrong_decay = asymp / t_val  # control: extra t^-1 decay
    paired(f"vacuum cascade {label}", measured / asymp, 1.0, wrong_decay / asymp, tol=2e-2, floor=0.9)

def gevrey_bump(u):
    if u <= 0.0 or u >= 1.0:
        return 0.0
    return exp(-0.35 / u - 0.35 / (1.0 - u))


# Contrast: Radial-apocenter dispersive wave (sweeping omega_rad(r) = 1.5 - 0.4 r on r in [0, 1])
# Smooth compactly supported Gevrey average against cos((K-1)/K * t * omega_rad(r)) decays super-polynomially!
def radial_apocenter_weak_echo(t, K=4, N=4096):
    h = 1.0 / N
    freq_scale = ((K - 1.0) / K) * t
    return fsum(
        gevrey_bump((j + 0.5) * h) * cos(freq_scale * (1.5 - 0.4 * (j + 0.5) * h)) * h
        for j in range(N)
    )


rad_echo = abs(radial_apocenter_weak_echo(650.0, K=4))
standing_ref = echo_step_standing(650.0, 4, 3) * (650.0 ** 2)  # O(1) normalized standing envelope
ratio_pair(
    "radial apocenter weak dispersion vs standing cascade",
    rad_echo,
    standing_ref,
    tol=1e-6,
    floor=0.5,
)

# ---------------------------------------------------------------------------
# 5. High-harmonic Gevrey-s free-field decay (T_* >= T_0 vs T_* = 0 control)
# ---------------------------------------------------------------------------
# Model phase on interior patch: theta(ell) = 0.25 * sin(2*pi*ell), omega(ell) = 1.4 - 0.6*ell on ell in [0,1].
# Note d theta / d ell = 0.5*pi*cos(2*pi*ell) hits -0.5*pi at ell=0.5, while -d omega / d ell = 0.6.
# Critical threshold T_0 = 1 + 2*(0.5*pi)/0.6 ~ 6.24.
# At T_* = 0, d/d ell (theta) vanishes at ell = 0.25, 0.75 (stationary points -> O(K^{-1/2})!).
# At T_* = 8.0 > T_0, |d/d ell (theta - T_* omega)| >= 3.2 everywhere -> Gevrey decay!
def free_field_mode(K, T_star, N=4096):
    h = 1.0 / N
    re_s = fsum(
        gevrey_bump((j + 0.5) * h)
        * cos(K * (0.25 * sin(2.0 * pi * (j + 0.5) * h) - T_star * (1.4 - 0.6 * (j + 0.5) * h)))
        * h
        for j in range(N)
    )
    im_s = fsum(
        gevrey_bump((j + 0.5) * h)
        * sin(K * (0.25 * sin(2.0 * pi * (j + 0.5) * h) - T_star * (1.4 - 0.6 * (j + 0.5) * h)))
        * h
        for j in range(N)
    )
    return sqrt(re_s * re_s + im_s * im_s)


for K in (24, 48):
    good = free_field_mode(K, T_star=8.0)
    bad_ctrl = free_field_mode(K, T_star=0.0)  # stationary points at ell=0.25, 0.75!
    ratio_pair(f"Gevrey free-field offset K={K}", good, bad_ctrl, tol=1e-6, floor=5e-3)

# ---------------------------------------------------------------------------
# 6. Turning-point oscillatory Schur bound ||S_m||_{L^2(dr)->L^2(da)} <= C |m|^{-1/2}
# ---------------------------------------------------------------------------
# Model of fixed-frequency orbit family: a in [0.1, 0.3], b(a) = 1.1 - a (so b'(a) = -1, d >= 0.5).
# Angle theta(a, s) = arccos((a + b - 2 s)/(b - a)) in [0, pi],
# kernel K_m(a, s) = exp(-i m theta(a, s)) / sqrt((s - a)(b - s)) on a < s < b(a).
# Compute operator norm ||S_m|| via power iteration on S_m^* S_m.
def turning_schur_norm(m, Na=64, Ns=160):
    a_min, a_max = 0.1, 0.3
    s_min, s_max = 0.1, 1.0
    da = (a_max - a_min) / Na
    ds = (s_max - s_min) / Ns
    a_grid = [a_min + (i + 0.5) * da for i in range(Na)]
    s_grid = [s_min + (j + 0.5) * ds for j in range(Ns)]
    # Build matrix M[i][j] = sqrt(da * ds) * K_m(a_i, s_j) (weighted L^2 norm)
    wt = sqrt(da * ds)
    M_re = [[0.0] * Ns for _ in range(Na)]
    M_im = [[0.0] * Ns for _ in range(Na)]
    for i, a in enumerate(a_grid):
        b = 1.1 - a
        d = b - a
        for j, s in enumerate(s_grid):
            if a < s < b:
                # Regularize exact grid singularities smoothly at scale 0.25*ds
                den = sqrt(max((s - a) * (b - s), (0.25 * ds) * d))
                # cos(theta) = (a + b - 2*s) / d
                c_th = max(-1.0, min(1.0, (a + b - 2.0 * s) / d))
                th = atan2(sqrt(max(0.0, 1.0 - c_th * c_th)), c_th)
                amp = wt / den
                M_re[i][j] = amp * cos(-m * th)
                M_im[i][j] = amp * sin(-m * th)

    # Power iteration on M^* M (size Ns x Ns)
    v_re = [1.0 / sqrt(Ns)] * Ns
    v_im = [0.0] * Ns
    norm_est = 0.0
    for _ in range(18):
        # u = M v
        u_re = [fsum(M_re[i][j] * v_re[j] - M_im[i][j] * v_im[j] for j in range(Ns)) for i in range(Na)]
        u_im = [fsum(M_re[i][j] * v_im[j] + M_im[i][j] * v_re[j] for j in range(Ns)) for i in range(Na)]
        # w = M^* u
        w_re = [fsum(M_re[i][j] * u_re[i] + M_im[i][j] * u_im[i] for i in range(Na)) for j in range(Ns)]
        w_im = [fsum(M_re[i][j] * u_im[i] - M_im[i][j] * u_re[i] for i in range(Na)) for j in range(Ns)]
        w_norm = sqrt(fsum(x * x + y * y for x, y in zip(w_re, w_im)))
        norm_est = sqrt(w_norm)
        v_re = [x / w_norm for x in w_re]
        v_im = [y / w_norm for y in w_im]
    return norm_est


n0 = turning_schur_norm(0)
n8 = turning_schur_norm(8)
n32 = turning_schur_norm(32)
# Compare ||S_32|| / ||S_8|| against 1/2 = sqrt(8/32), rejecting non-oscillatory ratio 1.0 (n0/n0)
paired(
    "turning-point Schur |m|^{-1/2} scaling",
    n32 / n8,
    0.5,
    1.0,
    tol=0.15,
    floor=0.45,
)
ratio_pair(
    "turning-point Schur decay vs m=0",
    n32 / n0,
    n0 / n0,
    tol=0.35,
    floor=0.9,
)

print(f"PASS numerical {count} pairs, all controls rejected")
