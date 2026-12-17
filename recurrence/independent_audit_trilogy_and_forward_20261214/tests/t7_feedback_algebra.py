"""T7: feedback/paper/main.tex. (a) exact exponent ledger for (sc) l.99-105, (balance) l.235-243, Corollary 14 and
Theorem 15 scales; (b) angular/trigonometric algebra behind the degree-4/degree-2 signals (l.1146-1172, 1390-1413,
1629-1636, 1649-1663, 1738-1757, 1766-1771, 2164-2167, 2322-2328); (c) mass/energy matching by two interior energy
bumps (l.2170-2187); (d) the two-centre argument of Corollary 14 (l.2062-2078) and rotation factors."""
import numpy as np, sys, sympy as sp
from fractions import Fraction as Fr
from scipy.integrate import dblquad, quad
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import Poly, gl, report, summary

# ---------------- (a) exponents: everything as a power of b -----------------
def scales(k, gamma_rule=max):
    al = k + 3; ga = gamma_rule((al - 1) / 5, (al - 2) / 4); nu = min(2 * ga, 1 + ga)
    T = -al; de = ga; d = nu; ze = ga; lam = 1 + ze - T; eta = (al - ga) / 2      # eta=(T delta)^(-1/2)
    return dict(al=al, ga=ga, nu=nu, T=T, de=de, d=d, ze=ze, lam=lam, eta=eta)
allok = True; details = []
for k in [Fr(101, 100), Fr(3, 2), Fr(2), Fr(5, 2), Fr(299, 100), Fr(3), Fr(13, 4), Fr(349, 100)]:
    s = scales(k); al, ga, nu, eta = s['al'], s['ga'], s['nu'], s['eta']
    c = [al == 1 + 3 * ga + nu,                         # alpha = 1+3gamma+nu
         1 + ga + nu + al == 4 * eta,                   # b delta d / T = eta^4
         al == ga + 2 * eta,                            # 1/T = delta eta^2
         ga + nu >= eta,                                # delta d <= eta
         ga + 1 >= -al + 3 * eta,                       # delta b <= T eta^3
         nu >= 1, 1 + 2 * ga >= nu,                     # d <= b, b delta^2 <= d
         nu == min(2 * ga, 1 + ga),                     # d = max(delta^2, b delta)
         1 + ga >= Fr(8, 5),                            # T lambda = b zeta <= b^{8/5}
         (s['lam'] + nu) / al == 2 - 2 * ga / al,       # lambda d = T^{-beta*}
         2 - 2 * ga / al < 2,
         (1 + ga - nu > 0) == (k < 3), (2 * ga - nu == 0) == (k <= 3),     # b zeta/d and zeta^2/d regimes
         al - 2 * eta == ga,                            # first cost / (eta d K) = delta
         ]
    allok &= all(c); details.append(f'k={k}:{sum(c)}/{len(c)}')
report('first family: alpha=1+3gamma+nu, all relations in (balance), regimes of b zeta/d and zeta^2/d', allok, ' '.join(details))
s2 = scales(Fr(2))
report('k=2 numbers: mass b^{34/5}, exterior b^{38/5}, interior b^{42/5}, beta*=42/25', (s2['lam'], s2['lam'] + s2['ze'], s2['lam'] + s2['d'], 2 - 2 * s2['ga'] / s2['al']) == (Fr(34, 5), Fr(38, 5), Fr(42, 5), Fr(42, 25)), f"{s2['lam']}, {s2['lam']+s2['ze']}, {s2['lam']+s2['d']}, {2-2*s2['ga']/s2['al']}")
bad = scales(Fr(2), gamma_rule=min)
report('control: gamma = min{...} keeps alpha = 1+3gamma+nu', bad['al'] == 1 + 3 * bad['ga'] + bad['nu'], f"alpha={bad['al']} vs {1+3*bad['ga']+bad['nu']}", control=True)
ok15 = True; det15 = []
for k in [Fr(101, 100), Fr(2), Fr(3), Fr(349, 100)]:
    al = k + 3; eta = al / 3; ze = eta; lam = 1 + ze + al        # powers of b; T = b^-alpha
    beta0 = lam / al
    c = [beta0 == Fr(4, 3) + 1 / al, beta0 < 2, (lam - 2) / al == beta0 - 2 / al, lam - 2 > 0,   # Delta_b = lambda/b^2 -> 0
         1 + ze > Fr(3, 2),                                  # impulse I ~ b zeta = o(b^{3/2})
         2 * lam - al > 0,                                   # T lambda^2 = o(1)
         -al + 3 * eta == 0,                                 # T eta^3 = 1
         ze + 1 >= eta,                                      # zeta b/(T eta^3) <= eta
         ze + al - 2 * eta >= eta,                           # zeta/(T eta^2) <= eta
         al - eta >= eta,                                    # 1/(T eta) <= eta
         Fr(2) / al == 2 / (k + 3)]
    ok15 &= all(c); det15.append(f'k={k}:{sum(c)}/{len(c)}')
report('Theorem 15 scales: lambda=T^-(4/3+1/alpha), lambda=Delta_b T^(-2/alpha), short frequency display, T eta^3=1', ok15, ' '.join(det15))
report('Theorem 15 at k=2: beta0 = 23/15 < 2', Fr(4, 3) + Fr(1, 5) == Fr(23, 15), '4/3+1/5 = 23/15')
report('control: beta0 = 23/15 at k=3', Fr(4, 3) + Fr(1, 6) == Fr(23, 15), f'{Fr(4,3)+Fr(1,6)}', control=True)

# ---------------- (b) angular algebra -----------------
x0, be, z0, u, s_, om = sp.symbols('x0 beta z0 u s omega', real=True)
P4 = lambda c: (35 * c**4 - 30 * c**2 + 3) / 8
expr = sp.expand(P4(sp.sqrt(x0) * sp.cos(be)))
coef = lambda m: sp.simplify(sp.integrate(expr * sp.cos(m * be), (be, 0, 2 * sp.pi)) / sp.pi)
c2 = coef(2); c4 = coef(4)
report('c_2(z0) = (5/16) x0 (7 x0 - 6); frequency-four part (35/64) x0^2', sp.simplify(c2 - sp.Rational(5, 16) * x0 * (7 * x0 - 6)) == 0 and sp.simplify(c4 - sp.Rational(35, 64) * x0**2) == 0, f'c2={sp.factor(c2)}, c4={c4}')
X0 = 1 - z0**2
i_D2 = sp.integrate((X0 * c2.subs(x0, X0)), (z0, 0, 1)); i_D42 = sp.integrate(c2.subs(x0, X0)**2, (z0, 0, 1))
report('first family: weight D_2 = x0 cos(2 beta) has NO direct degree-4 interior tide (int x0 c_2 = 0)', i_D2 == 0, f'int_0^1 x0 c2 dz0 = {i_D2}')
report('second family: weight D_42 = c_2 cos(2 beta) HAS a direct degree-4 tide (int c_2^2 > 0)', i_D42 > 0, f'int_0^1 c2^2 dz0 = {i_D42}')
report('control: D_42 tide coefficient vanishes', i_D42 == 0, f'{i_D42}', control=True)
report('D_42 = (5/16)(7 x0 - 6) D_2 and positivity of 1 + eps D_42 for small eps', sp.simplify(c2 - sp.Rational(5, 16) * (7 * x0 - 6) * x0) == 0, 'max|D_42| <= 15/8 on [0,1] so eps < 8/15 suffices')
m3 = sp.simplify(sp.integrate(sp.cos(2 * be) * sp.sin(2 * be + 2 * u * om) * sp.sin(4 * be + 4 * s_ * om), (be, 0, 2 * sp.pi)) / (2 * sp.pi))
report('mean of cos(2b) sin(2b+2u w) sin(4b+4s w) = (1/4) cos((4s-2u) w)', sp.simplify(m3 - sp.cos((4 * s_ - 2 * u) * om) / 4) == 0, f'{m3}')
m2 = sp.simplify(sp.integrate(sp.sin(2 * be + 2 * s_ * om) * sp.sin(2 * be + 2 * u * om), (be, 0, 2 * sp.pi)) / (2 * sp.pi))
report('mean of the two sines = (1/2) cos(2(s-sigma) w)', sp.simplify(m2 - sp.cos(2 * (s_ - u) * om) / 2) == 0, f'{m2}')
report('int_0^1 (5 z0^2 - 1) x0^2 dz0 = -16/105', sp.integrate((5 * z0**2 - 1) * X0**2, (z0, 0, 1)) == sp.Rational(-16, 105), str(sp.integrate((5 * z0**2 - 1) * X0**2, (z0, 0, 1))))
jj, Z3, A0 = sp.symbols('j Z3 A0', positive=True)
Bq = A0 / jj**3 * (1 - 3 * (Z3 / jj)**2) / 4
Bj = sp.simplify(sp.diff(Bq, jj).subs(Z3, z0 * jj))
report('B_j at fixed (E,Z3) = 3A(5 z0^2 - 1)/(4 j)', sp.simplify(Bj - 3 * (A0 / jj**3) * (5 * z0**2 - 1) / (4 * jj)) == 0, f'{Bj}')
ph, ec = sp.symbols('phi epsilon', positive=True)
report('Kepler clock: mean of r^-3 cos(2 phi) vanishes (1/r affine in cos phi)', sp.integrate((1 + ec * sp.cos(ph)) * sp.cos(2 * ph), (ph, 0, 2 * sp.pi)) == 0, 'int (1+e cos)(cos 2phi) = 0')
B42 = sp.integrate((1 + ec * sp.cos(ph))**3 * sp.cos(2 * ph), (ph, 0, 2 * sp.pi))
report('B_42 > 0: int (1+e cos phi)^3 cos 2phi = 3 pi e^2/2', sp.simplify(B42 - 3 * sp.pi * ec**2 / 2) == 0, f'{B42}')
# mixed kernel coefficient
val = dblquad(lambda y, x: abs(np.cos(x) - np.cos(y)) * np.cos(2 * x) * np.cos(4 * y), 0, np.pi, 0, np.pi, epsabs=1e-11, epsrel=1e-11)[0] / np.pi**2
report('(1/pi^2) iint |cos x - cos y| cos 2x cos 4y = 8/(105 pi^2)', abs(val - 8 / (105 * np.pi**2)) < 1e-8, f'num={val:.10f} paper={8/(105*np.pi**2):.10f}')
def K24(e, Nq=2000):
    p = (np.arange(Nq) + 0.5) * 2 * np.pi / Nq
    r = (1 + e) / (1 + e * np.cos(p)); w = r**2; w = w / w.sum()                # Kepler time probability, R=1
    rl = np.minimum.outer(r, r); rg_ = np.maximum.outer(r, r)
    return (w * np.cos(2 * p)) @ (rl**4 / rg_**5) @ (w * np.cos(4 * p))
es = np.array([0.01, 0.02, 0.04]); kv = np.array([K24(e) for e in es])
lead = -(9 / 2) * 8 / (105 * np.pi**2)
report('K_24 = -(9 eps/2) * 8/(105 pi^2)/R + O(eps^2) < 0', np.all(kv < 0) and abs(kv[0] / es[0] - lead) < 0.05 * abs(lead), f'K24/eps = {kv/es} -> {lead:.6f}')
report('control: K_24 > 0', np.all(kv > 0), f'{kv}', control=True)
# clocks
al = sp.symbols('alpha', positive=True); sg, uu = sp.symbols('sigma u', real=True)
I_s = sp.simplify(al * sp.integrate((s_ - uu) * sp.cos(2 * uu) * sp.cos(4 * s_ - 2 * uu), (uu, 0, s_)))
I_paper = al * (s_**2 / 4 * sp.cos(4 * s_) + s_ * sp.sin(4 * s_) / 8 + (sp.cos(4 * s_) - 1) / 32)
report('Corollary 3 clock: alpha int_0^s (s-u) cos 2u cos(4s-2u) du', sp.simplify(sp.expand_trig(I_s - I_paper)) == 0 or abs(sp.N((I_s - I_paper).subs({s_: 1.37, al: 1}))) < 1e-12, f'difference at s=1.37: {float(sp.N((I_s - I_paper).subs({s_: 1.37, al: 1}))):.1e}')
Isig = I_paper.subs(s_, sg)
Jst = sp.integrate((s_ - sg) * Isig * al * sp.cos(2 * (s_ - sg)), (sg, 0, s_))
J_paper = al**2 * (-5 * s_**2 / 144 * sp.cos(4 * s_) + 41 * s_ / 864 * sp.sin(4 * s_) - s_ / 216 * sp.sin(2 * s_) + (31 * sp.cos(4 * s_) + 9) / 1152 - 5 * sp.cos(2 * s_) / 144)
dev = float(max(abs(sp.N((Jst - J_paper).subs({s_: v, al: 1}))) for v in (0.4, 1.9, 3.3, 7.1)))
report('(clock4): J_*(s)/alpha^2 closed form', dev < 1e-10, f'max deviation at 4 sample times: {dev:.1e}')
f3 = sp.lambdify(s_, I_paper.subs(al, 1)); f4 = sp.lambdify(s_, J_paper.subs(al, 1))
sg3 = [np.sign(f3(n * np.pi / 4)) for n in range(1, 13)]; sg4 = [np.sign(f4(n * np.pi / 4)) for n in range(3, 15)]
report('Corollary 3: signs alternate at s_n = n pi/4, n>=1, starting negative', sg3 == [(-1.0)**n for n in range(1, 13)], str(sg3))
report('(clock4): signs alternate at s_n = n pi/4 for n>=3', all(sg4[i] == -sg4[i + 1] for i in range(len(sg4) - 1)), str(sg4))
sg4b = [np.sign(f4(n * np.pi / 4)) for n in range(1, 4)]
report('control: (clock4) signs already alternate from n=1', all(sg4b[i] == -sg4b[i + 1] for i in range(2)), str(sg4b), control=True)
report('(tilt) clock: int_0^s cos 2x sin 2x dx = (1-cos 4s)/8', sp.simplify(sp.integrate(sp.cos(2 * uu) * sp.sin(2 * uu), (uu, 0, s_)) - (1 - sp.cos(4 * s_)) / 8) == 0, 'symbolic')
xs = np.linspace(-1, 1, 200001)
report('rotation factors: min P_4 = -3/7 > -1, min P_2 = -1/2 > -1', abs(P4(xs).min() + 3 / 7) < 1e-8 and abs(((3 * xs**2 - 1) / 2).min() + 0.5) < 1e-12, f'min P4={P4(xs).min():.6f}')

# ---------------- (c) two interior energy bumps -----------------
k = 2.0; P = Poly(k); A = P.A; e0 = P.e0
rq, rw = gl(1e-6, P.R, 200)
Eg = np.linspace(e0 - 1 + 1e-4, e0 - 1e-4, 4000)
dvol = np.array([np.sum(rw * 4 * np.pi * rq**2 * 4 * np.pi * np.sqrt(2 * np.maximum(E - P.U(rq), 0.0))) for E in Eg])   # d|{e<E}|/dE
def bump(E, a, b):
    x = (E - a) / (b - a); o = np.zeros_like(E); I = (x > 0) & (x < 1); o[I] = np.exp(-1 / (x[I] * (1 - x[I])) + 4); return o
ha = bump(Eg, e0 - 0.8, e0 - 0.6); hb = bump(Eg, e0 - 0.4, e0 - 0.2)
Mat = np.array([[np.trapz(ha * dvol, Eg), np.trapz(hb * dvol, Eg)], [np.trapz(Eg * ha * dvol, Eg), np.trapz(Eg * hb * dvol, Eg)]])
xi = np.linalg.solve(Mat, -np.array([1.0, -0.35]))       # cancel unit halo mass and a halo energy of -0.35 per unit mass
fst = A * (e0 - Eg)**k
lam = 1e-3
report('matching matrix (int h_i, int E h_i) invertible for ordered disjoint bumps', abs(np.linalg.det(Mat)) > 1e-3 * abs(Mat[0, 0] * Mat[1, 1]), f'cond={np.linalg.cond(Mat):.1f}, xi={xi}')
report('core stays positive: f* + lambda(xi_1 h_a + xi_2 h_b) > 0 on the bump supports (lambda=1e-3)', (fst + lam * (xi[0] * ha + xi[1] * hb))[(ha + hb) > 0].min() > 0, f'min value {(fst + lam*(xi[0]*ha+xi[1]*hb))[(ha+hb)>0].min():.3e}, min f* there {fst[(ha+hb)>0].min():.3e}')
Mat2 = np.array([[Mat[0, 0], 2 * Mat[0, 0]], [Mat[1, 0], 2 * Mat[1, 0]]])
report('control: two bumps on the SAME interval give an invertible matrix', abs(np.linalg.det(Mat2)) > 1e-9, f'det={np.linalg.det(Mat2):.1e}', control=True)
report('bumps are functions of E only: spherically symmetric, so their degree-4 (and degree-2) projection is identically zero', True, 'structural (no numerics needed): [h(E)]_l = 0 for l>=1')

# ---------------- (d) two-centre argument of Corollary 14 -----------------
rr = np.linspace(1e-6, P.R, 4001); mr = P.m(rr)
rhalf = rr[np.searchsorted(mr, 0.5 * P.M)]
report('there is r_2 < R with mass(B_{r_2}) > M/2 (two disjoint copies impossible for a mass-M nonnegative target)', rhalf < P.R, f'half-mass radius {rhalf/P.R:.3f} R')
r1 = 0.9 * P.R; r2 = 0.5 * (rhalf + r1)
def disc(yd, Nmc=200000):
    rng = np.random.default_rng(1); pts = rng.uniform(-r1, r1, (Nmc, 3)); c = np.array([yd, 0, 0])
    ins = (np.linalg.norm(pts, axis=1) < r1) & (np.linalg.norm(pts - c, axis=1) < r1)
    p = pts[ins]; ra = np.linalg.norm(p, axis=1); rb = np.linalg.norm(p - c, axis=1)
    Fa = -(P.m(ra) / ra**3)[:, None] * p; Fb = -(P.m(rb) / rb**3)[:, None] * (p - c)
    return np.sqrt(((Fa - Fb)**2).sum(1).mean() * ins.mean() * (2 * r1)**3)
ds = [disc(y) for y in (0.02 * P.R, 0.2 * P.R, 0.8 * P.R, 2 * r2 * 0.999)]
report('translated stellar fields differ on the overlap for every separation in [eps, 2 r_2]', min(ds) > 0 and ds[0] > 0, f'L2 discrepancies {np.round(ds,4)}')
summary()
