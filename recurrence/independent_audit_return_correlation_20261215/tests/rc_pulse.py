#!/usr/bin/env python3
"""Independent checks of the mechanics behind Theorems 9-10 (auditor's own code).

(a) (shape): B_*(y) = int gamma(l) W(l) beta(R(l)) dl is odd, has the sign of y and is
    positive on a subinterval when the time support of gamma is below half the speed gap.
    Note (auditor): for an even UNIMODAL gamma the sign holds for any support width, since
    gamma(s - y/x) >= gamma(s + y/x); the half-gap condition is sufficient, not necessary.
    Control: an even bimodal gamma (mass at +-1.6) gives B_* the wrong sign for some y > 0.
(b) (single): direct orbit integration in the Lane-Emden core with the pulse
    b = (eps d/Q0) gamma((u-u_i)/d) beta(r/d) gives W0 = eps d^2 Q0^-1 (B_* + O(d^2)) and
    W1 - (t-u_i) W0 = O(eps d^3/Q0).
(c) sign step (l.1173-1185): Re int (e^{i a B_*(y)} - 1) e^{-i q y} dy >= c |a| |q| for a < 0, q = dj < 0,
    |q| C3 < pi/2 and |a| = eps |q| rho (kappa small first, then eps small, as the text orders);
    controls: a > 0 reverses the sign; a non-even gamma destroys oddness.
(d) residence bound behind (gaps): for free shear, int_0^T ||Pi_D R U_s h||^2 ds <= (2 Xi/|j|) ||R h||^2
    per angular mode; control: a rigid (x-independent) rotation violates it linearly in T.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

NP = NF = 0


def check(name, ok, info=""):
    global NP, NF
    if ok:
        NP += 1
    else:
        NF += 1
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))
    sys.stdout.flush()


def smooth_bump(t):
    t = np.asarray(t, float)
    out = np.zeros_like(t)
    m = np.abs(t) < 1
    out[m] = np.exp(-1.0 / (1 - t[m] ** 2))
    return out


LS = 0.15                       # gamma support |lambda| < LS
LG = np.linspace(-1, 1, 4001)
GN = np.trapezoid(smooth_bump(LG), LG) * LS


def gamma(lam, shift=0.0, ls=LS):
    return smooth_bump((lam - shift) / ls) / (GN * ls / LS)


def beta(R):                    # smooth, nonnegative, supported strictly in (1,2), positive on (1,2)
    return smooth_bump((R - 1.5) / 0.5)


def Bstar(y_over_x, z, v0=1.0, shift=0.0, ls=LS, gfun=None, lam=None):
    if lam is None:
        lam = np.linspace(-ls + shift, ls + shift, 2001)
    g = gamma(lam, shift, ls) if gfun is None else gfun(lam)
    tau = np.asarray(y_over_x, float)[..., None] + lam
    R = np.sqrt(z / v0 ** 2 + v0 ** 2 * tau ** 2)
    W = v0 ** 2 * tau / R
    return np.trapezoid(g * W * beta(R), lam, axis=-1)


def gamma_bimodal(lam, c=1.6, w=0.15):
    return 0.5 * (gamma(lam, c, w) + gamma(lam, -c, w))


# Lane-Emden n=3 core potential, U - Uc = 3(1 - theta(r)); force F_* = -U'
def lane_emden(n=3.0, rmax=2.5):
    r0 = 1e-4
    sol = solve_ivp(lambda r, y: [y[1], -max(y[0], 0) ** n - 2 * y[1] / r], (r0, rmax),
                    [1 - r0 ** 2 / 6 + n * r0 ** 4 / 120, -r0 / 3 + n * r0 ** 3 / 30],
                    rtol=1e-12, atol=1e-14, dense_output=True)
    rr = np.concatenate([[0.0], np.linspace(r0, rmax, 40001)])
    th = np.concatenate([[1.0], sol.sol(rr[1:])[0]])
    return CubicSpline(rr, 3.0 * (1.0 - th))


DU = lane_emden()


def pulse_run(d, z, tau, amp, ls=LS):
    """Pericentre at time -d*tau (pulse centre u_i = 0). Returns W0, W1 - (t-u_i)W0 with t-u_i = 1."""
    E = 0.5                                   # E - Uc, v0 = 1
    ell = d * d * z
    from scipy.optimize import brentq
    rp = brentq(lambda r: 2 * (E - DU(r)) - ell / r ** 2, 1e-12, 0.5)
    vt = np.sqrt(ell) / rp

    def acc(t, Y, with_pulse):
        x, y_, vx, vy = Y[:4]
        r = np.hypot(x, y_)
        F = -DU(r, 1)
        b = amp * d * gamma(t / d, 0.0, ls) * beta(r / d) if with_pulse else 0.0
        a = (F + b) / r
        w = (x * vx + y_ * vy) / r
        return [vx, vy, a * x, a * y_, w * b, -t * w * b]   # W0, int (u_i - u) w b

    t0 = -d * tau
    tstart = -d * (abs(tau) + ls + 3.0)
    s0 = solve_ivp(lambda t, Y: acc(t, Y, False), (t0, tstart), [rp, 0.0, 0.0, vt, 0.0, 0.0],
                   rtol=1e-12, atol=1e-16, max_step=d / 50) if tstart < t0 else None
    Y0 = s0.y[:, -1] if s0 is not None else np.array([rp, 0.0, 0.0, vt, 0.0, 0.0])
    if s0 is None:
        tstart = t0
    Y0[4:] = 0.0
    s1 = solve_ivp(lambda t, Y: acc(t, Y, True), (tstart, d * (ls + 3.0)), Y0, rtol=1e-12, atol=1e-18,
                   max_step=d / 200)
    W0 = s1.y[4, -1]
    R1 = s1.y[5, -1]
    return W0, R1


def main():
    print("Theorems 9-10 mechanics (auditor); numpy", np.__version__)
    # (a) B_* properties
    z = 0.3
    ys = np.linspace(0.001, 3.0, 600)
    Bp, Bm = Bstar(ys, z), Bstar(-ys, z)
    gap = np.sqrt(max(1 - z, 0))            # |y/x + lambda| >= sqrt(1 - z/v0^2)/v0 where beta(R) > 0
    check("(34) B_* is odd in y", np.max(np.abs(Bp + Bm)) < 1e-12 * max(1, np.abs(Bp).max()),
          "max|B(y)+B(-y)| = %.1e" % np.max(np.abs(Bp + Bm)))
    check("(34) B_* >= 0 for y > 0 when gamma support (%.2f) < half the speed gap (%.3f)" % (LS, gap / 2),
          LS < gap / 2 and Bp.min() >= -1e-14, "min %.2e" % Bp.min())
    pos = ys[Bp > 0.2 * Bp.max()]
    check("(34) B_* uniformly positive on a common subinterval", pos.size > 10,
          "B_* > 0.2 max on y/x in [%.3f, %.3f]" % (pos.min(), pos.max()))
    Bu = Bstar(ys, z, ls=1.2)
    print("   (info) even unimodal gamma with support 1.2 > half gap: min B_*(y>0) = %.3e (sign kept, see docstring)"
          % Bu.min())
    lamb = np.linspace(-1.8, 1.8, 6001)
    Bw = Bstar(ys, z, gfun=gamma_bimodal, lam=lamb)
    check("control: even bimodal gamma (mass at +-1.6): B_* takes the wrong sign for some y > 0",
          Bw.min() < -1e-3 * np.abs(Bw).max(), "min %.3e at y/x=%.3f (max %.3e)" % (Bw.min(), ys[Bw.argmin()], Bw.max()))

    # (b) single pulse: W0 Q0/(eps d^2) - B_* = O(d^2) and the time-weight identity
    amp = 1e-6                                # eps/Q0
    errs = {}
    for d in (0.04, 0.02, 0.01):
        e = []
        w1 = []
        for tau in (-0.9, -0.6, 0.0, 0.45, 0.8, 1.1):
            W0, R1 = pulse_run(d, z, tau, amp)
            pred = Bstar(np.array([tau]), z)[0]
            e.append(abs(W0 / (amp * d * d) - pred))
            w1.append(abs(R1) / (amp * d ** 3))
        errs[d] = (max(e), max(w1))
        print("   d=%.3f  max|W0 Q0/(eps d^2) - B_*| = %.3e  (/d^2 = %.3f)   max|W1-(t-u_i)W0|/(eps d^3/Q0) = %.3f"
              % (d, errs[d][0], errs[d][0] / d ** 2, errs[d][1]))
    ratios = [errs[0.04][0] / errs[0.02][0], errs[0.02][0] / errs[0.01][0]]
    check("(35) W0 = eps d^2 Q0^-1 (B_* + O(d^2)): error/d^2 bounded as d halves",
          max(errs[d][0] / d ** 2 for d in errs) < 5 and min(ratios) > 2.5, "error ratios %s" %
          np.array2string(np.array(ratios), precision=2))
    check("(35) W1 = (t-u_i) W0 + O(eps d^3/Q0)", max(v[1] for v in errs.values()) < 5,
          "max %.3f" % max(v[1] for v in errs.values()))

    # (c) sign lemma
    yy = np.linspace(-3, 3, 6001)
    By = Bstar(yy, z)
    C3 = 3.0
    worst = np.inf
    for eps in (0.1, 0.03, 0.01):
        for rho in (0.5, 1.0, 2.0):
            for q in np.linspace(-0.9 * np.pi / (2 * C3), -0.02, 12):
                a = eps * q * rho                        # alpha < 0, |alpha| ~ eps |dj|
                re = np.trapezoid((np.cos(a * By) - 1) * np.cos(q * yy) + np.sin(a * By) * np.sin(q * yy), yy)
                worst = min(worst, re / (abs(a) * abs(q)))
    check("sign step: Re coefficient >= c |alpha| |dj| > 0 for alpha<0, dj<0, |dj| C3 < pi/2, |alpha| <= 0.2 |dj|",
          worst > 0, "min Re/(|alpha||dj|) = %.4f" % worst)
    re_bad = np.trapezoid(np.sin(0.1 * By) * np.sin(-0.3 * yy), yy)
    check("control: alpha > 0 with dj < 0 reverses the sign of the main term", re_bad < 0, "%.3e" % re_bad)
    Bs = Bstar(yy, z, shift=0.12)
    odd_err = np.max(np.abs(Bs + Bs[::-1]))
    check("control: non-even gamma (shifted by 0.12) breaks the oddness of B_*", odd_err > 1e-3 * np.abs(Bs).max(),
          "max|B(y)+B(-y)| = %.3e" % odd_err)

    # (d) residence bound for free shear, one angular mode j, discrete Fourier in x
    rng = np.random.default_rng(3)
    nx, Lx = 4096, 1.0
    xg = np.linspace(0.5, 0.5 + Lx, nx, endpoint=False)
    chiW = smooth_bump((xg - 1.0) / 0.45)
    freqs = 2 * np.pi * np.fft.fftfreq(nx, d=Lx / nx)
    Xi = 400.0
    # v2 (run 1, logs/rc_pulse.run1_testdesign_fail.log, used white noise: only ~3% of the energy was in the band,
    # so both ratios were trivially small). (gaps) bounds the operator on band inputs: start inside |xi| <= Xi/2;
    # the smooth window chiW spreads the spectrum by only ~2 pi/0.45 << Xi/2.
    coef = (rng.standard_normal(nx) + 1j * rng.standard_normal(nx)) * (np.abs(freqs) <= Xi / 2)
    h = np.fft.ifft(coef)
    f0 = chiW * h
    worst_r = 0.0
    lin = []
    for j in (40, 120, 400):
        T = 3 * 2 * Xi / j
        ss = np.linspace(0, T, 1501)
        tot = 0.0
        tot_rigid = 0.0
        norm0 = np.sum(np.abs(f0) ** 2)
        for s_ in ss:
            fs = np.fft.fft(chiW * h * np.exp(1j * j * s_ * xg))
            tot += np.sum(np.abs(fs[np.abs(freqs) <= Xi]) ** 2) / nx
            fr = np.fft.fft(chiW * h * np.exp(1j * j * s_))
            tot_rigid += np.sum(np.abs(fr[np.abs(freqs) <= Xi]) ** 2) / nx
        tot *= ss[1] - ss[0]
        tot_rigid *= ss[1] - ss[0]
        worst_r = max(worst_r, tot / ((2 * Xi / j) * norm0))
        lin.append(tot_rigid / ((2 * Xi / j) * norm0))
    check("(gaps) residence: time in |xi|<=Xi of mode j under free shear <= 2 Xi/|j| (band input, norm-weighted)",
          worst_r <= 1.02 and worst_r > 0.3, "max ratio %.4f" % worst_r)
    check("control: rigid rotation keeps the band occupied, ratio ~ T/(2Xi/j) = 3", min(lin) > 2,
          np.array2string(np.array(lin), precision=3))
    print("SUMMARY: %d PASS, %d FAIL" % (NP, NF))
    sys.exit(1 if NF else 0)


if __name__ == "__main__":
    main()
