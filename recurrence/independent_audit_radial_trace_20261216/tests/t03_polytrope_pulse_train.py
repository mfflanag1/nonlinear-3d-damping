"""T03  Theorem 9 (Sec 7.1) on real Lane-Emden polytropes, independent implementation.
Units: G=1, rho_c=1/(4 pi); then U = e0 - theta(r) inside, rho = theta^n/(4pi), M(r) = -r^2 theta'(r),
n = k + 3/2.  Checks:
 (a) chart claims: B'' = (g + theta^n)/2 > 0 and strictly decreasing (B''' < 0); T(E,0) increasing in E.
 (b) one pulse: dE = -2 eps u(E)^2 d^2 q + O(d^4)  (residual log-slope ~ 4), also at l = d^2 z > 0,
     and outgoing pericenter shift q_out - q = O(d^2).  NEG: non-even chi breaks the kick law at O(d^2).
 (c) symplectic Euler preserves L = kappa Q^2 + lambda P^2 - h lambda kappa Q P exactly.
     NEG: non-symplectic (forward) Euler does not.
 (d) full train (diameter): synchronized particles gain ~ a0 n_* d^2; a far-off particle does not;
     NEG: a clock without the energy ramp gives no sustained gain.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline

ok_all = True
def check(name, ok, detail=''):
    global ok_all
    ok_all &= bool(ok)
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + detail) if detail else ''), flush=True)
def nc(name, detected, detail=''):
    global ok_all
    ok_all &= bool(detected)
    print(('DETECTED ' if detected else 'MISSED   ') + name + (('  ' + detail) if detail else ''), flush=True)

class Star:
    def __init__(self, n):
        self.n = n
        x0 = 1e-4
        y0 = [1 - x0**2 / 6 + n * x0**4 / 120, -x0 / 3 + n * x0**3 / 30]
        def rhs(x, y): return [y[1], -max(y[0], 0.0) ** n - 2 * y[1] / x]
        ev = lambda x, y: y[0]; ev.terminal = True; ev.direction = -1
        sol = solve_ivp(rhs, (x0, 200.0), y0, rtol=1e-12, atol=1e-14, events=ev, dense_output=True)
        self.R = sol.t_events[0][0]
        r = np.linspace(x0, self.R, 40001)
        th, dth = sol.sol(r)
        r = np.concatenate([[0.0], r]); th = np.concatenate([[1.0], th]); dth = np.concatenate([[0.0], dth])
        g = np.where(r > 0, -dth / np.where(r > 0, r, 1), 1 / 3); g[0] = 1 / 3
        self.th = CubicSpline(r, th); self.gin = CubicSpline(r, g)
        self.M = -self.R**2 * dth[-1]
        self.e0 = -self.M / self.R; self.Uc = self.e0 - 1.0
    def U(self, r):
        r = np.abs(r)
        return np.where(r <= self.R, self.e0 - self.th(np.minimum(r, self.R)), -self.M / np.maximum(r, 1e-300))
    def g(self, r):   # M(r)/r^3, force = -g(r) * Y
        r = np.abs(r)
        return np.where(r <= self.R, self.gin(np.minimum(r, self.R)), self.M / np.maximum(r, 1e-300) ** 3)
    def rho(self, r):
        r = np.abs(r)
        return np.where(r <= self.R, np.maximum(self.th(np.minimum(r, self.R)), 0) ** self.n, 0.0) / (4 * np.pi)
    def rmax(self, E):
        return brentq(lambda r: float(self.U(r)) - E, 1e-12, 50 * self.R)
    def T0(self, E):   # radial period center->center for l=0
        rm = self.rmax(E)
        f = lambda s: 2 * rm * s / np.sqrt(max(2 * (E - float(self.U(rm * (1 - s * s)))), 1e-300))
        return 2 * quad(f, 0, 1, epsabs=1e-13, epsrel=1e-12, limit=200)[0]

stars = {}
for k in (1.5, 2.0, 3.0):
    st = Star(k + 1.5); stars[k] = st
    print(f'k={k} n={k + 1.5}: R*={st.R:.5f} M={st.M:.5f} e0={st.e0:.5f} Uc={st.Uc:.5f}', flush=True)
    check(f'k={k}: Uc < e0 < e0/2 < 0', st.Uc < st.e0 < st.e0 / 2 < 0)
    r = np.linspace(1e-3, 3 * st.R, 30001)
    Bpp = 0.5 * (st.g(r) + 4 * np.pi * st.rho(r))     # M/(2r^3) + 2 pi rho
    dB = np.diff(Bpp)
    check(f'k={k}: B\'\'>0 on (0,3R*]', Bpp.min() > 0, f'min {Bpp.min():.3e}')
    check(f'k={k}: B\'\' strictly decreasing on (0,3R*] (B\'\'\'<0)', dB.max() < 0, f'max diff {dB.max():.2e}')
    Es = np.linspace(st.Uc + 0.02 * (st.e0 - st.Uc), st.e0 - 1e-3 * abs(st.e0), 25)
    Ts = np.array([st.T0(E) for E in Es])
    check(f'k={k}: T(E,0) strictly increasing on the interior band', np.all(np.diff(Ts) > 0), f'T from {Ts[0]:.4f} to {Ts[-1]:.4f}')
    Tc = np.pi / np.sqrt(1 / 3)        # central harmonic radial (center-to-center) period: pi/omega, omega^2=g(0)
    check(f'k={k}: T(E,0) -> pi/sqrt(g(0)) as E -> Uc', abs(st.T0(st.Uc + 1e-6) - Tc) < 1e-3 * Tc, f'{st.T0(st.Uc + 1e-6):.6f} vs {Tc:.6f}')

st = stars[2.0]
# ---------------- (b) one pulse ----------------
def chi_even(tau):
    out = np.zeros_like(np.asarray(tau, float)); m = np.abs(tau) < 1
    out[m] = np.exp(-1 / (1 - np.asarray(tau)[m] ** 2)); return out / 0.4439938161680794
check('chi normalisation int chi = 1', abs(quad(lambda x: float(chi_even(np.array([x]))[0]), -1, 1)[0] - 1) < 1e-10)
def chi_shift(tau): return chi_even(np.asarray(tau) - 0.3) * (np.abs(np.asarray(tau) - 0.3) < 1)

def planar_rhs(eps, d, chi, s0=0.0):
    def f(t, y):
        x1, x2, v1, v2 = y; r = np.hypot(x1, x2)
        a = -float(st.g(r)) + 2 * eps * float(chi(np.array([(t - s0) / d]))[0])
        return [v1, v2, a * x1, a * x2]
    return f
def stellar_rhs(t, y):
    x1, x2, v1, v2 = y; r = np.hypot(x1, x2); a = -float(st.g(r)); return [v1, v2, a * x1, a * x2]
def energy(y): return 0.5 * (y[2] ** 2 + y[3] ** 2) + float(st.U(np.hypot(y[0], y[1])))

def one_pulse(E, q, d, eps, z=0.0, chi=chi_even):
    l = d * d * z
    if l == 0: bp, up = 0.0, np.sqrt(2 * (E - st.Uc))
    else:
        h = lambda b: 0.5 * l / b**2 + float(st.U(b)) - E     # pericenter radius
        bp = brentq(h, 1e-14, 0.5); up = np.sqrt(l) / bp
    y_peri = [0.0, bp, up, 0.0]
    tp = d * q
    back = solve_ivp(stellar_rhs, (tp, -2 * d), y_peri, rtol=1e-12, atol=1e-15, method='DOP853')
    y0 = back.y[:, -1]
    fwd = solve_ivp(planar_rhs(eps, d, chi), (-2 * d, 2 * d), y0, rtol=1e-12, atol=1e-15, method='DOP853', max_step=d / 40)
    y1 = fwd.y[:, -1]
    dE = energy(y1) - E
    # extrapolated outgoing pericenter (minimum of r along stellar flow backward from +2d)
    ev = lambda t, y: y[0] * y[2] + y[1] * y[3]; ev.direction = 0
    bk = solve_ivp(stellar_rhs, (2 * d, -2 * d), y1, rtol=1e-12, atol=1e-15, method='DOP853', events=ev)
    tout = bk.t_events[0][0] if len(bk.t_events[0]) else np.nan
    return dE, tout / d

eps = 0.05
estar = st.Uc + 0.3 * (st.e0 - st.Uc)
u2 = 2 * (estar - st.Uc); kap = 2 * eps * u2
for z in (0.0, 0.5):
    res = []
    ds = (0.04, 0.02, 0.01, 0.005)
    for d in ds:
        worst = 0.0; worst_q = 0.0
        for q in (-0.7, -0.2, 0.3, 0.8):
            dE, qout = one_pulse(estar, q, d, eps, z=z)
            worst = max(worst, abs(dE + kap * d * d * q)); worst_q = max(worst_q, abs(qout - q))
        res.append((d, worst, worst_q))
        print(f'  z={z} d={d}: max|dE + kappa d^2 q| = {worst:.3e} (kappa d^2 = {kap * d * d:.3e}); max|q_out-q| = {worst_q:.3e}', flush=True)
    sl = np.polyfit(np.log([r[0] for r in res]), np.log([r[1] for r in res]), 1)[0]
    slq = np.polyfit(np.log([r[0] for r in res]), np.log([r[2] for r in res]), 1)[0]
    check(f'Thm9 (kick) residual is O(d^4) at z={z} (log-slope >= 3.6)', sl >= 3.6, f'slope {sl:.2f}')
    check(f'Thm9 q_out - q = O(d^2) at z={z} (log-slope >= 1.8)', slq >= 1.8, f'slope {slq:.2f}')
# negative control: shifted (non-even) chi -> extra -2 eps u^2 d^2 <tau> term
d = 0.01; q = 0.3
dE, _ = one_pulse(estar, q, d, eps, chi=chi_shift)
nc('Thm9 non-even chi breaks dE = -kappa d^2 q at order d^2', abs(dE + kap * d * d * q) > 0.2 * kap * d * d * 0.3, f'resid/(kappa d^2)={abs(dE + kap * d * d * q) / (kap * d * d):.3f}')

# ---------------- (c) discrete map invariant ----------------
rng = np.random.default_rng(7)
h = 0.1; kp = 0.07; lm = 1.3
Lf = lambda Q, P: kp * Q * Q + lm * P * P - h * lm * kp * Q * P
Q, P = 0.2, 0.05; L0 = Lf(Q, P); drift = 0.0
for _ in range(20000):
    P = P - h * kp * Q; Q = Q + h * lm * P
    drift = max(drift, abs(Lf(Q, P) - L0) / L0)
check('Thm9 symplectic step preserves L exactly (2e4 steps)', drift < 1e-10, f'rel drift {drift:.2e}')
check('Thm9 L positive definite iff h^2 kappa lambda < 4', (h * lm * kp) ** 2 - 4 * kp * lm < 0)
Q, P = 0.2, 0.05; L0 = Lf(Q, P)
for _ in range(20000):
    Pn = P - h * kp * Q; Q = Q + h * lm * P; P = Pn
nc('Thm9 forward (non-symplectic) Euler does NOT preserve L', abs(Lf(Q, P) - L0) / L0 > 1.0, f'L/L0={Lf(Q, P) / L0:.3e}')

# ---------------- (d) full train on the diameter ----------------
def train(d, eps, a0, delta, q0, p0, ramp=True):
    nstar = int(delta / d**2)
    e = lambda n: estar + (a0 * n * d * d if ramp else 0.0)
    s = 0.0
    E0 = e(0) + d**1.5 * p0
    y = [0.0, 0.0, 0.0, 0.0]
    # place particle at its stellar center passage s0 + d q0 moving +x  (diameter: x-axis)
    u0 = np.sqrt(2 * (E0 - st.Uc)); yp = [0.0, 0.0, u0, 0.0]
    back = solve_ivp(stellar_rhs, (d * q0, -2 * d), yp, rtol=1e-11, atol=1e-14, method='DOP853')
    y = back.y[:, -1]; t = -2 * d
    Es = []
    for n in range(nstar):
        sol = solve_ivp(planar_rhs(eps, d, chi_even, s0=s), (t, s + 2 * d), y, rtol=1e-11, atol=1e-14, method='DOP853', max_step=d / 30)
        y = sol.y[:, -1]; t = s + 2 * d; Es.append(energy(y))
        s_next = s + st.T0(e(n + 1))
        sol = solve_ivp(stellar_rhs, (t, s_next - 2 * d), y, rtol=1e-11, atol=1e-14, method='DOP853')
        y = sol.y[:, -1]; t = s_next - 2 * d; s = s_next
    return np.array(Es), E0, nstar

d = 0.04; delta = 0.2; a0 = 0.1 * kap
print(f'  train: d={d} n_*={int(delta / d**2)} eps={eps} a0={a0:.4f} a0/kappa={a0 / kap:.3f}', flush=True)
target = a0 * int(delta / d**2) * d * d
gains = {}
for lab, q0, p0, ramp in (('sync', -a0 / kap, 0.0, True), ('sync+', -a0 / kap + 0.08, 0.0, True),
                         ('far', 0.85, 0.0, True), ('noramp', -a0 / kap, 0.0, False)):
    Es, E0, ns = train(d, eps, a0, delta, q0, p0, ramp)
    gains[lab] = Es[-1] - E0
    print(f'  {lab:7s}: final gain {gains[lab]:+.5f}  (target a0 n_* d^2 = {target:.5f}); min/max running gain {Es.min() - E0:+.5f}/{Es.max() - E0:+.5f}', flush=True)
check('Thm9 synchronized particle gains a0 n_* d^2 (within 15%)', abs(gains['sync'] / target - 1) < 0.15, f'{gains["sync"] / target:.3f}')
check('Thm9 nearby particle in the ellipse also gains (within 25%)', abs(gains['sync+'] / target - 1) < 0.25, f'{gains["sync+"] / target:.3f}')
# Run 1 had a mis-specified control here ("q0=0.85 does not follow the ramp"): with the quadratic profile
# valid along the whole path the reduced map is globally elliptic, so that particle legitimately follows the
# ramp with a large oscillation (gain 1.51x).  Replaced by a quantitative test of the paper's reduced map:
# E+ = E - kappa(E) d^2 q ; q' = q + (T(E+,0) - T(e_{n+1},0))/d   (q_out = q + O(d^2) dropped).
nc('Thm9 clock WITHOUT energy ramp gives no sustained gain (NEG)', abs(gains['noramp']) < 0.3 * target, f'{gains["noramp"] / target:.3f}')
def reduced(q0, p0, period_feedback=True):
    ns = int(delta / d**2); E = estar + d**1.5 * p0; q = q0; E0 = E
    for n in range(ns):
        Ep = E - 2 * eps * 2 * (E - st.Uc) * d * d * q
        en1 = estar + a0 * (n + 1) * d * d
        if period_feedback: q = q + (st.T0(Ep) - st.T0(en1)) / d
        E = Ep
    return E - E0
for lab, q0 in (('sync', -a0 / kap), ('sync+', -a0 / kap + 0.08), ('far', 0.85)):
    pred = reduced(q0, 0.0)
    check(f'Thm9 reduced map (linear)/(linear2) predicts full-ODE gain [{lab}] within 0.1*target', abs(pred - gains[lab]) <= 0.1 * target, f'ODE {gains[lab]:+.6f} map {pred:+.6f}')
pred_bad = reduced(0.85, 0.0, period_feedback=False)
nc('Thm9 reduced map WITHOUT the T_E period feedback mispredicts the far particle (NEG)', abs(pred_bad - gains['far']) > 0.5 * target, f'ODE {gains["far"]:+.6f} map(no T_E) {pred_bad:+.6f}')

print('\nRESULT', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
