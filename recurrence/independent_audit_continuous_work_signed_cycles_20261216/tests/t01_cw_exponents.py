"""Exact exponent bookkeeping for continuous_work (Lemmas 3-6, Prop 7, Thms 1, 8,
12, 16, 17, Cor 2, Lemma 14, Prop 11).  Independent re-derivation with sympy
monomials and exact Fractions; worst-case corners of the central range
d^{1+eps} <= R <= d^{1-eps}, v >= d^eps, p >= d^{1/1000}.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
import sympy as sp
from auditlib import claim, control, finish

eps = Fr(1, 10**4)
d, R, v, p, g, m, lam, L, N, u, s_, Astar = sp.symbols(
    "d R v p g m lam L N u s Astar", positive=True)


def same(a, b):
    return sp.simplify(sp.powsimp(sp.expand_power_base(a / b, force=True), force=True)) == 1


# ---------------- Lemma 4 (endpoint motion) ----------------
P = p / R
s = R / v
DJ = g * R**3 * sp.sqrt(P)            # from g_J = D_J/(R^3 sqrt P)
SJ = v**-3 * R**sp.Rational(-1, 2) * DJ
claim("L4: S_J/s = v^-2 R sqrt(p) g_J", same(SJ / s, v**-2 * R * sp.sqrt(p) * g))
al, be = sp.Rational(2, 5), sp.Rational(12, 25)
b1 = (P * v**2 * SJ / s)**al
b2 = P**((1 - al) / 2) * (SJ / s)**al
b3 = (P / R**sp.Rational(3, 4))**((1 - be) / 2) * (SJ / s)**be
claim("L4 bound1 = (p^{3/2} g)^alpha", same(b1, (p**sp.Rational(3, 2) * g)**al))
claim("L4 bound2 = R^{1/10} v^{-2a} g^a p^{1/2}", same(b2, R**sp.Rational(1, 10) * v**(-2 * al) * g**al * sp.sqrt(p)))
claim("L4 bound3 = R^{1/40} v^{-2b} g^b p^{1/2}", same(b3, R**sp.Rational(1, 40) * v**(-2 * be) * g**be * sp.sqrt(p)))
claim("L4 band sums converge both ends: alpha,beta<1/2", al < sp.Rational(1, 2) and be < sp.Rational(1, 2))
claim("L4 (3a-1)/2>0: coarsest level dominates av^2 part", (3 * al - 1) / 2 > 0)
claim("L4 absorption alpha/(1-alpha)=2/3", al / (1 - al) == sp.Rational(2, 3))


def dexp_bound2_absorb(e, a=Fr(2, 5)):
    # R^{1/10}v^{-2a} absorbed -> (R^{1/10} v^{-2a})^{1/(1-a)} must be <= p; worst corner
    return Fr(1, 10) * (1 - e) / (1 - a) - 2 * a * e / (1 - a) - Fr(1, 1000)


def dexp_bound3(e, b=Fr(12, 25)):
    return Fr(1, 40) * (1 - e) - 2 * b * e - Fr(1, 1000)


claim("L4 R^{1/10} term absorbed for eps=1e-4", dexp_bound2_absorb(eps) > 0, str(float(dexp_bound2_absorb(eps))))
claim("L4 R^{1/40} term absorbed for eps=1e-4", dexp_bound3(eps) > 0, str(float(dexp_bound3(eps))))
thr = (Fr(1, 40) - Fr(1, 1000)) / (Fr(1, 40) + 2 * Fr(12, 25))
claim("L4 R^{1/40} absorption threshold eps < 0.0244 (paper uses 1e-4)", eps < thr, f"threshold={float(thr):.5f}")
control("L4 absorption with eps=0.03 (R^{1/40} loss beats p)", dexp_bound3(Fr(3, 100)) > 0)
control("L4 band sum with alpha=1/2 (needs alpha<1/2)", Fr(1, 2) < Fr(1, 2))
control("L4 coarsest-level domination with alpha=1/3", (3 * Fr(1, 3) - 1) / 2 > 0)
# final pieces relative to S_K: R^{1/4} p^{1/2} v <=1 and sqrt(p v)<=1 (all <=1 on range)
claim("L4 terminal pieces R^{3/4}sqrt(P)v/S ratio = R^{1/4}p^{1/2}v", same(R**sp.Rational(3, 4) * sp.sqrt(P) * v, R**sp.Rational(1, 4) * sp.sqrt(p) * v))
claim("L4 exterior sqrt(P) v sqrt(s) = sqrt(p v)", same(sp.sqrt(P) * v * sp.sqrt(s), sp.sqrt(p * v)))
# staying in chart on length 2/R: R^-1 d^4 and (R^-1)^{2/3} d^{4/3} are o(v^2), worst corners
claim("Chart: R^-1 d^4 = o(v^2)", 4 - (1 + eps) - 2 * eps > 0)
claim("Chart: (R^-1 log)^{2/3} D^{2/3} = o(v^2)", Fr(4, 3) - Fr(2, 3) * (1 + eps) - 2 * eps > 0)
# (unit): z-capacity integral int min(1,rho^2/s^2)^2 rho^-2 drho = (4/3)/s ; l^{-1/2} integral 2sqrt(C)/s
rho = sp.symbols("rho", positive=True)
I1 = sp.integrate(rho**4 / s_**4 / rho**2, (rho, 0, s_)) + sp.integrate(rho**-2, (rho, s_, sp.oo))
claim("L4 (15): capacity integral = 4/(3s)", sp.simplify(I1 - sp.Rational(4, 3) / s_) == 0)
z = sp.symbols("z", positive=True)
I2 = sp.integrate((s_**2 * z)**sp.Rational(-1, 2), (z, 0, 1))
claim("L4 (15): untruncated int_0^1 (s^2 z)^{-1/2} dz = 2/s (no z cutoff needed)", sp.simplify(I2 - 2 / s_) == 0)
cc = sp.symbols("cc", positive=True)
I3 = sp.integrate((s_**2 * z)**-1, (z, cc, 1))
control("L4 (15) with weight l^{-1} instead of l^{-1/2} stays bounded as the z-cutoff -> 0",
        sp.limit(I3 * s_**2, cc, 0, '+') != sp.oo)

# ---------------- Lemma 5 (sampled phase mass) ----------------
pL = (m * lam)**sp.Rational(2, 3) * L**2
G0 = L**-3
claim("L5 p^{3/2} G0 = m lam", same(pL**sp.Rational(3, 2) * G0, m * lam))
claim("L5 p G0^{2/3} = (m lam)^{2/3} <= 1", same(pL * G0**sp.Rational(2, 3), (m * lam)**sp.Rational(2, 3)))
lam_layer = m**sp.Rational(-2, 5) * L**-3
claim("L5 layer lam<=c exactly at L>=m^{-2/15}", sp.simplify(lam_layer.subs(L, m**sp.Rational(-2, 15))) == 1)
claim("L5 layer p = m^{2/5} (indep of L)", same(pL.subs(lam, lam_layer), m**sp.Rational(2, 5)))
# p >= d^{1/1000}: worst m=R^eps, R=d^{1+eps}: p>=m^{11/15}
claim("L5 p>=d^{1/1000} (lam=1, L>=m^{1/30})", Fr(11, 15) * eps * (1 + eps) < Fr(1, 1000))
# av g_J^2 = L^-6 = G0^2 with D^2 <= N^-2, N=d^-2, L=R/d
avg2 = (d**-2)**-3 * R**-6
claim("L5 av g_J^2 = (d/R)^6 = G0^2", same(avg2, (R / d)**-6))
# (mid) identity
y = u * R
lhs = (1 + u * v**2) * v**-2 * u**sp.Rational(1, 2) * d**3 * R**sp.Rational(-3, 2)
rhs = (R / d)**-3 * y**sp.Rational(3, 2) * (1 + v**-2 / u)
claim("L5 (23) av||sigma||_1/s = G0 y^{3/2}(1+v^-2/u)", sp.simplify(lhs - rhs) == 0)
claim("L5 line1 sum (G0/lam)sqrt(p) = m/p", same((G0 / lam) * sp.sqrt(pL), m / pL))
claim("L5 line2 sum sqrt(G0) p^{3/4} = sqrt(m lam)", same(sp.sqrt(G0) * pL**sp.Rational(3, 4), sp.sqrt(m * lam)))
claim("L5 (19) m/p = m^{1/3} lam^{-2/3} L^{-2}", same(m / pL, m**sp.Rational(1, 3) * lam**sp.Rational(-2, 3) * L**-2))
claim("L5 P v^2 >> log: d-exponent of p v^2/R negative", Fr(1, 1000) + 2 * eps - (1 - eps) < 0)
claim("L5 s=o(v^2): R/v^3 -> 0", (1 - eps) - 3 * eps > 0)
claim("L5 lowest energies d^{3eps} <= R^eps <= m", 3 * eps > eps * (1 + eps))
control("L5 with G0=L^-2 the key identity p^{3/2}G0=m lam", same(pL**sp.Rational(3, 2) * L**-2, m * lam))

# ---------------- Lemma 6 optimisation ----------------
Lv = sp.symbols("Lv", positive=True)
lam6 = Lv**sp.Rational(-3, 2); b0 = sp.sqrt(lam6)
terms6 = [Lv**-1 * lam6**sp.Rational(-1, 2), Lv**2 * lam6 * b0, Lv**2 * lam6**2 / b0]
claim("L6 all three costs = L^{-1/4}", all(same(t, Lv**sp.Rational(-1, 4)) for t in terms6))
# control: b0=lam instead of sqrt(lam): costs L^-1 lam^-1/2 + L^2 lam (+L^2 lam^2); balance at lam=L^-2
lamc = Lv**-2
balanced = Lv**-1 * lamc**sp.Rational(-1, 2)
control("L6 with b0=lam the balanced cost still decays in L",
        sp.simplify(sp.diff(sp.log(balanced), Lv) * Lv) < 0, str(sp.simplify(balanced)))

# ---------------- Proposition 7 powers (26) ----------------
mm, LL = sp.symbols("mm LL", positive=True)


def prop7_terms(lam_expr):
    return [LL**-1 * lam_expr**sp.Rational(-1, 2), mm**sp.Rational(1, 3) * lam_expr**sp.Rational(-2, 3),
            LL**2 * sp.sqrt(mm * lam_expr), LL**2 * mm]


def mono_exps(t):
    t = sp.powsimp(sp.expand_power_base(t, force=True), force=True)
    a = sp.simplify(sp.diff(sp.log(t), mm) * mm)
    b = sp.simplify(sp.diff(sp.log(t), LL) * LL)
    return sp.Rational(a), sp.Rational(b)


lam7 = mm**sp.Rational(-2, 5) * LL**-3
ex = [mono_exps(t) for t in prop7_terms(lam7)]
claim("P7 (26) four monomials", [ (a, b) for a, b in ex] == [(sp.Rational(1, 5), sp.Rational(1, 2)), (sp.Rational(3, 5), 2), (sp.Rational(3, 10), sp.Rational(1, 2)), (1, 2)], str(ex))
claim("P7 all four L-powers positive", all(b > 0 for a, b in ex))
top = [a + b * sp.Rational(-4, 15) for a, b in ex]
claim("P7 m-powers at L=m^{-4/15} are 1/15,1/15,1/6,7/15", top == [sp.Rational(1, 15), sp.Rational(1, 15), sp.Rational(1, 6), sp.Rational(7, 15)], str(top))
mid = [mono_exps(t) for t in [mm**sp.Rational(1, 3), LL**2 * sp.sqrt(mm), LL**2 * mm]]
claim("P7 middle range at L=m^{-2/15}: powers >= 1/15", all(a + b * sp.Rational(-2, 15) >= sp.Rational(1, 15) for a, b in mid))
claim("P7 ends: L^2 at m^{1/30} and L^{-1/4} at m^{-4/15} give m^{1/15}", 2 * sp.Rational(1, 30) == sp.Rational(1, 15) and sp.Rational(-1, 4) * sp.Rational(-4, 15) == sp.Rational(1, 15))
exc = [mono_exps(t) for t in prop7_terms(mm**sp.Rational(-1, 5) * LL**-3)]
control("P7 with lam=m^{-1/5}L^{-3}: all top powers >= 1/15", all(a + b * sp.Rational(-4, 15) >= sp.Rational(1, 15) for a, b in exc))
control("P7 with upper limit L=m^{-1/3}: all top powers >= 0", all(a + b * sp.Rational(-1, 3) >= 0 for a, b in ex))

# ---------------- Theorem 1 summation ----------------
claim("T1 outside central: inner sum d^{2eps}, outer d^{eps/4} positive", 2 * eps > 0 and eps / 4 > 0)
claim("T1 indices n >= (1-eps) log2 A - C2 >= log2(A)/2 for large A", (1 - eps) > Fr(1, 2))
claim("T1 finite observation: T^{-2/15} R_min^{-2/15}, R_min=T^{-(1+eps)/2} -> T^{-(1-eps)/15}",
      Fr(-2, 15) + Fr(2, 15) * (1 + eps) / 2 == -(1 - eps) / 15)
# Cor 2 / Thm 17 Holder thresholds
qq = Fr(15)
claim("Cor2: Holder 15,15/14 tail J^{(1-q/14)*14/15}=J^{-(q-14)/15}<0 at q=15", (1 - qq / 14) * Fr(14, 15) == -(qq - 14) / 15 < 0)
control("Cor2 with q=14: sum j^{-q/14} converges", Fr(14, 14) > 1)
control("Thm17 with q=29: sum j^{-q/29} converges", Fr(29, 29) > 1)

# ---------------- Lemma 3 / Thm 15 ----------------
bn = sp.symbols("bn", positive=True)
r0 = bn**sp.Rational(2, 5)
claim("L3 split at ||b||^{2/5}: r0^2 = ||b|| r0^{-1/2} = ||b||^{4/5}", same(r0**2, bn**sp.Rational(4, 5)) and same(bn * r0**sp.Rational(-1, 2), bn**sp.Rational(4, 5)))
Mw = sp.symbols("Mw", positive=True)
claim("L3 window cost M^{3/5} D^{4/5} with D=1/M -> M^{-1/5}", same(Mw**sp.Rational(3, 5) * (1 / Mw)**sp.Rational(4, 5), Mw**sp.Rational(-1, 5)))
claim("T15 int_t^inf ||b|| <= sum sqrt(N) N^{-1} ~ t^{-1/2}", same(sp.sqrt(Mw) / Mw, Mw**sp.Rational(-1, 2)))

# ---------------- Theorem 8 cutoff ----------------
claim("T8 Lip 2^{j/8} <= R^{-1/2} for l >= R^4", Fr(1, 8) * 4 == Fr(1, 2))
claim("T8 transfer d R^{-3/4} <= R^eps on central range", 1 - (Fr(3, 4) + eps) * (1 + eps) > 0)
claim("T8 transfer integral R^-2 (R^2)^{5/8} = R^{-3/4}", same(R**-2 * (R**2)**sp.Rational(5, 8), R**sp.Rational(-3, 4)))
claim("T8 height change R^{1/2} v lam <= 1 (R^{-1/2}v^2 lam s)", same(R**sp.Rational(-1, 2) * v**2 * lam * (R / v), R**sp.Rational(1, 2) * v * lam))

# ---------------- Lemma 14 (fast sources) ----------------
h0 = Fr(1, 1000); Pexp = Fr(-1, 8)      # h0=d^{1/1000}, P=d^{-1/8}
claim("L14 sup|b| <= t^{-4/15}=d^{8/15} from H^5 <= ||b||^2 <= t^{-4/3}", Fr(4, 3) / 5 == Fr(4, 15) and 2 * Fr(4, 15) == Fr(8, 15))


def l14_discard(h0e, Pe, e):
    # C h0^{-5} P^2 d^3 R^{-5/2}, R >= d^{1+e}
    return 3 - 5 * h0e + 2 * Pe - Fr(5, 2) * (1 + e)


def l14_count(h0e, Pe, e):
    return (3 + (-Pe) - 3 * (1 + e), Fr(3, 2) - h0e - (1 + e))


claim("L14 block energy variation d^{8/15}P = o(h0)", Fr(8, 15) + Pexp > h0)
claim("L14 discarded exponent 3-5/1000-2/8-(5/2)(1+eps) > 1/1000", l14_discard(h0, Pexp, eps) > h0, str(float(l14_discard(h0, Pexp, eps))))
c1, c2 = l14_count(h0, Pexp, eps)
claim("L14 counted terms d^3/(P R^3), h0^-1 d^{3/2}/R both >= d^{1/1000}", c1 > h0 and c2 > h0, f"{float(c1)}, {float(c2)}")
claim("T13 hot work summed over central shells L^2 d^{1/1000}: 1/1000-2eps>0", h0 - 2 * eps > 0)
control("L14 with P=d^{-1/2}", l14_discard(h0, Fr(-1, 2), eps) > h0)
control("L14 with h0=d^{1/10}", l14_discard(Fr(1, 10), Pexp, eps) > Fr(1, 10))
control("L14 with eps=0.1 central range", l14_discard(h0, Pexp, Fr(1, 10)) > h0)
# (avhot): (P/N) sum m_J <= C d/(N R^2) = C d^3/R^2
claim("L14 (41) (P/N) sum m_J ~ d^3/R^2", same((1 / d**-2) * d / R**2, d**3 / R**2))
# counted term algebra
Ne = d**-2; Pd = d**sp.Rational(-1, 8); h0d = d**sp.Rational(1, 1000)
sum_m = Ne * d**3 / (Pd * R**2)
t1 = (1 / (Ne * R)) * sum_m
t2 = (1 / (Ne * R)) * (1 / h0d) * Pd * R * sp.sqrt((Ne / Pd) * sum_m)
claim("L14 two counted terms = d^3/(P R^3), h0^-1 d^{3/2}/R", same(t1, d**3 / (Pd * R**3)) and same(t2, d**sp.Rational(3, 2) / (h0d * R)))
disc = (Pd / (Ne * R)) * (1 / h0d**5) * Pd**sp.Rational(3, 2) * R**sp.Rational(-3, 2) * sp.sqrt(Ne / Pd) * d**2
claim("L14 discarded algebra = h0^-5 P^2 d^3 R^{-5/2}", same(disc, h0d**-5 * Pd**2 * d**3 * R**sp.Rational(-5, 2)))

# ---------------- Theorem 12 ----------------
K = sp.symbols("K", positive=True); rr = sp.symbols("rr", positive=True)
claim("T12 |W_g|: K^{6/5} r0^{7/5} at r0=K^{-1/2} = K^{1/2}", same(K**sp.Rational(6, 5) * (K**sp.Rational(-1, 2))**sp.Rational(7, 5), sp.sqrt(K)))
claim("T12 force L2 decay: y^3/(3C) <= int_t^{t+1}||b||^2 <= t^-2 -> y <= t^{-2/3}", Fr(-2) / 3 == Fr(-2, 3))
claim("T12 (36) moments O(t^{-3/2+2p/3}) decays iff p<9/4", sp.solve(sp.Rational(-3, 2) + 2 * sp.Symbol('pp') / 3, sp.Symbol('pp'))[0] == sp.Rational(9, 4))
# (limbound): sum_{R>=sqrt(l)} (R sqrt N)^{-1/4} ~ (l N)^{-1/8}
ell = sp.symbols("ell", positive=True)
claim("T12 (33) shell sum (sqrt(l) sqrt(N))^{-1/4} = (lN)^{-1/8}", same((sp.sqrt(ell) * sp.sqrt(Mw))**sp.Rational(-1, 4), (ell * Mw)**sp.Rational(-1, 8)))

# ---------------- Theorem 16 ----------------
Pb = Mw**sp.Rational(3, 4)
claim("T16 N/P = P^3 D^2 = N^{1/4} at P=N^{3/4}, D^2=N^{-2}", same(Mw / Pb, Mw**sp.Rational(1, 4)) and same(Pb**3 * Mw**-2, Mw**sp.Rational(1, 4)))
claim("T16 (44) mean square N^{-3/4}  => RMS N^{-3/8} (abstract says 'mean square', correct)", same(sp.sqrt(Mw**sp.Rational(-3, 4)), Mw**sp.Rational(-3, 8)))
control("T16 with P=N^{1/2} achieves N^{1/4}", same(Mw / Mw**sp.Rational(1, 2) + 0, Mw**sp.Rational(1, 4)))

# ---------------- Prop 11 exponents ----------------
gam = Fr(3, 4)
claim("P11 gradient t^{gam-1/2}->0 needs gam>1/2", gam - Fr(1, 2) > 0)
claim("P11 A' kernel integral converges needs gam<1", gam - Fr(3, 2) - Fr(1, 2) < -1)
claim("P11 optimized Lip o(2^{j/8}): (1-g)/8<1/8 and -1+(3-g)/8<1/8", (1 - gam) / 8 < Fr(1, 8) and -1 + (3 - gam) / 8 < Fr(1, 8))
control("P11 with gam=2/5 gradient bounded", Fr(2, 5) - Fr(1, 2) >= 0)
control("P11 with gam=1 non-Lipschitz endpoint persists (A' ~ t^{gam-1} unbounded)", Fr(1) - 1 < 0)

finish("t01 continuous_work exponents")
