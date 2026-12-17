"""T4: periodic_revision bridge lemma (periodic_revision/paper/main.tex l.495-587).
Direct integration, in OUTER coordinates, of  W' = M/r^2, M' = 4 pi r^2 R(r,W;p)  with the primary law
f_c = D^{3/2} mu^2 G((E-C)/D) and the inner connector f_in = tau g0(1 - 2E/S_- + l/S_-^2).
(a) tau=0: W = C + D V(mu D r), M(r_m) = M_star/mu;  (b) finite-difference Jacobian in (C,mu) vs the lemma's matrix;
(c) tau>0: Newton solve of the 2x2 match along a smooth target branch, positivity of enclosed mass;
(d) lift formula (harm) of Lemma 1 (l.240-246) by direct velocity quadrature; (e) ||d_e F_ball||^2 = 4 pi (l.1049-1054)."""
import numpy as np, sys
from scipy.integrate import solve_ivp, quad, dblquad
from scipy.special import exp1
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import Poly, gl, report, summary

k = 2.0; P = Poly(k); n = P.n
Mstar = P.M; Rst = P.R
def Vphys(r):   # central-relative potential of the (non-normalised) star: V(0)=0
    return np.where(r < Rst, 1 - P.y(r), 1 - P.e0 - P.M / np.maximum(r, 1e-300))
delta = 0.05; Sm = 1 - 2 * delta; rm = 0.5
gx, gw = np.polynomial.legendre.leggauss(48)
def G1(a):      # int_0^a exp(-1/y) dy
    a = np.maximum(a, 1e-300)
    return a * np.exp(-1 / a) - exp1(1 / a)
def rho_in(r, w, tau):
    """int f_in dv with argument 1 - 2w/S - v_r^2/S - (S - r^2) v_perp^2 / S^2 (paper l.519-522); perp integral done analytically."""
    if tau == 0: return 0.0
    top = Sm - 2 * w
    if top <= 0: return 0.0
    vmax = np.sqrt(top); vr = vmax * gx; ww = vmax * gw
    a = 1 - 2 * w / Sm - vr**2 / Sm
    return tau * (np.pi * Sm**2 / (Sm - r**2)) * np.sum(ww * G1(a))
def integrate(C, mu, tau, D, pref_pow=2.0, dense=False):
    def rhs(r, Y):
        W, M = Y
        yv = 1 - (W - C) / D                                     # LE variable of the rescaled primary
        rc = D**3 * mu**pref_pow * max(yv, 0.0)**n / (4 * np.pi)  # int f_c dv = D^3 mu^2 rho_phys((W-C)/D)
        return [M / r**2, 4 * np.pi * r**2 * (rc + rho_in(r, W, tau))]
    r0 = 1e-7 / D
    rho0 = D**3 * mu**pref_pow / (4 * np.pi) + rho_in(0.0, C, tau)
    Y0 = [C + 4 * np.pi * rho0 * r0**2 / 6, 4 * np.pi * rho0 * r0**3 / 3]
    sol = solve_ivp(rhs, [r0, rm], Y0, method='DOP853', rtol=1e-12, atol=1e-14, dense_output=dense, max_step=rm / 50)
    return sol if dense else sol.y[:, -1]

D = 40.0
report('geometry: rescaled stellar edge strictly inside r_m', Rst / D < rm, f'R/D={Rst/D:.4f} < {rm}')
mu0 = 1.03; C0 = -D * 1.9
W1, M1 = integrate(C0, mu0, 0.0, D)
Wex = C0 + D * float(Vphys(mu0 * D * rm)); Mex = Mstar / mu0
report('(a) tau=0: W(r_m) = C + D V(mu D r_m)', abs(W1 - Wex) < 1e-7 * abs(Wex), f'ode={W1:.9f} formula={Wex:.9f}')
report('(a) tau=0: M(r_m) = M*/mu', abs(M1 - Mex) < 1e-8, f'ode={M1:.10f} formula={Mex:.10f}')
Wc, Mc = integrate(C0, mu0, 0.0, D, pref_pow=1.0)
report('control: prefactor mu (not mu^2) still gives M=M*/mu', abs(Mc - Mex) < 1e-6, f'ode={Mc:.8f} formula={Mex:.8f}', control=True)
# (b) Jacobian
def jac(C, mu, tau, h=1e-5):
    a = (integrate(C + h * abs(C), mu, tau, D) - integrate(C - h * abs(C), mu, tau, D)) / (2 * h * abs(C))
    b = (integrate(C, mu + h, tau, D) - integrate(C, mu - h, tau, D)) / (2 * h)
    return np.array([[a[0], b[0]], [a[1], b[1]]])
J = jac(C0, mu0, 0.0)
Vp = Mstar / (mu0 * D * rm)**2
Jex = np.array([[1.0, D**2 * rm * Vp], [0.0, -Mstar / mu0**2]])
report('(b) Jacobian at zero bridge = [[1, D^2 r_m V\'(mu D r_m)],[0, -M*/mu^2]]', np.abs(J - Jex).max() < 2e-5, f'FD={np.round(J,6).tolist()} lemma={np.round(Jex,6).tolist()}')
report('(b) upper-right entry = M*/(mu^2 r_m) (vacuum mass)', abs(Jex[0, 1] - Mstar / (mu0**2 * rm)) < 1e-12, f'{Jex[0,1]:.8f}')
report('(b) det = -M*/mu^2 != 0', abs(np.linalg.det(J) + Mstar / mu0**2) < 1e-4, f'det FD={np.linalg.det(J):.6f}')
Jw = np.array([[1.0, 0.0], [0.0, +Mstar / mu0**2]])
report('control: Jacobian with + sign and no off-diagonal', np.abs(J - Jw).max() < 2e-5, 'wrong matrix', control=True)
# (c) positive bridge: targets on a smooth branch through the tau=0 match, Newton from (C0,mu0)
a1, a2 = 700.0, 400.0   # v2: targets move O(1e3 tau); v1 used tau up to 8e-3, which at D=40 adds mass ~10 (not a small bridge)
ok = True; rows = []
prev = np.array([C0, mu0])
for tau in (0.0, 1e-6, 2e-6, 4e-6):
    tgt = np.array([Wex + a1 * tau, Mex + a2 * tau]); p = prev.copy()
    for it in range(8):
        F = integrate(p[0], p[1], tau, D) - tgt
        if np.abs(F).max() < 1e-10: break
        p = p - np.linalg.solve(jac(p[0], p[1], tau), F)
    res = np.abs(integrate(p[0], p[1], tau, D) - tgt).max()
    sol = integrate(p[0], p[1], tau, D, dense=True)
    rr = np.linspace(1e-4, rm, 400); Mr = sol.sol(rr)[1]; Wr = sol.sol(rr)[0]
    edge = p[0] + D * 1.0     # primary cut off where (W-C)/D >= 1
    ok &= res < 1e-9 and Mr.min() > 0 and np.all(np.diff(Wr) > 0) and Wr[-1] > edge
    rows.append((tau, p[0] - C0, p[1] - mu0, res, it)); prev = p
report('(c) local branch (C(tau),mu(tau)) exists for small tau>=0; M>0, W increasing, primary cut off before r_m', ok,
       '; '.join(f'tau={t:g}: dC={a:+.3e} dmu={b:+.3e} res={r:.0e} newton={i}' for t, a, b, r, i in rows))
dC = [x[1] for x in rows]; dm = [x[2] for x in rows]
lin = abs(dC[2] / dC[1] - 2) < 0.05 and abs(dm[2] / dm[1] - 2) < 0.05
report('(c) branch is differentiable at tau=0 (doubling tau doubles the shift)', lin, f'ratios {dC[2]/dC[1]:.4f}, {dm[2]/dm[1]:.4f}')
# bridge density is smooth/positive at the centre and even in r (no central mass term)
r_s = np.array([0.0, 0.01, 0.02]); vals = [rho_in(x, -5.0, 1.0) for x in r_s]
report('connector density regular at r=0 (function of r^2)', abs((vals[2] - vals[0]) / (vals[1] - vals[0]) - 4) < 0.05, f'[rho(2h)-rho(0)]/[rho(h)-rho(0)]={(vals[2]-vals[0])/(vals[1]-vals[0]):.4f} (4 for even)')
# direct 3D check of the reduced connector density (argument of g0 as rewritten in the lemma)
def rho_direct(r, w):
    f = lambda vp, vr: 2 * np.pi * vp * np.exp(-1 / max(1 - 2 * (w + 0.5 * (vr**2 + vp**2)) / Sm + r**2 * vp**2 / Sm**2, 1e-300)) \
        if 1 - 2 * (w + 0.5 * (vr**2 + vp**2)) / Sm + r**2 * vp**2 / Sm**2 > 0 else 0.0
    vm = np.sqrt((Sm - 2 * w) * Sm / (Sm - r**2)) * 1.001
    return dblquad(f, -np.sqrt(Sm - 2 * w), np.sqrt(Sm - 2 * w), 0, vm, epsabs=1e-9, epsrel=1e-9)[0]
rd, rq = rho_direct(0.3, -0.4), rho_in(0.3, -0.4, 1.0)
report('connector density: raw law 1-2E/S+l/S^2 vs lemma rewrite', abs(rd - rq) < 1e-5 * rq, f'direct={rd:.8f} reduced={rq:.8f}')
# (d) lift formula (harm)
Pl = lambda H, l: np.exp(-((H - 1.0) / 0.2)**2 - ((l - 0.8) / 0.25)**2)
s = 1.1
lhs = dblquad(lambda l, w: (np.pi / s) * Pl(0.5 * (s + w * w + l / s), l), -3, 3, 0, 4, epsabs=1e-10, epsrel=1e-10)[0]
def inner(lmb, weight=True):
    th, wth = gl(0, np.pi, 80)                    # y = cos(theta), dgamma = dtheta/pi
    y = np.cos(th); t = s + lmb * y
    if weight: return np.sum(wth * Pl(t, t * t - lmb**2)) / np.pi
    yy, wy = gl(-1, 1, 80); t = s + lmb * yy
    return np.sum(wy * Pl(t, t * t - lmb**2)) / 2    # uniform average instead of arcsine
rhs_ = (4 * np.pi**2 / np.sqrt(s)) * quad(lambda L: L * inner(L), 0, 3, epsabs=1e-11, epsrel=1e-11)[0]
rhs_c = (4 * np.pi**2 / np.sqrt(s)) * quad(lambda L: L * inner(L, False), 0, 3, epsabs=1e-11, epsrel=1e-11)[0]
report('(d) velocity integral of P(H,l) = (4 pi^2/sqrt s) int lambda M_lambda[...](s) d lambda', abs(lhs - rhs_) < 1e-6 * lhs, f'direct={lhs:.9f} formula={rhs_:.9f}')
report('control: uniform average instead of arcsine measure', abs(lhs - rhs_c) < 1e-6 * lhs, f'direct={lhs:.6f} wrong={rhs_c:.6f}', control=True)
# (e) translation derivative of the unit-ball field
ins = 4 * np.pi / 3
out = quad(lambda r: r**-4, 1, np.inf)[0] * 2 * np.pi * quad(lambda c: 1 + 3 * c * c, -1, 1)[0]
report('(e) ||d_e F_ball||_2^2 = 4 pi  (coefficient 2 sqrt(pi))', abs(ins + out - 4 * np.pi) < 1e-9, f'{ins+out:.9f} vs {4*np.pi:.9f}')
summary()
