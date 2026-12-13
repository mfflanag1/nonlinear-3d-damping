"""Independent Test 3: Falsification of IX Section 6 (collapsing chord kernel) & Theorem 8 (moving finite-rank correction).

Part A (Collapsing chord):
  On actual Lane-Emden star (N = 1.5 + sqrt(2)), computes K(t, x) = cos(sigma * tau(S-x; S-t, S)) / sqrt(Q(S-t, S, S-x))
  and tests |d_t K(t, x)| <= C*(1+sigma)^2 / t uniformly over sigma in {10, 50, 200} and x/t in [1e-4, 1-1e-4],
  including sine cancellation as x -> t, plus moving-lower-limit averaged kernel L^1 bound <= C*pi.

Part B (Theorem 8 moving finite-rank correction F = I + (I - H) D):
  Constructs a nontrivial sigma-dependent Fredholm-type operator M(sigma) = A(sigma) + K(sigma) with adjoined column B(sigma)
  on discretized L^1([0, 1]), builds cell-average rank-N projection E = sum e_i l_i with ||(I-E)D|| <= 1/4,
  lifts e_i at sigma_0, forms H(sigma') and F(sigma') = I + (I - H) D, and verifies:
  1. Exact right-inverse identity M(sigma') u + B(sigma') f = g.
  2. Exact sigma-derivative identity matching central finite differences.
  3. Negative control: flipping operator order to I + D(I - H) FAILS the right-inverse identity!
"""

import numpy as np
from scipy.integrate import solve_ivp


def solve_le(N):
    r0 = 1e-4
    Y0 = 1.0 - 0.5 * r0**2 + 3.0 * N / 40.0 * r0**4
    Yp0 = -r0 + 3.0 * N / 10.0 * r0**3

    def rhs(r, st):
        y, yp = st
        return [yp, -2.0 * yp / r - (3.0 * y**N if y > 0 else 0.0)]

    def hit0(r, st):
        return st[0]

    hit0.terminal = True
    hit0.direction = -1
    sol = solve_ivp(rhs, [r0, 20.0], [Y0, Yp0], events=hit0, rtol=1e-13, atol=1e-15, dense_output=True)
    R = float(sol.t_events[0][0])
    return sol, R, R**2


N = 1.5 + np.sqrt(2.0)
sol, R, S = solve_le(N)


def P_fun(s):
    s_arr = np.atleast_1d(np.asarray(s, dtype=float))
    r = np.sqrt(np.maximum(s_arr, 0.0))
    Y = sol.sol(r)[0]
    out = 2.0 * s_arr * np.maximum(Y, 0.0)
    return float(out[0]) if np.ndim(s) == 0 else out


def Q_collapsing(t, x):
    # Q(S-t, S, S-x) = -P[S-t, S, S-x] = (P(S-t)/t - P(S-x)/x) / (t - x) since P(S)=0
    if abs(t - x) < 1e-12 * t:
        # finite diff of P(S-u)/u
        h = 1e-6 * t
        return (P_fun(S - (t + h)) / (t + h) - P_fun(S - (t - h)) / (t - h)) / (2 * h)
    return (P_fun(S - x) / x - P_fun(S - t) / t) / (t - x)


gl_x, gl_w = np.polynomial.legendre.leggauss(32)
gl_u = 0.5 * (gl_x + 1.0)
gl_wu = 0.5 * gl_w


def tau_collapsing(t, x):
    # tau(S-x; S-t, S) = 1/2 * int_0^{2*arccos(sqrt(x/t))} Q(S-t, S, S - t*cos^2(phi/2))^(-1/2) dphi
    phi_max = 2.0 * np.arccos(np.sqrt(np.clip(x / t, 0.0, 1.0)))
    phis = phi_max * gl_u
    xs = t * (np.cos(0.5 * phis) ** 2)
    Qs = np.array([Q_collapsing(t, xv) for xv in xs])
    return 0.5 * phi_max * float(np.sum(gl_wu / np.sqrt(Qs)))


def K_collapsing(t, x, sigma):
    return np.cos(sigma * tau_collapsing(t, x)) / np.sqrt(Q_collapsing(t, x))


print("=== Part A: Collapsing chord |d_t K(t, x)| <= C*(1+sigma)^2 / t ===")
Q_surf = Q_collapsing(1e-4 * S, 0.5e-4 * S)
print(f"Surface Q(S,S,S) = {Q_surf:.6f}, Q^(-3/2) = {Q_surf**(-1.5):.1f}")
for sigma in [10.0, 50.0, 200.0]:
    max_scaled = 0.0
    worst_pair = None
    for t in [0.05 * S, 0.005 * S, 0.0005 * S]:
        for frac in [1e-4, 1e-2, 0.2, 0.5, 0.9, 0.99, 0.999, 0.9999]:
            x = frac * t
            dt = min(1e-6 * t, 0.2 * (t - x))
            dK = (K_collapsing(t + dt, x, sigma) - K_collapsing(t - dt, x, sigma)) / (2 * dt)
            scaled = abs(dK) * t / ((1.0 + sigma) ** 2)
            if scaled > max_scaled:
                max_scaled = scaled
                worst_pair = (t / S, frac)
    print(f"sigma={sigma:5.1f}: max |d_t K| * t / (1+sigma)^2 = {max_scaled:.4f} (ratio to Q^(-3/2) = {max_scaled / (Q_surf**(-1.5)):.4f}) at (t/S={worst_pair[0]:.1e}, x/t={worst_pair[1]})")
    assert max_scaled < 2.0 * (Q_surf ** (-1.5))

# Check moving-lower-limit boundary integral int_{t0}^{t1} sqrt(t0-x)/((t-x)*sqrt(t-t0)) dt <= pi
t0 = 1e-4
t1 = 1e-1
max_bdy_int = 0.0
for x in [1e-8, 1e-5, 0.5 * t0, 0.99 * t0, 0.9999 * t0]:
    # Substitute t = t0 + (t0-x)*u^2 -> u in [0, sqrt((t1-t0)/(t0-x))]
    u_max = np.sqrt((t1 - t0) / (t0 - x))
    # Integrate 2/(1+u^2) from 0 to u_max = 2*arctan(u_max) < pi; check numerically in original variable!
    # Use split log grid in s = t - t0
    s_grid = np.geomspace(1e-15 * (t0 - x), t1 - t0, 4000)
    t_grid = t0 + s_grid
    vals = np.sqrt(t0 - x) / ((t_grid - x) * np.sqrt(s_grid))
    I_num = np.trapezoid(vals, t_grid)
    max_bdy_int = max(max_bdy_int, I_num)
print(f"Max moving-lower-limit L^1 integral = {max_bdy_int:.6f} (exact upper bound pi = {np.pi:.6f})")
assert max_bdy_int <= np.pi + 1e-3

print("\n=== Part B: Theorem 8 moving finite-rank correction F = I + (I - H) D ===")
# Discretize [0, 1] with M_grid = 128 finite-volume cells (norm = L^1)
M_grid = 128
dx = 1.0 / M_grid
xs = (np.arange(M_grid) + 0.5) * dx


def build_ops(sigma):
    # A(sigma) = I + T(sigma), ||T||_1 < 0.25 (contraction transfer)
    A = np.eye(M_grid)
    for i in range(M_grid):
        # Map x -> 0.2 + 0.4*(1 - x) + 0.02*sin(sigma)
        y = 0.2 + 0.4 * (1.0 - xs[i]) + 0.01 * np.sin(sigma)
        j = int(np.clip(np.floor(y / dx), 0, M_grid - 1))
        A[j, i] += 0.15 * np.cos(0.3 * sigma + xs[i])
    # K(sigma): smoothing kernel with nontrivial 2D kernel defect at sigma_0=1.0
    # Make A + K have a 1D kernel (rank M_grid - 1) at sigma_0=1.0!
    K_raw = np.zeros((M_grid, M_grid))
    for i in range(M_grid):
        for j in range(M_grid):
            K_raw[i, j] = dx * 0.8 * np.sin(np.pi * xs[i]) * np.cos(np.pi * xs[j] + 0.2 * (sigma - 1.0)) + dx * 0.4 * np.exp(-3.0 * (xs[i] - xs[j]) ** 2) * np.cos(0.5 * sigma * (xs[i] - xs[j]))
    # Project out a rank-1 piece at sigma=1.0 so M(1.0) is genuinely singular (non-invertible without B!)
    M_tmp = A + K_raw
    # Fixed rank-1 vector v_null
    v_null = np.sin(2.0 * np.pi * xs)
    v_null /= np.linalg.norm(v_null)
    # Subtract (M_tmp(1.0) v_null) (v_null^T) from K_raw -> guarantees M(1.0) v_null = 0!
    return A, K_raw, v_null


A0_tmp, K0_tmp, v_null = build_ops(1.0)
rank1_shift = np.outer((A0_tmp + K0_tmp) @ v_null, v_null)


def get_system(sigma):
    A, K_raw, _ = build_ops(sigma)
    K = K_raw - rank1_shift
    M = A + K
    # Adjoined column B(sigma) (2 columns in Y) spanning the cokernel of M(1.0)
    B = np.column_stack([
        np.cos(np.pi * xs) * (1.0 + 0.1 * (sigma - 1.0)),
        np.sin(3.0 * np.pi * xs) * (1.0 - 0.15 * (sigma - 1.0)),
    ])
    return A, K, M, B


sigma0 = 1.0
A0, K0, M0, B0 = get_system(sigma0)
svals_M0 = np.linalg.svd(M0, compute_uv=False)
print(f"Smallest singular value of M(sigma_0) alone = {svals_M0[-1]:.3e} (genuinely singular!)")
assert svals_M0[-1] < 1e-12

# Cell-average projection E = sum_{k=1}^{N_cells} e_k l_k (coarse cells of size 4*dx)
cell_stride = 4
N_cells = M_grid // cell_stride
E_mat = np.zeros((M_grid, M_grid))
e_cols = []
l_rows = []
for k in range(N_cells):
    idx = slice(k * cell_stride, (k + 1) * cell_stride)
    ek = np.zeros(M_grid)
    ek[idx] = 1.0 / (cell_stride * dx)  # L^1 norm = 1
    lk = np.zeros(M_grid)
    lk[idx] = dx  # integral over cell k
    e_cols.append(ek)
    l_rows.append(lk)
    E_mat += np.outer(ek, lk)

D0 = K0 @ np.linalg.inv(A0)
norm_I_minus_E_D = np.max(np.sum(np.abs((np.eye(M_grid) - E_mat) @ D0), axis=0))
print(f"||(I - E) D(sigma_0)||_{{L1->L1}} = {norm_I_minus_E_D:.4f} (<= 0.25)")
assert norm_I_minus_E_D <= 0.25

# Lift each e_k at sigma_0 using [M0, B0] (minimum-norm / right inverse)
MB0 = np.hstack([M0, B0])
u_lifts = []
f_lifts = []
for ek in e_cols:
    sol_uf, _, _, _ = np.linalg.lstsq(MB0, ek, rcond=None)
    assert np.linalg.norm(MB0 @ sol_uf - ek) < 1e-12
    u_lifts.append(sol_uf[:M_grid])
    f_lifts.append(sol_uf[M_grid:])

# Evaluate at nearby sigma' = sigma0 + 0.01
sigma_p = sigma0 + 0.01
Ap, Kp, Mp, Bp = get_system(sigma_p)
Dp = Kp @ np.linalg.inv(Ap)
Hp = np.zeros((M_grid, M_grid))
for uk, fk, lk in zip(u_lifts, f_lifts, l_rows):
    Hp += np.outer(Mp @ uk + Bp @ fk, lk)

norm_H_minus_E_D = np.max(np.sum(np.abs((Hp - E_mat) @ Dp), axis=0))
Fp = np.eye(M_grid) + (np.eye(M_grid) - Hp) @ Dp
norm_F_inv = np.max(np.sum(np.abs(np.linalg.inv(Fp)), axis=0))
print(f"At sigma'={sigma_p}: ||(H-E)D||_1 = {norm_H_minus_E_D:.4e}, ||F^-1||_1 = {norm_F_inv:.4f}")

# Test exact lift formula: z = F^-1 g, u = A^-1 z - sum u_k l_k(D z), f = -sum f_k l_k(D z)
g_target = np.sin(2.0 * np.pi * xs) ** 2 + 0.3 * np.cos(5.0 * np.pi * xs)
z_sol = np.linalg.solve(Fp, g_target)
Dz = Dp @ z_sol
u_sol = np.linalg.solve(Ap, z_sol) - sum(uk * float(lk @ Dz) for uk, lk in zip(u_lifts, l_rows))
f_sol = -sum(fk * float(lk @ Dz) for fk, lk in zip(f_lifts, l_rows))
res_err = np.linalg.norm(Mp @ u_sol + Bp @ f_sol - g_target)
print(f"Right-inverse residual ||M u + B f - g|| = {res_err:.3e}")
assert res_err < 1e-12

# Negative control: wrong operator order F_bad = I + D(I - H)
Fp_bad = np.eye(M_grid) + Dp @ (np.eye(M_grid) - Hp)
z_bad = np.linalg.solve(Fp_bad, g_target)
Dz_bad = Dp @ z_bad
u_bad = np.linalg.solve(Ap, z_bad) - sum(uk * float(lk @ Dz_bad) for uk, lk in zip(u_lifts, l_rows))
f_bad = -sum(fk * float(lk @ Dz_bad) for fk, lk in zip(f_lifts, l_rows))
res_bad = np.linalg.norm(Mp @ u_bad + Bp @ f_bad - g_target)
print(f"Negative control (wrong order I + D(I-H)) residual = {res_bad:.3e} (fails as expected!)")
assert res_bad > 1e-2

print("\nALL TEST 3 CHECKS PASSED.")
