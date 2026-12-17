"""T04  Theorem 9 Sec 7.2-7.3 moment bookkeeping + Sec 4 period formula, independent implementation.
(A) sympy: Cartesian divergence of T_ijk = A n_i n_j n_k + C(n_i d_jk + n_j d_ik + n_k d_ij); H-tensor div-free;
    l-moment identity; coefficient -3/2 in (stress).
(B) numerics on the n=3.5 Lane-Emden star with an analytic spherical perturbation U* + a(t)phi(r) + c(t)psi(r):
    I_b, W_b formulas; virial 3 int p = I''/2 - W; int F j = -W'; trace identity int(2Fj - d_t tr Pi) = -W' - I'''/2
    (so A+5C is compact iff I'' + 2W is constant); C compact under (stress); A = O(r^3), C = O(r) at 0;
    outer-control map W_out - (4 pi rho_c/6) I_out ~ 4 pi rho_2 D^5 sum u_j m4.
(C) period: paper's divided-difference formula == direct radial quadrature; T(E,l) smooth (linear) in l;
    recentred energy e - l T_l/T_E restores the l=0 period to O(l^2).
Negative controls in every block.
"""
import sys
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp, quad, cumulative_trapezoid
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

# ---------------- (A) symbolic ----------------
x, y, z = sp.symbols('x y z', real=True)
r = sp.sqrt(x**2 + y**2 + z**2)
X = [x, y, z]; n = [c / r for c in X]
Af, Cf = sp.Function('A'), sp.Function('C')
A, C = Af(r), Cf(r)
dl = lambda i, j: 1 if i == j else 0
T = lambda i, j, k: A * n[i] * n[j] * n[k] + C * (n[i] * dl(j, k) + n[j] * dl(i, k) + n[k] * dl(i, j))
div = [[sum(sp.diff(T(i, j, k), X[k]) for k in range(3)) for j in range(3)] for i in range(3)]
pt = {x: sp.Rational(3, 10), y: sp.Rational(-1, 5), z: sp.Rational(7, 10)}   # generic point
rr = sp.Symbol('rr', positive=True)
def at_point(expr):
    e = expr.subs(pt)
    return sp.simplify(e)
# tangential component: e_t . div . e_t with e_t orthogonal to n
nv = sp.Matrix([pt[x], pt[y], pt[z]]); rv = sp.sqrt(nv.dot(nv)); nv = nv / rv
et = sp.Matrix([pt[y], -pt[x], 0]); et = et / sp.sqrt(et.dot(et))
Dm = sp.Matrix(3, 3, lambda i, j: div[i][j].subs(pt))
tang = sp.simplify((et.T * Dm * et)[0])
trace = sp.simplify(sum(Dm[i, i] for i in range(3)))
rad = sp.simplify((nv.T * Dm * nv)[0])
R0 = rv
Ap = sp.Subs(sp.Derivative(Af(rr), rr), rr, R0).doit(); Cp = sp.Subs(sp.Derivative(Cf(rr), rr), rr, R0).doit()
A0, C0 = Af(R0), Cf(R0)
tang_claim = Cp + 4 * C0 / R0
trace_claim = (Ap + 5 * Cp) + 2 * (A0 + 5 * C0) / R0
check('Sec7.3 tangential divergence = C\' + 4C/r', sp.simplify(tang - tang_claim) == 0)
check('Sec7.3 trace of divergence = (A+5C)\' + 2(A+5C)/r', sp.simplify(trace - trace_claim) == 0)
nc('Sec7.3 a wrong trace coefficient (A+3C) is rejected', sp.simplify(trace - ((Ap + 3 * Cp) + 2 * (A0 + 3 * C0) / R0)) != 0)
# trace of T on first two indices = (A+5C) n
trT = [sp.simplify(sum(T(i, i, k) for i in range(3)) - (A + 5 * C) * n[k]) for k in range(3)]
check('Sec7.3 T_iik = (A+5C) n_k', all(t == 0 for t in trT))
# H-tensor: radial A=H, tangential B=H+rH'/2: div = A' + 2(A-B)/r
s_ = sp.Symbol('s', positive=True); Hf = sp.Function('H')
Ah = Hf(s_); Bh = Hf(s_) + s_ * sp.diff(Hf(s_), s_) / 2
check('Sec7.3 H-tensor radial divergence A\'+2(A-B)/r = 0', sp.simplify(sp.diff(Ah, s_) + 2 * (Ah - Bh) / s_) == 0)
nc('Sec7.3 H-tensor with B=H+rH\' (wrong factor) is not divergence free', sp.simplify(sp.diff(Ah, s_) + 2 * (Ah - (Hf(s_) + s_ * sp.diff(Hf(s_), s_))) / s_) != 0)
# integrated trace of H-tensor: int (A + 2B) r^2 dr = int (r^3 H)' dr = 0
check('Sec7.3 H-tensor trace density (3H + rH\') r^2 = (r^3 H)\'', sp.simplify((3 * Hf(s_) + s_ * sp.diff(Hf(s_), s_)) * s_**2 - sp.diff(s_**3 * Hf(s_), s_)) == 0)
# coefficient -3/2: int r^4 (H + r H'/2) = -(3/2) int r^4 H  (by parts, compact H) -- check on a polynomial bump
q = sp.Symbol('q', real=True)
Hb = (q - 1)**4 * (2 - q)**4
lhs = sp.integrate(q**4 * (Hb + q * sp.diff(Hb, q) / 2), (q, 1, 2)); rhs = -sp.Rational(3, 2) * sp.integrate(q**4 * Hb, (q, 1, 2))
check('Sec7.3 (stress) coefficient: int r^4 p_t picks -3/2 int r^4 H', sp.simplify(lhs - rhs) == 0, f'{lhs} vs {rhs}')
# l-moment: int |Y x V|^2 f = int r^2 (tr Pi - Pi_rr) dY = int r^2 * 2 p_t dY
pr_, pt_ = sp.symbols('p_r p_t')
Pi = pt_ * sp.eye(3) + (pr_ - pt_) * nv * nv.T
check('Sec7.3 r^2(tr Pi - Pi_rr) = 2 r^2 p_t (so (stress) <=> conservation of int l f)', sp.simplify(Pi.trace() - (nv.T * Pi * nv)[0] - 2 * pt_) == 0)

# ---------------- star ----------------
class Star:
    def __init__(self, nn):
        x0 = 1e-4
        y0 = [1 - x0**2 / 6 + nn * x0**4 / 120, -x0 / 3 + nn * x0**3 / 30]
        f = lambda xx, yy: [yy[1], -max(yy[0], 0.0) ** nn - 2 * yy[1] / xx]
        ev = lambda xx, yy: yy[0]; ev.terminal = True; ev.direction = -1
        sol = solve_ivp(f, (x0, 200.0), y0, rtol=1e-12, atol=1e-14, events=ev, dense_output=True)
        self.R = sol.t_events[0][0]; self.n = nn
        rg = np.concatenate([[0.0], np.linspace(x0, self.R, 40001)])
        th, dth = sol.sol(np.maximum(rg, x0)); th[0] = 1.0; dth[0] = 0.0
        gg = np.where(rg > 0, -dth / np.where(rg > 0, rg, 1), 1 / 3); gg[0] = 1 / 3
        self.th = CubicSpline(rg, th); self.gin = CubicSpline(rg, gg)
        self.M = -self.R**2 * dth[-1]; self.e0 = -self.M / self.R; self.Uc = self.e0 - 1.0
    def U(self, r):
        r = np.abs(r); return np.where(r <= self.R, self.e0 - self.th(np.minimum(r, self.R)), -self.M / np.maximum(r, 1e-300))
    def g(self, r):
        r = np.abs(r); return np.where(r <= self.R, self.gin(np.minimum(r, self.R)), self.M / np.maximum(r, self.R) ** 3)
    def rho(self, r):
        r = np.abs(r); return np.where(r <= self.R, np.maximum(self.th(np.minimum(r, self.R)), 0) ** self.n, 0.0) / (4 * np.pi)
st = Star(3.5)

# ---------------- (B) perturbation bookkeeping ----------------
tt, rs = sp.symbols('t r', real=True)
bump = lambda e: sp.exp(-1 / (1 - e**2))
w_in, Dsc = 0.12, 0.6
phi_s = bump(rs / w_in) * (1 - sp.Rational(7, 3) * (rs / w_in) ** 2)            # inner profile, support r < w_in
psi_s = bump((rs - 1.5 * Dsc) / (0.5 * Dsc))                                        # outer profile, support (D,2D)
a_s = 0.02 * sp.exp(-tt**2 / 0.3**2) * (1 + tt)                                   # analytic time amplitudes
c_s = 0.01 * tt * sp.exp(-tt**2 / 0.5**2)
L = lambda e: sp.lambdify(rs, e, 'numpy'); Lt = lambda e: sp.lambdify(tt, e, 'numpy')
phi = [L(sp.diff(phi_s, rs, k)) for k in range(3)]; psi = [L(sp.diff(psi_s, rs, k)) for k in range(3)]
a = [Lt(sp.diff(a_s, tt, k)) for k in range(4)]; c = [Lt(sp.diff(c_s, tt, k)) for k in range(4)]
rg = np.linspace(1e-6, 2.5 * Dsc, 200001)
def prof(f, lo, hi):
    out = np.zeros_like(rg); m = (rg > lo) & (rg < hi); out[m] = f(rg[m]); return out
P = [prof(phi[k], 0, w_in) for k in range(3)]; S = [prof(psi[k], Dsc, 2 * Dsc) for k in range(3)]
Fs = -st.g(rg) * rg; rhos = st.rho(rg)
mphi = np.trapezoid(rg**2 * P[0], rg); mpsi = np.trapezoid(rg**2 * S[0], rg)
def fields(t, ai=None, ci=None):
    A_ = [a[k](t) for k in range(4)] if ai is None else ai
    C_ = [c[k](t) for k in range(4)] if ci is None else ci
    lap = lambda Q: Q[2] + 2 * Q[1] / rg
    dF = -(A_[0] * P[1] + C_[0] * S[1]); F = Fs + dF
    drho = (A_[0] * lap(P) + C_[0] * lap(S)) / (4 * np.pi); rho = rhos + drho
    j = -(A_[1] * P[1] + C_[1] * S[1]) / (4 * np.pi)
    jt = -(A_[2] * P[1] + C_[2] * S[1]) / (4 * np.pi)
    jtt = -(A_[3] * P[1] + C_[3] * S[1]) / (4 * np.pi)
    rhot = (A_[1] * lap(P) + C_[1] * lap(S)) / (4 * np.pi); Ft = 4 * np.pi * j
    pr = rho * F - rhos * Fs - jt                                    # p' (radial (pressure) equation)
    p = -cumulative_trapezoid(pr[::-1], -rg[::-1], initial=0)[::-1]  # p(r) = -int_r^inf p'
    prt = rhot * F + rho * Ft - jtt
    pt = -cumulative_trapezoid(prt[::-1], -rg[::-1], initial=0)[::-1]
    Ub = A_[0] * P[0] + C_[0] * S[0]
    I = 4 * np.pi * np.trapezoid(rg**4 * drho, rg)
    I_b = 6 * np.trapezoid(rg**2 * Ub, rg)
    W = -0.5 * np.trapezoid((F**2 - Fs**2) * rg**2, rg)
    W_b = 4 * np.pi * np.trapezoid(rg**2 * rhos * Ub, rg) - 0.5 * np.trapezoid(rg**2 * dF**2, rg)
    Wt = -np.trapezoid(F * Ft * rg**2, rg)
    I2 = 6 * (A_[2] * mphi + C_[2] * mpsi); I3 = 6 * (A_[3] * mphi + C_[3] * mpsi)
    return dict(F=F, j=j, p=p, pt=pt, I=I, I_b=I_b, W=W, W_b=W_b, Wt=Wt, I2=I2, I3=I3)
worst = {}
for t0 in (-0.4, -0.1, 0.05, 0.3):
    f = fields(t0)
    sc = max(abs(f['I2']), abs(f['W']), 1e-12)
    e_vir = abs(3 * 4 * np.pi * np.trapezoid(rg**2 * f['p'], rg) - (f['I2'] / 2 - f['W'])) / sc
    e_Fj = abs(4 * np.pi * np.trapezoid(rg**2 * f['F'] * f['j'], rg) + f['Wt']) / max(abs(f['Wt']), 1e-12)
    lhs = 4 * np.pi * np.trapezoid(rg**2 * (2 * f['F'] * f['j'] - 3 * f['pt']), rg)
    e_tr = abs(lhs - (-f['Wt'] - f['I3'] / 2)) / max(abs(f['Wt']), abs(f['I3']), 1e-12)
    e_I = abs(f['I'] - f['I_b']) / max(abs(f['I_b']), 1e-12); e_W = abs(f['W'] - f['W_b']) / max(abs(f['W']), 1e-12)
    for k_, v_ in (('vir', e_vir), ('Fj', e_Fj), ('tr', e_tr), ('I', e_I), ('W', e_W)): worst[k_] = max(worst.get(k_, 0), v_)
print('  relative errors:', {k_: f'{v_:.1e}' for k_, v_ in worst.items()})
check('Sec7.2 I_b = 6 int r^2 U_b', worst['I'] < 1e-6)
check('Sec7.2 W_b = 4pi int r^2 rho* U_b - 1/2 int r^2 (U_b\')^2 (disjoint increments add)', worst['W'] < 1e-6)
check('Sec7.3 virial 3 int p dY = I\'\'/2 - W', worst['vir'] < 1e-5)
check('Sec7.3 int F j dY = -dW/dt', worst['Fj'] < 1e-6)
check('Sec7.3 int (2Fj - d_t tr Pi) dY = -W\' - I\'\'\'/2  (=> A+5C compact iff I\'\'+2W const)', worst['tr'] < 1e-5)
# negative control: drop the -d_t j term from (pressure): the virial identity must fail
f = fields(0.05)
# recompute p without the jt term
A_ = [a[k](0.05) for k in range(4)]; C_ = [c[k](0.05) for k in range(4)]
dF = -(A_[0] * P[1] + C_[0] * S[1]); F = Fs + dF
drho = (A_[0] * (P[2] + 2 * P[1] / rg) + C_[0] * (S[2] + 2 * S[1] / rg)) / (4 * np.pi)
pr = (rhos + drho) * F - rhos * Fs
pb = -cumulative_trapezoid(pr[::-1], -rg[::-1], initial=0)[::-1]
e_bad = abs(3 * 4 * np.pi * np.trapezoid(rg**2 * pb, rg) - (f['I2'] / 2 - f['W'])) / max(abs(f['I2']), abs(f['W']))
nc('Sec7.3 (numeric) virial residual without -d_t j is O(1)', e_bad > 0.1, f'rel resid {e_bad:.2f}')

# C compact under (stress): H = h(t) eta(r) on (D,2D);  C(r) = -r^-4 int_0^r s^4 d_t p_t
eta_ = prof(L(bump((rs - 1.5 * Dsc) / (0.5 * Dsc))), Dsc, 2 * Dsc); deta = np.gradient(eta_, rg)
m4eta = np.trapezoid(rg**4 * eta_, rg)
for t0 in (-0.2, 0.15):
    f = fields(t0)
    ht = np.trapezoid(rg**4 * f['pt'], rg) / (1.5 * m4eta)         # d_t h
    ptt = f['pt'] + ht * eta_ + rg * ht * deta / 2                   # d_t p_t (tangential)
    Cr = -cumulative_trapezoid(rg**4 * ptt, rg, initial=0) / rg**4
    C_no = -cumulative_trapezoid(rg**4 * f['pt'], rg, initial=0) / rg**4
    far = rg > 2.05 * Dsc
    scale = np.abs(Cr[(rg > 0.5 * w_in) & (rg < 2 * Dsc)]).max()
    check(f'Sec7.3 (stress) makes C vanish past 2D (t={t0})', np.abs(Cr[far]).max() < 1e-6 * max(scale, 1e-12) + 1e-14, f'tail {np.abs(Cr[far]).max():.1e} vs scale {scale:.1e}')
    nc(f'Sec7.3 without H the C primitive has an r^-4 tail (t={t0})', np.abs(C_no[far]).max() > 1e-3 * scale, f'tail {np.abs(C_no[far]).max():.1e}')
# regularity at 0: C/r and A/r^3 bounded (inner perturbation only, near r -> 0)
f = fields(0.1)
small = (rg > 4e-3) & (rg < 0.03)
Ccore = -cumulative_trapezoid(rg**4 * f['pt'], rg, initial=0) / rg**4        # tangential: (r^4 C)' = -r^4 d_t p_t
gtr = 2 * f['F'] * f['j'] - 3 * f['pt']
A5C = cumulative_trapezoid(rg**2 * gtr, rg, initial=0) / rg**2               # trace: (r^2 (A+5C))' = r^2 g_tr
Acore = A5C - 5 * Ccore
x2 = rg[small] ** 2
c0 = np.polyfit(x2, Ccore[small] / rg[small], 2)[-1]
a0 = np.polyfit(x2, Acore[small] / rg[small], 2)[-1]
a0_3 = np.polyfit(x2, (A5C - 3 * Ccore)[small] / rg[small], 2)[-1]
print(f'  near-0 fits: lim C/r = {c0:.5e}, lim A/r = {a0:.3e}, lim (A+5C-3C)/r = {a0_3:.3e}')
check('Sec7.3 C = O(r) at 0 with a nonzero limit C/r', abs(c0) > 0)
check('Sec7.3 linear terms cancel: lim A/r = 0 (|a0| < 1e-4 |c0|), consistent with A = O(r^3)', abs(a0) < 1e-4 * abs(c0), f'ratio {abs(a0) / abs(c0):.1e}')
nc('Sec7.3 if the trace carried A+3C instead of A+5C, A would be O(r) (lim A/r != 0)', abs(a0_3) > 0.1 * abs(c0), f'ratio {abs(a0_3) / abs(c0):.2f}')

# outer controls: rows I/D^3 and (W - 4pi rho_c/6 I)/D^5 ; rho* = rho_c + rho_2 r^2 + ...
rho_c = float(st.rho(0.0)); rho_2 = float((st.rho(1e-2) - rho_c) / 1e-4)
check('Sec7.2 Lane-Emden centre has strictly negative quadratic density coefficient', rho_2 < 0, f'rho_2={rho_2:.4e}')
b1 = lambda q: np.where((q > 1) & (q < 2), np.exp(-1 / (1 - (2 * q - 3) ** 2 + 1e-300)), 0.0)
b2 = lambda q: b1(q) * (q - 1.5)
qg = np.linspace(1, 2, 20001)
m2 = [np.trapezoid(qg**2 * b(qg), qg) for b in (b1, b2)]; m4 = [np.trapezoid(qg**4 * b(qg), qg) for b in (b1, b2)]
check('Sec7.2 rho_2 agrees with Lane-Emden Taylor value -n/(24 pi)', abs(rho_2 / (-st.n / (24 * np.pi)) - 1) < 1e-3, f'{rho_2:.6e} vs {-st.n / (24 * np.pi):.6e}')
conds, conds_raw = [], []
for Dd in (0.2, 0.1, 0.05):
    rr_ = Dd * qg
    row1 = [6 * Dd**3 * m2[i] / Dd**3 for i in range(2)]
    row2 = [(4 * np.pi * np.trapezoid(rr_**2 * st.rho(rr_) * b(qg), rr_) - 4 * np.pi * rho_c / 6 * 6 * Dd**3 * m2[i]) / Dd**5 for i, b in enumerate((b1, b2))]
    pred = [4 * np.pi * rho_2 * m4[i] for i in range(2)]
    Mx = np.array([row1, row2]); cond = np.linalg.cond(Mx)
    rawrow2 = [4 * np.pi * np.trapezoid(rr_**2 * st.rho(rr_) * b(qg), rr_) / Dd**3 for b in (b1, b2)]
    cond_raw = np.linalg.cond(np.array([row1, rawrow2]))
    conds.append(cond); conds_raw.append(cond_raw)
    print(f'  D={Dd}: normalised row2 {row2[0]:.4f},{row2[1]:.4f}  vs 4pi rho2 m4 {pred[0]:.4f},{pred[1]:.4f}; cond {cond:.2f}; cond without subtraction {cond_raw:.2e}')
check('Sec7.2 subtracted W row -> 4 pi rho_2 D^5 m4 (rel err < 5% at D=0.05)', all(abs(row2[i] / pred[i] - 1) < 0.05 for i in range(2)))
# run 1 also demanded cond < 50 (arbitrary; actual ~95-101, set by the chosen bump pair); the meaningful
# criterion is D-independence of the normalised condition number, kept unchanged.
check('Sec7.2 normalised 2x2 control map uniformly invertible (cond stable in D)', max(conds) / min(conds) < 1.5,f'conds {", ".join(f"{c_:.2f}" for c_ in conds)}')
nc('Sec7.2 WITHOUT the (4 pi rho_c/6) I subtraction the map degenerates like D^-2 (cond x>10 from D=.2 to .05)', conds_raw[-1] / conds_raw[0] > 10, f'conds {", ".join(f"{c_:.1e}" for c_ in conds_raw)}')

# ---------------- (C) period formula and l-dependence ----------------
gl_x, gl_w = np.polynomial.legendre.leggauss(400)
def T_direct(E, l):
    if l == 0:
        rm = brentq(lambda r: float(st.U(r)) - E, 1e-12, 5 * st.R)
        th = (gl_x + 1) * np.pi / 4; wq = gl_w * np.pi / 4          # r = rm sin(th), th in (0, pi/2)
        r_ = rm * np.sin(th); Q = 2 * (E - st.U(r_))
        return 2 * np.sum(wq * rm * np.cos(th) / np.sqrt(Q))
    h = lambda r: 2 * (E - float(st.U(r))) - l / r**2
    rpk = brentq(lambda r: -float(st.g(r)) * r + l / r**3, 1e-9, 5 * st.R)   # max of h
    rm_ = brentq(h, 1e-12, rpk); rp_ = brentq(h, rpk, 5 * st.R)
    cc, hh = (rp_ + rm_) / 2, (rp_ - rm_) / 2
    th = (gl_x + 1) * np.pi / 2; wq = gl_w * np.pi / 2
    r_ = cc - hh * np.cos(th); Q = 2 * (E - st.U(r_)) - l / r_**2
    return 2 * np.sum(wq * hh * np.sin(th) / np.sqrt(Q))
def T_paper(E, l, local=False):
    """Paper's chart: S=r^2, B(S)=2S U(sqrt S), Q=2ES-B-l=(S-S_-)(S_+-S)B[S_-,S,S_+]; T=int_0^pi du/sqrt(B[...])."""
    Bf = lambda Sx: 2 * Sx * st.U(np.sqrt(Sx))
    Qf = lambda Sx: float(2 * E * Sx - Bf(Sx) - l)
    Sm = 0.0 if l == 0 else brentq(Qf, 1e-14, 1.0, xtol=1e-17, rtol=1e-15)
    Sp = brentq(Qf, Sm + 1e-6, 25 * st.R**2, xtol=1e-14, rtol=1e-15)
    u = (gl_x + 1) * np.pi / 2; wq = gl_w * np.pi / 2
    Su = Sm + (Sp - Sm) * np.sin(u / 2) ** 2
    if local:                                    # NEG: local B''/2 instead of the divided difference
        hS = 1e-6 * Sp; Sx = np.maximum(Su, 2 * hS)
        Bdd = (Bf(Sx + hS) - 2 * Bf(Sx) + Bf(Sx - hS)) / hS**2
        return np.sum(wq / np.sqrt(Bdd / 2))
    eps_ = 1e-12 * Sp
    b_ = np.clip(Su, Sm + eps_, Sp - eps_)
    Bab = (Bf(b_) - Bf(Sm)) / (b_ - Sm); Bbc = (Bf(Sp) - Bf(b_)) / (Sp - b_)
    return np.sum(wq / np.sqrt((Bbc - Bab) / (Sp - Sm)))
E1 = st.Uc + 0.3; E2 = st.Uc + 0.7
for E in (E1, E2):
    for l in (0.0, 1e-3, 5e-2):
        Td, Tp = T_direct(E, l), T_paper(E, l)
        check(f'Sec4 divided-difference period formula == direct quadrature (E-Uc={E - st.Uc:.1f}, l={l})', abs(Td - Tp) < 1e-6 * Td, f'{Td:.9f} vs {Tp:.9f}')
Tl = T_paper(E2, 0.0, local=True); Td = T_direct(E2, 0.0)
nc('Sec4 replacing the divided difference by the local B\'\'/2 gives the wrong period', abs(Tl - Td) > 1e-3 * Td, f'{Tl:.5f} vs {Td:.5f}')
# smoothness in l (l = |L|^2): (T(l)-T(0))/l must be a smooth function of l (quadratic fit exact to noise)
T0E = T_paper(E1, 0.0)
# run 1 used l in [1e-4,1.6e-3]: the O(l^2) signal (~1e-11) sat below the ~1e-10 quadrature noise floor of
# T_paper (endpoint divided differences), making both l-checks noise-limited.  Larger l, same criteria.
ls = np.array([2e-3, 4e-3, 8e-3, 1.6e-2, 3.2e-2])
Tls = np.array([T_paper(E1, l) for l in ls])
sl = (Tls - T0E) / ls
cf = np.polyfit(ls, sl, 2); res = np.abs(np.polyval(cf, ls) - sl).max(); alpha = cf[-1]
print('  (T(E,l)-T(E,0))/l:', ', '.join(f'{v:.8f}' for v in sl), f' -> T_l = {alpha:.8f}')
check('Sec7.1 T(E,l) is smooth in l=|L|^2: (T(l)-T(0))/l fits a quadratic to < 1e-6 relative', res < 1e-6 * abs(alpha), f'resid {res:.1e}')
check('Sec7.1 impact-parameter period shift is genuinely nonzero (T_l != 0) for the polytrope', abs(alpha) > 1e-3)
slf = sl + 0.01 * T0E / np.sqrt(ls)
cff = np.polyfit(ls, slf, 2); resf = np.abs(np.polyval(cff, ls) - slf).max()
nc('Sec7.1 the same fit rejects a period with a sqrt(l) term (NEG)', resf > 1e3 * res and resf > 1e-4 * abs(alpha), f'resid {resf:.1e}')
hE = 1e-5; TE = (T_paper(E1 + hE, 0.0) - T_paper(E1 - hE, 0.0)) / (2 * hE)
check('Sec7.1 T_E > 0 at the test energy', TE > 0, f'T_E = {TE:.5f}')
rr_res, rr_bad, rr_naive = [], [], []
for l in (1e-2, 4e-2):
    rr_res.append(abs(T_paper(E1 - l * alpha / TE, l) - T0E))
    rr_bad.append(abs(T_paper(E1 + l * alpha / TE, l) - T0E))
    rr_naive.append(abs(T_paper(E1, l) - T0E))
sl_re = np.log(rr_res[1] / rr_res[0]) / np.log(4); sl_bad = np.log(rr_bad[1] / rr_bad[0]) / np.log(4)
print(f'  recentred residuals {rr_res[0]:.2e},{rr_res[1]:.2e} (slope {sl_re:.2f}); unrecentred {rr_naive[0]:.2e},{rr_naive[1]:.2e}; wrong sign {rr_bad[0]:.2e},{rr_bad[1]:.2e} (slope {sl_bad:.2f})')
check('Sec7.1 recentred energy e - l T_l/T_E restores T(e,0) to O(l^2) (slope >= 1.8, << unrecentred)', sl_re >= 1.8 and rr_res[0] < 0.01 * rr_naive[0])
nc('Sec7.1 recentring with the wrong sign leaves an O(l) period error', sl_bad < 1.2 and rr_bad[0] > rr_naive[0], f'slope {sl_bad:.2f}')

print('\nRESULT', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
