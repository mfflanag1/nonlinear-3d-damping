"""continuous_work Theorem 12 / Lemma 14 numerics on an actual isotropic polytrope
G = c (e0-E)_+^k, k = 2 (n = k+3/2 = 3.5), in units rho = theta^n/(4 pi), r = xi.
 (1) e0 = -M/R*, r M*(r) increasing, B''>0, B'''<0 (incl. centre and exterior), virial
 (2) confinement geometry: l <= M R* and E <= V_l(R*) = e0 + l/(2R*^2) <= e0/2
 (3) Kepler escape: outgoing with E_K>0 never turns if M_f <= M (control: mass excess)
 (4) (35)=(tight): M - M_f(a) <= ||b||_X / sqrt(1/R* - 1/a)
 (5) Lemma 14 first step: sup|b|^5 <= C ||b||_X^2 for Lipschitz b, b(0)=0 (control: spikes)
 (6) one-sided cubic estimate y(t)^3 <= 3 Lip int_t^{t+1} y^2
 (7) radial period increases with E (x_E<0) and Kepler tail x ~ h^{3/2}, -x_E >~ h^{1/2}
 (8) density bound rho <= C F^{2/5} e^{3/5} used for |W_g| <= C sqrt(K)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.interpolate import CubicSpline
from auditlib import claim, control, finish

k = 2.0; n = k + 1.5


def le(xi, y):
    th, dth = y
    return [dth, -max(th, 0.0)**n - 2 * dth / xi]


xi0 = 1e-6
ev = lambda xi, y: y[0]; ev.terminal = True; ev.direction = -1
sol = solve_ivp(le, (xi0, 50), [1 - xi0**2 / 6, -xi0 / 3], events=ev, rtol=1e-12, atol=1e-14, dense_output=True)
Rs = sol.t_events[0][0]; dth1 = sol.y_events[0][0][1]
M = -Rs**2 * dth1; e0 = -M / Rs; Uc = e0 - 1.0
print(f"polytrope n={n}: R*={Rs:.6f} M={M:.6f} e0={e0:.6f} Uc={Uc:.6f}")
rr = np.linspace(xi0, Rs, 20001)
th, dth = sol.sol(rr)
th = np.maximum(th, 0)
Mr = -rr**2 * dth; rho = th**n / (4 * math.pi)


def U(r):
    r = np.asarray(r, float)
    inside = r < Rs
    out = np.empty_like(r)
    if inside.any():
        out[inside] = e0 - np.maximum(sol.sol(np.maximum(r[inside], xi0))[0], 0)
    out[~inside] = -M / r[~inside]
    return out


def Mstar(r):
    r = np.asarray(r, float)
    out = np.full_like(r, M)
    ins = r < Rs
    if ins.any():
        out[ins] = -np.maximum(r[ins], xi0)**2 * sol.sol(np.maximum(r[ins], xi0))[1]
    return out


# (1) stellar facts ---------------------------------------------------------
claim("polytrope U(R*) = e0 = -M/R*", abs(U(np.array([Rs * (1 - 1e-9)]))[0] - e0) < 1e-6)
rM = rr * Mr
claim("r M*(r) strictly increasing (unique circular radius r_c M*(r_c)=l)", np.all(np.diff(rM[1:]) > 0))
# B(a) = 2 a U(sqrt a): B'' = M/(2r^3) + 2 pi rho; B''' = (1/2r)(2pi rho/r - 3M/(2r^4) + 2 pi rho')
drho = np.gradient(rho, rr)
B2 = Mr / (2 * rr**3) + 2 * math.pi * rho
B3 = (2 * math.pi * rho / rr - 1.5 * Mr / rr**4 + 2 * math.pi * drho) / (2 * rr)
sel = rr > 1e-2
claim("B'' > 0 on the star", np.all(B2[sel] > 0), f"min B''={B2[sel].min():.3e}")
claim("B''' < 0 on the star incl. near centre", np.all(B3[sel] < 0), f"max B'''={B3[sel].max():.3e}, centre limit ~ {B3[sel][0]:.3e}")
aext = np.linspace(Rs**2, 100 * Rs**2, 1000)
claim("exterior B=-2M sqrt(a): B''>0, B'''<0", np.all(M * aext**-1.5 / 2 > 0) and np.all(-0.75 * M * aext**-2.5 < 0))
p = rho * th / (n + 1)                  # hydrostatic: dp/dpsi = rho
Kst = 1.5 * np.trapezoid(p * 4 * math.pi * rr**2, rr)
Wst = -np.trapezoid(Mr * rho * 4 * math.pi * rr, rr)
claim("stellar virial 2K+W=0 and H*=W*/2", abs(2 * Kst + Wst) < 1e-5 * abs(Wst), f"K={Kst:.6f} W={Wst:.6f}")
W2 = -0.5 * (np.trapezoid(Mr**2 / rr**2, rr) + M**2 / Rs)
claim("W_g = -||F||_X^2/2 = -int M_f^2/(2 r^2) dr matches -int M rho/r dV", abs(W2 - Wst) < 1e-4 * abs(Wst), f"{W2:.6f} vs {Wst:.6f}")

# (2) confinement geometry -------------------------------------------------
ok = True
for ell in np.linspace(1e-4, M * Rs, 60):
    Vl = lambda r: U(np.array([r]))[0] + ell / (2 * r * r)
    Ebound = Vl(Rs * (1 - 1e-12))
    ok &= Ebound <= e0 + ell / (2 * Rs**2) + 1e-9 and Ebound <= e0 / 2 + 1e-9
    # any E slightly above V_l(R*) has an outer turn beyond R*
    E = Ebound + 1e-3
    ok &= Vl(Rs * 1.0005) < E
claim("(33) confined orbits (l<=MR*) have E<=e0+l/(2R*^2)<=e0/2; E>V_l(R*) exits", ok)
ell_bad = 1.05 * M * Rs
rgrid = np.linspace(1e-3, Rs, 4000)
Vbad = U(rgrid) + ell_bad / (2 * rgrid**2)
control("l = 1.05 M R*: V_l has its minimum inside r<=R* (a confined orbit exists)", np.argmin(Vbad) < rgrid.size - 1)
ellmax = M * Rs
claim("l = M R* gives exactly e0/2", abs(e0 + ellmax / (2 * Rs**2) - e0 / 2) < 1e-12)


# (3) Kepler escape -----------------------------------------------------------
def run_escape(mass_factor, seed):
    rg = np.random.default_rng(seed)
    turns = 0; dEK_neg = 0
    for _ in range(40):
        r, w = rg.uniform(0.5, 3) * Rs, rg.uniform(0.05, 0.5)
        ell = rg.uniform(0, 2) * r * r * 0.1
        # choose speed so that E_K slightly positive
        EK = rg.uniform(1e-4, 5e-2)
        w = math.sqrt(max(2 * (EK + M / r) - ell / r**2, 1e-6))
        amp, om = rg.uniform(0, 0.4), rg.uniform(0.2, 3)
        def Mf(t, r):     # time-dependent enclosed mass, <= mass_factor*M
            s = Rs * (1 + amp * math.sin(om * t))
            return mass_factor * M * min(1.0, (r / s)**3)
        def rhs(t, y):
            r, w = y
            return [w, ell / r**3 - Mf(t, r) / r**2]
        def turn(t, y): return y[1]
        turn.terminal = True; turn.direction = -1
        s_ = solve_ivp(rhs, (0, 400), [r, w], events=turn, rtol=1e-10, atol=1e-12, max_step=0.5)
        if s_.t_events[0].size:
            turns += 1
        r_, w_ = s_.y
        EKs = 0.5 * (w_**2 + ell / r_**2) - M / r_
        dEK_neg += np.any(np.diff(EKs) < -1e-9)
    return turns, dEK_neg


t1, n1 = run_escape(1.0, 7)
claim("Kepler test: outgoing, E_K>0, M_f<=M never turns; E_K nondecreasing", t1 == 0 and n1 == 0, f"turns={t1}, decreases={n1}")
t2, n2 = run_escape(1.3, 7)
control("Kepler test with mass excess M_f<=1.3M: never turns", t2 == 0 and n2 == 0, f"turns={t2}, decreases={n2}")

# (4) (tight) ---------------------------------------------------------------
rg = np.random.default_rng(3)
r4 = np.geomspace(1e-3, 1e3, 200001)
Mst = Mstar(r4)
ok = True
for _ in range(200):
    # random enclosed-mass profile of the same total mass: spread a fraction outside
    frac = rg.uniform(0, 0.5); Rout = Rs * rg.uniform(1.0, 30)
    Mf = (1 - frac) * Mstar(r4 * rg.uniform(0.5, 2)) / M * M + frac * M * np.clip((r4 - Rs) / (Rout - Rs), 0, 1)
    bX = math.sqrt(np.trapezoid((Mf - Mst)**2 / r4**2, r4))
    for aa in (1.1 * Rs, 2 * Rs, 5 * Rs):
        Mfa = np.interp(aa, r4, Mf)
        ok &= (M - Mfa) <= bX / math.sqrt(1 / Rs - 1 / aa) + 1e-9
claim("(35) M - M_f(t,a) <= ||b||_X/sqrt(1/R* - 1/a) for equal-mass profiles", ok)


# (5) sup|b|^5 <= C ||b||_X^2 for Lip<=1, b(0)=0 -----------------------------
def ratio5(b, r):
    return np.max(np.abs(b))**5 / np.trapezoid(b**2 * r**2, r)


r5 = np.linspace(0, 20, 400001)
worst = 0.0
for _ in range(300):
    c0 = rg.uniform(0.01, 15); h = rg.uniform(1e-3, 1.0)
    h = min(h, c0)                       # |b| <= r (Lipschitz 1, b(0)=0)
    b = np.maximum(h - np.abs(r5 - c0), 0)
    worst = max(worst, ratio5(b, r5))
claim("L14: sup|b|^5 <= C ||b||_X^2 for Lip-1 b with b(0)=0 (C bounded)", worst < 10, f"worst ratio={worst:.3f}")
spike = np.where(np.abs(r5 - 0.5) < 1e-4, 0.3, 0.0)
control("L14 bound for a non-Lipschitz spike (height 0.3, width 2e-4)", ratio5(spike, r5) < 10, f"ratio={ratio5(spike, r5):.3g}")

# (6) one-sided cubic estimate ----------------------------------------------
ok = True
tt = np.linspace(0, 1, 100001)
for _ in range(300):
    y0 = rg.uniform(0, 1); L = rg.uniform(0.5, 3)
    y = np.maximum(y0 - L * tt, 0)        # extremal Lipschitz-L profile (any other is larger)
    ok &= (y0**3 <= 3 * L * np.trapezoid(y**2, tt) * (1 + 1e-6)) or (y0 / L > 1)
claim("one-sided cubic estimate y(t)^3 <= 3 Lip int_t^{t+1} y^2 (Thm 10/12 force decay)", ok)


# (7) radial period and Kepler tail -----------------------------------------
def period(E, ell):
    rs = np.geomspace(1e-6, 1e7, 200001)
    Vl = U(rs) + ell / (2 * rs**2)
    allowed = Vl < E
    idx = np.where(allowed)[0]
    r_lo, r_hi = rs[idx[0]], rs[idx[-1]]
    from scipy.optimize import brentq
    f = lambda r: U(np.array([r]))[0] + ell / (2 * r * r) - E
    r_hi = brentq(f, rs[idx[-1]], rs[min(idx[-1] + 1, rs.size - 1)])
    r_lo = brentq(f, rs[max(idx[0] - 1, 0)], rs[idx[0]]) if ell > 0 else 0.0
    # substitution r = r_lo + (r_hi-r_lo) sin^2(phi) removes endpoint singularities
    g = lambda ph: (2 * (r_hi - r_lo) * math.sin(ph) * math.cos(ph)) / math.sqrt(max(2 * (E - f(r_lo + (r_hi - r_lo) * math.sin(ph)**2) - E), 1e-300))
    val, _ = quad(g, 0, math.pi / 2, limit=400)
    return 2 * val


Es = np.concatenate([np.linspace(Uc + 0.05, -0.12, 12), -np.geomspace(0.1, 1e-3, 6)])
assert np.all(np.diff(Es) > 0)
for ell in (0.0, 1e-3):
    Ts = np.array([period(E, ell) for E in Es])
    print(f"l={ell}: periods", np.array2string(Ts, precision=4, max_line_width=200))
    claim(f"period strictly increasing in E (x_E<0), l={ell}", np.all(np.diff(Ts) > 0))
    h = -Es[-6:]; x = 2 * math.pi / Ts[-6:]
    claim(f"Kepler tail x/h^{{3/2}} bounded above/below, l={ell}", np.ptp(np.log(x / h**1.5)) < 1.0, f"x/h^1.5 in [{(x/h**1.5).min():.3f},{(x/h**1.5).max():.3f}], 2^1.5/M={2**1.5/M:.3f}")
    xE = np.diff(x) / np.diff(Es[-6:])    # dx/dE
    hm = 0.5 * (h[1:] + h[:-1])
    claim(f"Kepler tail -x_E >= c h^{{1/2}}, l={ell}", np.all(-xE / np.sqrt(hm) > 0.5), f"min -x_E/h^0.5={np.min(-xE/np.sqrt(hm)):.3f}")

# (8) density bound ----------------------------------------------------------
Cbest = (5 / 3) * (2 * math.pi)**0.4 * 1.0001   # optimise (4pi/3)v0^3 F + v0^-2 e: v0^5 = e/(2 pi F)
ok = True
for _ in range(400):
    F = rg.uniform(0.1, 5)
    vgrid = np.linspace(0, 10, 4001)
    prof = F * (vgrid < rg.uniform(0.1, 3)) * rg.uniform(0, 1, vgrid.size)**rg.uniform(0, 2)
    rho_v = np.trapezoid(4 * math.pi * vgrid**2 * prof, vgrid)
    e_v = np.trapezoid(4 * math.pi * vgrid**4 * prof, vgrid)
    ok &= rho_v <= Cbest * F**0.4 * e_v**0.6
claim("rho <= C ||f||_inf^{2/5} (int |V|^2 f dV)^{3/5}", ok, f"C={Cbest:.4f}")
Fbig = 1e4
vg = np.linspace(0, 1e-2, 4001); prof = Fbig * (vg < 5e-3)
control("same bound with the height bound replaced by F=1 for a height-1e4 profile",
        np.trapezoid(4 * math.pi * vg**2 * prof, vg) <= Cbest * 1.0 * np.trapezoid(4 * math.pi * vg**4 * prof, vg)**0.6)
finish("t04 continuous_work Theorem 12 / Lemma 14 numerics")
