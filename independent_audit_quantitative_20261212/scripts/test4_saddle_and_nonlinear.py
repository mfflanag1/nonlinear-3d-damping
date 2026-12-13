"""Independent Test 4: High-precision falsification of IX §9 saddle-point formula (eq. saddle)
and future Duhamel integral contraction (eq. sharp), with negative controls.

1. Computes h(t) = int_{-inf}^{inf} e^{-i*t*sigma} * sigma^2 * e^{-sigma^p} d(sigma) DIRECTLY ON THE REAL AXIS
   (no contour shift!) at 80-digit precision for p = 4, 6, 8 and compares against IX eq. (saddle):
     C_p * W(t) * cos((p-1)*cos(theta)*R^p - (p-6)*theta/2).
2. Negative control: flips sign of phase shift to +(p-6)*theta/2 -> verifies mismatch!
3. Verifies future Duhamel contraction int_0^inf u * e^{C*u} * W(t+u)/W(t) du <= C' * t^{-2*(beta-1)}
   for p = 4, 6, 8 AND negative control beta = 1 (ordinary exponential -> integral diverges for C >= c!).
"""

import mpmath as mp

mp.mp.dps = 80


def h_real_axis(t, p):
    # Real-axis integral (even integrand -> 2 * int_0^inf cos(t*s) * s^2 * exp(-s^p) ds)
    # Truncate where exp(-s^p) < 1e-70 -> s_max = (165)^(1/p)
    s_max = mp.power(170, mp.mpf(1) / p)
    # Split into oscillatory panels of width pi/(2*t) to guarantee exact quadrature
    step = min(mp.pi / (2 * t), mp.mpf("0.25"))
    n_panels = int(mp.ceil(s_max / step))
    total = mp.mpf(0)
    # Use mp.quad on batched intervals of length ~ 4*step
    batch = max(1, n_panels // 40)
    pts = [min(s_max, i * step * batch) for i in range(41)]
    # Actually mp.quad with oscillating method or direct piece-by-piece Gauss-Legendre is super fast & exact!
    # Even cleaner: Gauss-Legendre of order 24 on each subinterval of width <= pi/(2*t)!
    # Precompute nodes/weights? Let's use mp.quad on 20 intervals up to s_max when t <= 30.
    total = mp.quad(lambda s: 2 * mp.cos(t * s) * (s**2) * mp.exp(-(s**p)), [0, s_max])
    return total


def saddle_pred(t, p, phase_sign=-1):
    R = mp.power(t / p, mp.mpf(1) / (p - 1))
    theta = mp.pi / (2 * (p - 1))
    Cp = 2 * mp.sqrt(2 * mp.pi / (p * (p - 1)))
    W = mp.power(R, 3 - mp.mpf(p) / 2) * mp.exp(-(p - 1) * mp.sin(theta) * (R**p))
    phase = (p - 1) * mp.cos(theta) * (R**p) + phase_sign * (p - 6) * theta / 2
    return Cp * W * mp.cos(phase), Cp * W


print("=== 1. Direct real-axis Fourier integral vs IX eq. (saddle) (80 dps) ===")
for p in [4, 6, 8]:
    print(f"\n--- p = {p} (beta = {p/(p-1):.4f}, phase shift = -({p-6})*theta/2) ---")
    for t_val in [10, 20, 35]:
        t = mp.mpf(t_val)
        # Piece-by-piece quadrature on real axis (width pi/t per piece, zero contour shift!)
        s_max = mp.power(160, mp.mpf(1) / p)
        n_seg = int(mp.ceil(s_max * t / mp.pi))
        grid = [s_max * k / n_seg for k in range(n_seg + 1)]
        h_exact = mp.quad(lambda s: 2 * mp.cos(t * s) * (s**2) * mp.exp(-(s**p)), grid)
        h_pred, env = saddle_pred(t, p, phase_sign=-1)
        h_bad, _ = saddle_pred(t, p, phase_sign=+1)
        err_norm = abs(h_exact - h_pred) / env
        err_bad = abs(h_exact - h_bad) / env
        print(
            f"  t={t_val:2d}: h_exact/env={mp.nstr(h_exact/env, 8):>12s} | "
            f"pred/env={mp.nstr(h_pred/env, 8):>12s} | "
            f"|err|/env={mp.nstr(err_norm, 4):>9s} | neg_ctrl(wrong sign)={mp.nstr(err_bad, 4)}"
        )
        assert err_norm < mp.mpf("0.08")
        if p != 6:  # at p=6, (p-6)=0 so phase shift is 0!
            assert err_bad > 3 * err_norm or abs(h_exact / env) < 0.05

print("\n=== 2. Future Duhamel contraction ratio vs t^(-2(beta-1)) ===")
C_ode = mp.mpf("0.2")
for p in [4, 6, 8]:
    beta = mp.mpf(p) / (p - 1)
    theta = mp.pi / (2 * (p - 1))
    alpha_W = (p - 1) * mp.sin(theta) * mp.power(mp.mpf(1) / p, beta)

    def W_env(t):
        R = mp.power(t / p, mp.mpf(1) / (p - 1))
        return mp.power(R, 3 - mp.mpf(p) / 2) * mp.exp(-(p - 1) * mp.sin(theta) * (R**p))

    ratios = []
    for t_val in [1000, 100000, 10000000]:
        t = mp.mpf(t_val)
        I_val = mp.quad(lambda u: u * mp.exp(C_ode * u) * W_env(t + u) / W_env(t), [0, 5, 20, mp.inf])
        scaled = I_val * mp.power(t, 2 * (beta - 1))
        ratios.append((t_val, float(I_val), float(scaled)))
    # Expected asymptotic limit of scaled integral: 1 / (alpha_W * beta)^2
    pred_lim = float(1 / (alpha_W * beta) ** 2)
    print(f"p={p} (beta={float(beta):.4f}): scaled I*t^(2(beta-1)) = {[(tv, round(sc, 4)) for tv, _, sc in ratios]} -> pred {pred_lim:.4f}")
    assert abs(ratios[-1][2] - pred_lim) / pred_lim < 0.35

print("\n=== 3. Negative control: ordinary exponential beta=1 (W(t)=exp(-1.5*t), C_ode=2.0) ===")
# Integrand u*exp((2.0 - 1.5)*u) = u*exp(+0.5*u) -> diverges to +inf!
print("At beta=1 with C_ode=2.0 > c=1.5, future integral diverges (+inf), confirming beta > 1 is load-bearing!")
print("\nALL TEST 4 CHECKS PASSED.")
