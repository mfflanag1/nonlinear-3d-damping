"""Exact bookkeeping for signed_cycles Thms 1, 2 (incl. (23) scaled gain), Lemma 3,
Lemma 4 (14), Prop 5, Lemma 6 (21), Thm 7 (26)-(28), (35)-(39), Thm 11 (43)-(44),
Cor 12.  Independent re-derivation; negative controls must fail.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
import math
import numpy as np
import sympy as sp
import mpmath as mp
from auditlib import claim, control, finish

d, a, H, N, R, R1, Q, v, b0, g, eps, lam, kap, eta, C2 = sp.symbols(
    "d a H N R R1 Q v b0 g eps lam kap eta C2", positive=True)


def same(x, y):
    return sp.simplify(sp.powsimp(sp.expand_power_base(x / y, force=True), force=True)) == 1


# ---------- Theorem 1, eq. (23): s0 = d (a/H)^{1/3} ----------
s0 = d * (a / H)**sp.Rational(1, 3)
Nd = d**-2
claim("T1(23) D_I <= a d^2 equals H s0^3 sqrt(N)", same(a * d**2, H * s0**3 * sp.sqrt(Nd)))
claim("T1(23) final N s0^2 H^{1+delta} = a^{2/3} H^{1/3+delta}",
      same(Nd * s0**2 * H, a**sp.Rational(2, 3) * H**sp.Rational(1, 3)))
rng = np.random.default_rng(1)
ok_range = True; viol = False
for _ in range(20000):
    dd = 10**rng.uniform(-12, -1)
    HH = 10**rng.uniform(-6, 0)
    ratio = 10**rng.uniform(np.log10(dd), 0)        # d <= a/H <= 1
    aa = ratio * HH
    ss = dd * ratio**(1 / 3); NN = dd**-2
    ok_range &= (ss**-1.5 <= NN * (1 + 1e-12)) and (NN <= ss**-2 * (1 + 1e-12))
    ok_range &= (1 / (NN * ss) <= ss**0.5 * (1 + 1e-12))
claim("T1(23) s0^{-3/2} <= N <= s0^{-2} and 1/(N s0) <= s0^{1/2} whenever d <= a/H <= 1", ok_range)
dd, HH = 1e-6, 1.0; aa = 1e-8                      # a/H < d
ss = dd * (aa / HH)**(1 / 3)
control("T1(23) with a/H < d: still s0^{-3/2} <= N", ss**-1.5 <= dd**-2)
claim("T1(23) Prop5 mean cost sqrt(N) s0^{-1/2} D_I = N H s0^{5/2}",
      same(sp.sqrt(Nd) * s0**sp.Rational(-1, 2) * H * s0**3 * sp.sqrt(Nd), Nd * H * s0**sp.Rational(5, 2)))
claim("T1(23) reference mass H^{1/3}(s0R)^{4/3}s0^{-3}(H^2 s0^6)^{1/3} = H R^{4/3} s0^{1/3}",
      same(H**sp.Rational(1, 3) * (s0 * R)**sp.Rational(4, 3) * s0**-3 * (H**2 * s0**6)**sp.Rational(1, 3),
           H * R**sp.Rational(4, 3) * s0**sp.Rational(1, 3)))

# ---------- Lemma 3 (endpoint) ----------
be, al = Fr(12, 25), Fr(2, 5)
claim("L3 beta - 7(1-beta)/8 = 1/40", be - 7 * (1 - be) / 8 == Fr(1, 40))
claim("L3 alpha/(1-alpha)=2/3, (3alpha-1)/2>0", al / (1 - al) == Fr(2, 3) and (3 * al - 1) / 2 > 0)
P = Q / d
DJ = g * d**3 * sp.sqrt(P)
claim("L3 long levels: v d^{-3/2} D_K at v=P equals Q^{3/2} g_J", same(P * d**sp.Rational(-3, 2) * DJ, Q**sp.Rational(3, 2) * g))
beS = sp.Rational(12, 25)
short = (P / d**sp.Rational(3, 4))**((1 - beS) / 2) * (d**sp.Rational(-3, 2) * DJ)**beS
claim("L3 short levels = d^{1/40} sqrt(Q) g^beta", same(short, d**sp.Rational(1, 40) * sp.sqrt(Q) * g**beS))

# ---------- Lemma 4 (sample), eq. (14) ----------
claim("L4 top pairing: (dN d/Q) sqrt(Q) H = H Q^{-1/2}", same(d * Nd * d / Q * sp.sqrt(Q) * H, H * Q**sp.Rational(-1, 2)))
vv = sp.symbols("vv", positive=True)
avs = Q * vv * d**sp.Rational(-1, 2) * a * sp.sqrt(vv) * d**3 / d
claim("L4 av||s0||_1/d = Q a (vd)^{3/2}", same(avs, Q * a * (vv * d)**sp.Rational(3, 2)))
lvl = H * sp.sqrt(vv * d) * sp.sqrt(avs) / (vv * d)
claim("L4 per-level cost H sqrt(Qa)(vd)^{1/4} (times sqrt(1+vd))", same(lvl, H * sp.sqrt(Q * a) * (vv * d)**sp.Rational(1, 4)))
claim("L4 top level vd=Q: sqrt(Qa) Q^{1/4} Q^{1/2} = sqrt(a) Q^{5/4}", same(sp.sqrt(Q * a) * Q**sp.Rational(3, 4), sp.sqrt(a) * Q**sp.Rational(5, 4)))
avB = (P / Nd) * sp.sqrt(P) * d**sp.Rational(-1, 2) * sp.sqrt(Nd / P) * a * d**2
claim("L4 av||B_J||_1 drift part = Q a d^{3/2}", same(avB, Q * a * d**sp.Rational(3, 2)))
claim("L4 defect normalisation d N Q/P = 1", same(d * Nd * Q / P, sp.Integer(1)))


def sample_exps(qexp):
    # exponents of b0 (with a<=b0, J<=H d b0) in the three main terms of (14)/H
    return (qexp / 2,                                                 # Q^{-1/2}, Q=b0^{-qexp}
            Fr(1, 2) - Fr(5, 4) * qexp,                               # sqrt(a) Q^{5/4}
            (1 - qexp) / 2)                                           # sqrt(Q J/(Hd))/... = b0^{(1-qexp)/2}


e1 = sample_exps(Fr(2, 7))
claim("L4/P5 with Q=b0^{-2/7}: three main terms b0^{1/7}, b0^{1/7}, b0^{5/14}", e1 == (Fr(1, 7), Fr(1, 7), Fr(5, 14)), str(e1))
control("L4/P5 with Q=b0^{-2/5}: all main terms decay", all(x > 0 for x in sample_exps(Fr(2, 5))))

# ---------- Lemma 6 (exterior), eq. (21) ----------
lam6 = (a * d**3 / (H * R1**3))**sp.Rational(1, 2)
sv = sp.sqrt(lam6); Del = lam6 * R1; Dbud = a * d**2
costs = [sp.sqrt(Nd) * Dbud / (R1 * sp.sqrt(lam6)), Nd * H * R1**2 * lam6 * sv, Nd * H * Del**2 / sv]
target = Nd * H**sp.Rational(1, 4) * (a * d**3)**sp.Rational(3, 4) * R1**sp.Rational(-1, 4)
claim("L6 three costs equal N H^{1/4}(a d^3)^{3/4} R1^{-1/4}", all(same(c, target) for c in costs))
claim("L6 at R1=dR: H^{1/4} a^{3/4} R^{-1/4}", same(target.subs(R1, d * R), H**sp.Rational(1, 4) * a**sp.Rational(3, 4) * R**sp.Rational(-1, 4)))
src = Del / sv * (Nd / R1) * Del * R1**2 * H * R1
claim("L6 source term (22) cost = N H Delta^2/s0 * R1^2 <= N H Delta^2/s0", same(src, Nd * H * Del**2 / sv * R1**2))

# ---------- (19)-(20) and the proof of Thms 1-2 ----------
central = R * (Nd * d**2) * H * (R**-2)
claim("(20) work below 2dR: R * (N d^2=1) * H R^{-2} = H/R", same(central, H / R))


def thm1_delta(kp, et, c2):
    return min(kp, et - kp * (c2 + 5), kp / 4)


claim("Thms1-2: kappa < eta/(C2+6) gives delta=kappa/4>0",
      all(thm1_delta(Fr(9, 10) * e / (c + 6), e, c) == Fr(9, 10) * e / (c + 6) / 4 for e in (Fr(1, 100), Fr(1, 7)) for c in (1, 5, 40)))
control("Thms1-2 with kappa = eta/(C2+5): positive gain", thm1_delta(Fr(1, 100) / 6, Fr(1, 100), 1) > 0)
claim("Thm2 jump term J/(dR) <= H b0 R^{-1} when J <= H d b0", same(H * d * b0 / (d * R), H * b0 / R))
claim("Persistence: c a^{-delta} intervals x C a a^delta = C c a", same(a**-sp.Rational(1, 10) * a * a**sp.Rational(1, 10), a))

# ---------- Theorem 7 ----------
Ns = sp.symbols("Ns", positive=True)
dN = Ns**sp.Rational(-1, 2)
claim("T7(26) D_I = sqrt(N) eps d^3 = eps d^2", same(sp.sqrt(Ns) * eps * dN**3, eps * dN**2))
claim("T7(26) joins N * eps d^3 = eps d", same(Ns * eps * dN**3, eps * dN))
claim("T7 rationals: coprime fraction >= 2 - pi^2/6 > 0", 2 - math.pi**2 / 6 > 0, f"{2 - math.pi**2 / 6:.4f}")
claim("T7 p-error eps d^{7/2}/(d^2 sqrt eps) = sqrt(eps) d^{3/2}", same(eps * d**sp.Rational(7, 2) / (d**2 * sp.sqrt(eps)), sp.sqrt(eps) * d**sp.Rational(3, 2)))
claim("T7 q-error eps d^{23/8}/d = eps d^{15/8}", same(eps * d**sp.Rational(23, 8) / d, eps * d**sp.Rational(15, 8)))
claim("T7 propagation d^{-6/5}(sqrt(eps)d^{3/2}+eps d^{15/8})=o(1)", Fr(3, 2) - Fr(6, 5) > 0 and Fr(15, 8) - Fr(6, 5) > 0)
claim("T7 window P=Q/d <= d^{-6/5} for Q<=d^{-1/5}", Fr(-1, 5) - 1 == Fr(-6, 5))
control("T7 propagation with Q up to d^{-1/2}: o(1)", Fr(3, 2) - Fr(3, 2) > 0)
D0 = Fr(7, 8)
# d-exponents of eps D0 * {eps d^{7/2}, eps D0 d^2, D0^3, d eps d^2, d D0^2}; extra eps factors only help
straight = [D0 + Fr(7, 2), D0 + D0 + 2, D0 + 3 * D0, D0 + 1 + 2, D0 + 1 + 2 * D0]
claim("L10 straightening error terms all <= eps d^{7/2}", all(x >= Fr(7, 2) for x in straight), str([str(x) for x in straight]))
claim("L10 (36) angle eps d^{7/8} d^2 = eps d^{23/8}", D0 + 2 == Fr(23, 8))
claim("L9 (32) d^{21/8} * 2 d^{7/8} = d^{7/2}; t^2(D0+t)<=d^{21/8}", Fr(21, 8) + D0 == Fr(7, 2) and 2 * D0 + D0 == Fr(21, 8))
claim("L9 tail: int_{d^{7/8}} d^{43} t^{-42} dt = d^{43-41*7/8} <= d^5", 43 - 41 * D0 >= 5, str(43 - 41 * D0))
claim("T7(27) diag ~ box measure d^3 sqrt(eps) * band d^-3; int_* gives eps^{5/2}",
      same((d**3 / Ns) * Ns * d**-3 * eps**sp.Rational(5, 2), eps**sp.Rational(5, 2)))
nu = Fr(1, 32)
claim("T7 maximiser Q >= d^{-1/50}: d^{-nu/5} eps^{5/2} >> d^{-nu/50} L^C", nu / 5 > nu / 50)

mp.mp.dps = 40


def bracket(m, etaf, nuf):
    m = mp.mpf(m); etaf = mp.mpf(etaf); nuf = mp.mpf(nuf)
    u = etaf * (m / etaf)**(nuf / 5)
    s = m**(-1 + nuf / 4)
    return u, s, (1 - u)**5 - 10 * s - 35 * s**2 - 50 * s**3 - 24 * s**4


u1, s1, br1 = bracket(16, mp.mpf(1) / 32, mp.mpf(1) / 32)
claim("T7(39) m=16, eta=1/32: u<0.0325, s<0.0639, bracket>0.05", u1 < 0.0325 and s1 < 0.0639 and br1 > 0.05,
      f"u={mp.nstr(u1, 8)} s={mp.nstr(s1, 8)} bracket={mp.nstr(br1, 8)}")
for mm in (16, 32, 64, 1024):
    _, _, b4 = bracket(mm, mp.mpf(mm)**-4, mp.mpf(1) / 32)
    claim(f"T7(39) eta=m^-4, m={mm}: bracket>0.05", b4 > 0.05, mp.nstr(b4, 6))
m24 = mp.mpf(2)**24
u2, s2, br2 = bracket(m24, m24**-3, mp.mpf(27) / 8)
claim("T7 quantitative: m=2^24, eta=m^-3, nu=27/8: u<0.00681, s<0.07433, bracket>0.008",
      u2 < 0.00681 and s2 < 0.07433 and br2 > 0.008, f"u={mp.nstr(u2, 8)} s={mp.nstr(s2, 8)} bracket={mp.nstr(br2, 8)}")
claim("T7 quantitative exponents: last scale d^{-27/40+3/5}=d^{-3/40}, small scales d^{-27/400}, 27/400<30/400",
      Fr(-27, 40) + Fr(3, 5) == Fr(-3, 40) and Fr(27, 400) < Fr(3, 40))
claim("T7 quantitative: gap eta P/m = 2^{-96}P, m/eta=2^{96} => d<=2^{-480}", Fr(1, 2**72) / 2**24 == Fr(1, 2**96) and 96 * 5 == 480)
_, _, br8 = bracket(8, mp.mpf(1) / 32, mp.mpf(1) / 32)
control("T7(39) with m=8, eta=1/32 bracket positive", br8 > 0, mp.nstr(br8, 6))
u3, s3, br3 = bracket(m24, m24**-3, mp.mpf(1) * 7 / 2)
control("T7 quantitative with nu=7/2 instead of 27/8: bracket>0.008", br3 > 0.008, mp.nstr(br3, 6))
claim("App.A coefficients = elementary symmetric of (1,2,3,4) = (10,35,50,24)",
      [sum(math.prod(c) for c in __import__('itertools').combinations((1, 2, 3, 4), r)) for r in (1, 2, 3, 4)] == [10, 35, 50, 24])

# ---------- Theorem 11 / Corollary 12 ----------
tj = sp.symbols("tj", positive=True)
claim("T11(43) eps d_j^2 = eps/t_j", same(eps * (tj**sp.Rational(-1, 2))**2, eps / tj))
claim("T11(44) D_I^2 <= N eps^2 d^6 -> D_I <= eps/N", same(sp.sqrt(Ns * eps**2 * dN**6), eps / Ns))
claim("T11(44) J_I <= N eps d^3 = eps/sqrt(N)", same(Ns * eps * dN**3, eps / sp.sqrt(Ns)))
# simulate the energy ladder: E_{j+1}-E_j = c eps/t_j, spacings ~ T; check log(t_f/A) * eps / Delta0 bounded above/below
ok = True
for epsv in (0.05, 0.02, 0.01):
    for c in (0.5, 2.0):
        A0, T0, Del0 = 100.0, 1.3, 0.01      # steps ~ A e^{3 Del0 T/(c eps)}/T <= ~2e5
        t, E, steps = A0 + 1, 0.0, 0
        while E < 3 * Del0 and steps < 10**6:
            E += c * epsv / t; t += T0; steps += 1
        ratio = math.log(t / A0) * epsv / Del0
        ok &= (steps < 10**6) and (3 * T0 / c * 0.97 < ratio < 3 * T0 / c * 1.03)
claim("T11 ladder: log(t_f/A) = (3 T/c) Delta0/eps  (Theta(Delta0/eps))", ok)
geo = sum(1 / math.sqrt(2**i * 1e4) for i in range(200)) * math.sqrt(1e4)
claim("Cor12 sum_I eps/sqrt(N) over dyadic N>=A = eps/sqrt(A) * 1/(1-2^{-1/2})", abs(geo - 1 / (1 - 2**-0.5)) < 1e-9, f"{geo:.6f}")
first = sum(1 / t for t in np.arange(1e5 + 1, 2e5, 1.3))
claim("T11 first window [A,2A] gain c eps * (log 2)/T > 0", abs(first - math.log(2) / 1.3) < 1e-3, f"{first:.5f}")

finish("t02 signed_cycles exponents and constants")
