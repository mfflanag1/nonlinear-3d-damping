"""Independent Adversarial Test 5:
1. Multi-sheet spiral Volterra Abel inversion & holomorphy (Cauchy-Riemann check)
   for IX Lemma 5 (unwind) at 60-digit precision.
2. Finite-order Vandermonde extraction & two-level fractional elimination
   for IX Lemmas 6-7 (finitelemma, jets) with non-flat negative control.
"""
import mpmath as mp
mp.mp.dps = 120

print("=== 1. Multi-sheet Volterra Abel inversion & holomorphy (IX Lemma 5) ===")
# Use convergent model P(S-x) = x*(p1 + c1*x + c_a*x^alpha) with alpha = 4 + sqrt(2)/3
alpha = mp.mpf(4) + mp.sqrt(2) / 3
S = mp.mpf("14.4")
d = mp.mpf("0.2")
p1 = mp.mpf("0.31")
c1 = mp.mpf("-0.0054")
ca = mp.mpf("-0.02")

def P_val(x, logx):
    # x = S - s, logx = log(x) along lifted spiral
    xa = mp.exp(alpha * logx)
    return x * (p1 + c1 * x + ca * xa)

def U_div(x1, lx1, x2, lx2):
    # (P(S-x1) - P(S-x2)) / (x1 - x2) = (P(s1) - P(s2)) / (s2 - s1)
    if abs(x1 - x2) < mp.mpf("1e-45"):
        xa = mp.exp(alpha * lx1)
        return p1 + 2 * c1 * x1 + (alpha + 1) * ca * xa
    return (P_val(x1, lx1) - P_val(x2, lx2)) / (x1 - x2)

# Test Volterra equation along spiral b(t) = S - d*exp(-t*z), 0<=t<=1:
#   v(x) + int_0^x K(x, s) v(s) ds = R(x)
# where x = b(t), K(b, s) = cos(sigma * sqrt(b-s) * U_div(S-b, S-s)^{-1/2}) / sqrt(U_div)
# Wait: IX eq. (472) is pi*K(x,x)*v(x) + int_c^x d_x M(x,s) v(s) ds = R(x).
# We solve the exact Volterra equation along the spiral b(t) = S - d*exp(-t*z) using
# Gauss-Legendre collocation on t in [0, 1] and check Cauchy-Riemann (d_x v = -i d_y v)
# on sheets 0, 1, 2 (Im z = 0, 2*pi, 4*pi)!

sigma = mp.mpf("3.0")

def solve_spiral_volterra(z, n_pts=28):
    # Collocation on t in [0, 1] using composite midpoint / Simpson / trapezoid -> actually
    # use Gauss-Legendre nodes on [0, 1] for the smooth Volterra equation:
    # v(t) + int_0^t G(t, u) v(u) du = f(t)
    # where x(t) = d*exp(-t*z), b'(t) = d*z*exp(-t*z) = z*x(t),
    # and G(t, u) = K_kern(t, u) * b'(u).
    # Choose a genuine multi-valued kernel depending on U_div(x(t), x(u)) (uses x^alpha!).
    # Exact analytic forcing R(z_t) = 1 + x(t) + x(t)^alpha (holomorphic in z_t = t*z!).
    # Note: for a Volterra equation along a path from 0 to z with kernel K(z_t, z_u) holomorphic
    # in (z_t, z_u) and forcing R(z_t) holomorphic in z_t, the solution v(z) MUST be path-independent
    # and holomorphic in z (Cauchy-Riemann)!
    # We compute by Neumann series on a fixed grid in t in [0, 1] with N=40 Simpson/trapezoid?
    # Even better: use Clenshaw-Curtis / Chebyshev spectral Volterra solver on [0, 1]!
    N = n_pts
    # Chebyshev-Lobatto nodes on [0, 1]: t_k = (1 - cos(pi*k/N))/2, k=0..N
    t = [(1 - mp.cos(mp.pi * k / N)) / 2 for k in range(N + 1)]
    # Precompute spectral integration matrix W (t_j integral from 0 to t_k) via Chebyshev polynomials:
    # f(t) = sum_{m=0}^N c_m T_m(2t-1).
    # Easier & exact to 50 digits: build Lagrange/Vandermonde integration matrix I_mat[k, j]
    # integrating the degree-N interpolant from 0 to t_k!
    # Wait: even simpler, use barycentric / DCT? With N=24 and mpmath 60 dps, N x N linear solve is instant!
    # Build Chebyshev T_m(2t_k - 1):
    C = mp.matrix(N + 1, N + 1)
    for k in range(N + 1):
        u = 2 * t[k] - 1
        C[k, 0] = mp.mpf(1)
        if N >= 1:
            C[k, 1] = u
        for m in range(2, N + 1):
            C[k, m] = 2 * u * C[k, m - 1] - C[k, m - 2]
    # Integral of T_m(2s - 1) from s=0 (u=-1) to s=t_k (u=u_k):
    # int_{-1}^{u} T_m(y) dy / 2:
    IntT = mp.matrix(N + 1, N + 1)
    for k in range(N + 1):
        u = 2 * t[k] - 1
        IntT[k, 0] = (u + 1) / 2
        if N >= 1:
            IntT[k, 1] = (u**2 - 1) / 4
        for m in range(2, N + 1):
            # int T_m(y) dy = (T_{m+1}(y)/(m+1) - T_{m-1}(y)/(m-1)) / 2
            Tm_p1 = 2 * u * C[k, m] - C[k, m - 1]
            Tm_m1 = C[k, m - 1]
            val_u = (Tm_p1 / (m + 1) - Tm_m1 / (m - 1)) / 2
            # at y = -1: T_r(-1) = (-1)^r
            val_m1 = ((-1)**(m + 1) / (m + 1) - (-1)**(m - 1) / (m - 1)) / 2
            IntT[k, m] = (val_u - val_m1) / 2
    W = IntT * (C ** -1)  # W[k, j] integrates from 0 to t_k

    # Evaluate kernel K(t_k, t_j) * b'(t_j)
    logd = mp.log(d)
    xs = [d * mp.exp(-tk * z) for tk in t]
    lxs = [logd - tk * z for tk in t]
    bp = [z * xs[j] for j in range(N + 1)]  # db/dt = d*z*exp(-tz) = z*x(t)

    A = mp.eye(N + 1)
    rhs = mp.matrix(N + 1, 1)
    max_K_abs = mp.mpf(0)
    for k in range(N + 1):
        rhs[k] = 1 + xs[k] + mp.exp(alpha * lxs[k])
        for j in range(N + 1):
            # Model smooth kernel after double Abel average:
            # K(x_k, x_j) = (U_div(x_k, x_j) - p1) * cos(sigma * (x_j - x_k) / sqrt(U_div))
            # Note: (x_j - x_k) = b(t_k) - b(t_j), holomorphic in (z_k, z_j)
            U = U_div(xs[k], lxs[k], xs[j], lxs[j])
            kern = U * mp.cos(sigma * (xs[j] - xs[k]) / mp.sqrt(U))
            if abs(kern) > max_K_abs:
                max_K_abs = abs(kern)
            A[k, j] += W[k, j] * kern * bp[j]
    sol = mp.lu_solve(A, rhs)
    # Also compute Neumann iterate norms (first 6 iterates) to verify uniform convergence
    v_iter = rhs.copy()
    M_op = A - mp.eye(N + 1)
    norms = [max(abs(v_iter[k]) for k in range(N + 1))]
    for _ in range(6):
        v_iter = -(M_op * v_iter)
        norms.append(max(abs(v_iter[k]) for k in range(N + 1)))
    return sol[N], norms, max_K_abs

# Test Cauchy-Riemann holomorphy on sheets 0, 1, 2 inside sector Z (kappa = 0.5):
h = mp.mpf("1e-25")
for sheets, rez, imz, n1, n2 in [
    (0, mp.mpf("2.0"), mp.mpf("0.1"), 24, 32),
    (1, mp.mpf("15.0"), 2 * mp.pi, 40, 52),
    (2, mp.mpf("30.0"), 4 * mp.pi, 52, 64),
]:
    z0 = mp.mpc(rez, imz)
    v0, norms, maxK = solve_spiral_volterra(z0, n_pts=n1)
    # Check convergence in n_pts (n1 vs n2)
    v0_hi, _, _ = solve_spiral_volterra(z0, n_pts=n2)
    disc_err = abs(v0 - v0_hi)
    # Central difference Cauchy-Riemann check:
    vx = (solve_spiral_volterra(z0 + h, n1)[0] - solve_spiral_volterra(z0 - h, n1)[0]) / (2 * h)
    vy = (solve_spiral_volterra(z0 + 1j * h, n1)[0] - solve_spiral_volterra(z0 - 1j * h, n1)[0]) / (2 * h)
    cr_err = abs(vx + 1j * vy) / max(mp.mpf(1), abs(vx))
    print(f"sheet={sheets} (z={float(rez):.1f}+{float(imz):.2f}i, |S-b|={mp.nstr(abs(d*mp.exp(-z0)),4)}): "
          f"|v|={mp.nstr(abs(v0),6)} | disc_err={mp.nstr(disc_err,3)} | CR_err={mp.nstr(cr_err,3)} | "
          f"Neumann[0,3,6]=[{mp.nstr(norms[0],3)}, {mp.nstr(norms[3],3)}, {mp.nstr(norms[6],3)}]")
    assert disc_err < mp.mpf("1e-12"), f"Discretization failed: {disc_err}"
    assert cr_err < mp.mpf("1e-10"), f"Cauchy-Riemann failed: {cr_err}"
    assert norms[6] < mp.mpf("1e-6"), f"Neumann decay failed: {norms[6]}"

# Verify sheet-2 differs from sheet-0 shifted only by Re z (genuine multi-sheet branch!):
v_real, _, _ = solve_spiral_volterra(mp.mpc(30, 0), 28)
v_sh1, _, _ = solve_spiral_volterra(mp.mpc(30, 2 * mp.pi), 28)
# Notice x^alpha changes phase by exp(-2*pi*i*alpha), so at Re z=30 the difference is ~ d^alpha e^{-30*alpha},
# test at Re z=10, Im z = 0 vs 2*pi (still inside sector kappa=0.7):
v_r10, _, _ = solve_spiral_volterra(mp.mpc(10, 0), 28)
v_s10, _, _ = solve_spiral_volterra(mp.mpc(10, 2 * mp.pi), 28)
print(f"Genuine multi-sheet branch check at Re z=10: |v(10+2pi*i) - v(10)| = {mp.nstr(abs(v_s10 - v_r10), 4)} > 0")
assert abs(v_s10 - v_r10) > mp.mpf("1e-25")

print("\n=== 2. Finite Vandermonde extraction & two-level elimination (IX Lemmas 6-7) ===")
# Need high precision so u_j^{M} does not underflow relative to u_j^0 = 1!
mp.mp.dps = 400
# Pick irrational alpha = 4 + sqrt(2)/3, build lattice L up to M = 6:
alpha_hi = mp.mpf(4) + mp.sqrt(2) / 3
M = 6
exps = set(range(M))
for kp in range(1, 3):
    for q in range(0, 2 * M):
        e = kp * alpha_hi + mp.mpf(q) / 2
        if e < M - mp.mpf("0.7"):
            exps.add(e)
exps = sorted(exps)
n_exp = len(exps)
T_thresh = M - mp.mpf("0.65")
min_gap = min(exps[i + 1] - exps[i] for i in range(n_exp - 1))
gap_to_T = T_thresh - exps[-1]
print(f"M={M}: n_exp={n_exp}, min_gap={mp.nstr(min_gap, 5)}, gap_to_T={mp.nstr(gap_to_T, 5)}")

# True coefficients c_i: test recovery with H0 = 600, 1200
H0 = mp.mpf("600")
true_c = [mp.sin(mp.mpf(i + 1)) * mp.mpf("0.1") for i in range(n_exp)]
# Exact remainder R(u) = 100 * u^{T_thresh} + observed noise exp(-H0^2/50)
# Sample at u_j = exp(-H0/8 - j), j = 0..n_exp-1
u_samples = [mp.exp(-H0 / 8 - j) for j in range(n_exp)]
obs = []
for j, uj in enumerate(u_samples):
    val = sum(true_c[i] * (uj ** exps[i]) for i in range(n_exp))
    rem = mp.mpf("100") * (uj ** T_thresh)
    noise = mp.exp(-(H0 ** 2) / 50) * ((-1) ** j)
    obs.append(val + rem + noise)

# Build Vandermonde matrix V_{j, i} = (exp(-exps[i]))^j
V = mp.matrix(n_exp, n_exp)
for j in range(n_exp):
    for i in range(n_exp):
        V[j, i] = mp.exp(-exps[i] * j)
y_vec = mp.matrix(obs)
w_hat = mp.lu_solve(V, y_vec)
rec_c = [w_hat[i] * mp.exp(exps[i] * H0 / 8) for i in range(n_exp)]
max_rec_err = max(abs(rec_c[i] - true_c[i]) for i in range(n_exp))
# Theoretical upper bound: ||V^-1|| * exp(-(T_thresh - max(exps)) * H0 / 8) * 100
V_inv = V ** -1
V_inv_inf = max(sum(abs(V_inv[i, j]) for j in range(n_exp)) for i in range(n_exp))
pred_err = V_inv_inf * mp.mpf("100") * mp.exp(-gap_to_T * H0 / 8)
print(f"H0={int(H0)}: ||V^-1||_inf={mp.nstr(V_inv_inf, 4)} | max_rec_err={mp.nstr(max_rec_err, 4)} | "
      f"bound={mp.nstr(pred_err, 4)}")
assert max_rec_err < pred_err * 2 and max_rec_err < mp.mpf("1e-3")

# Now double H0 to 1200 and verify exponential sharpening of recovery error!
H0_2 = mp.mpf("1200")
u_s2 = [mp.exp(-H0_2 / 8 - j) for j in range(n_exp)]
obs2 = [sum(true_c[i] * (uj ** exps[i]) for i in range(n_exp)) + mp.mpf("100") * (uj ** T_thresh)
        for uj in u_s2]
w_hat2 = mp.lu_solve(V, mp.matrix(obs2))
rec_c2 = [w_hat2[i] * mp.exp(exps[i] * H0_2 / 8) for i in range(n_exp)]
max_rec_err2 = max(abs(rec_c2[i] - true_c[i]) for i in range(n_exp))
print(f"H0={int(H0_2)}: max_rec_err={mp.nstr(max_rec_err2, 4)} (ratio={mp.nstr(max_rec_err2/max_rec_err, 4)})")
assert max_rec_err2 < max_rec_err * mp.mpf("1e-5")

# Negative control: if we put a genuine non-flat coefficient c_bad = 1e-6 at x^{alpha + 1/2}
# and zero elsewhere, does Vandermonde recover it accurately (not swallowing it into noise)?
idx_bad = [i for i, e in enumerate(exps) if abs(e - (alpha_hi + mp.mpf("0.5"))) < mp.mpf("1e-20")][0]
obs_neg = [mp.mpf("1e-6") * (uj ** exps[idx_bad]) + mp.mpf("100") * (uj ** T_thresh) for uj in u_s2]
w_neg = mp.lu_solve(V, mp.matrix(obs_neg))
rec_bad = w_neg[idx_bad] * mp.exp(exps[idx_bad] * H0_2 / 8)
print(f"Negative control (non-flat a_{{1,1}}=1e-6): recovered={mp.nstr(rec_bad, 10)}, "
      f"err={mp.nstr(abs(rec_bad - mp.mpf('1e-6')), 4)}")
assert abs(rec_bad - mp.mpf("1e-6")) < mp.mpf("1e-12")

print("\nALL TEST 5 CHECKS PASSED.")
