"""Independent exact-rational audit of every explicit exponent ledger in the
three manuscripts (feedback_window = main.tex, relay.tex, physical_echo.tex).

Each CHECK is an inequality or identity asserted (explicitly or implicitly)
in the text.  Each NEGCTRL perturbs one hypothesis/choice and must FAIL.
Written from the TeX alone; no author script consulted.
"""
from fractions import Fraction as F
import math, sys

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    # passes (as a control) iff the perturbed condition FAILS
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

# ---------------------------------------------------------------------------
# A. feedback_window Section 8 (proof of (profile)), Lemma 6 and the closure.
# Everything is a power of T; U = T^{1/100000}.
u = F(1, 100000)            # exponent of U
def sec8(tau0, eta, h0, Upow=21, interp=F(1,13), extraU=1):
    """Return the exponents (in T) of the bracket terms and of the closure.
    bracket = (tau0 + eta tau0^-6)^{1/2} + eta^{-5/2}(h0 + h0^{-4} T^{-interp})"""
    t1 = tau0/2                                   # tau0^{1/2}
    t2 = (eta - 6*tau0)/2                         # (eta tau0^{-6})^{1/2}
    t3 = -F(5,2)*eta + h0                         # eta^{-5/2} h0
    t4 = -F(5,2)*eta - 4*h0 + interp              # eta^{-5/2} h0^{-4} T^{-1/13}
    # all four exponents are written as "decay rates": T^{-rate}
    rates = [t1, t2, t3, t4]
    bracket_rate = min(rates)
    closure_rate = bracket_rate - (Upow + extraU)*u   # U^{22} T^{-rate}
    return rates, bracket_rate, closure_rate

# paper choices: tau0=T^{-1/1500}, eta=T^{-1/200}, h0=T^{-1/65}
rates, br, cl = sec8(F(1,1500), F(1,200), F(1,65))
check("S8 bracket rate == 1/3000 (tau0^{1/2} dominates)", br == F(1,3000), f"rates={rates}")
check("S8 eta*tau0^-6 term: rate 1/2000 >= 1/3000", rates[1] == F(1,2000))
check("S8 'since 1/65-1/80 > 1/3000'", F(1,65)-F(1,80) > F(1,3000), f"{F(1,65)-F(1,80)}")
check("S8 eta^{-5/2}h0 and h0^{-4}T^{-1/13} terms equal rate 1/65-1/80",
      rates[2] == F(1,65)-F(1,80) and rates[3] == F(1,65)-F(1,80))
check("S8 U^21 * bracket decays (21/100000 < 1/3000)", F(21,100000) < F(1,3000))
check("S8 closure U^22 T^{-1/3000} = T^{-17/150000}", cl == F(17,150000), f"{cl}")
check("S8 22/100000 - 1/3000 < 0 (prompt target)", F(22,100000) - F(1,3000) < 0)
check("S8 claimed profile rate 1/10000 <= 17/150000", F(1,10000) <= F(17,150000))
# Interpolation weight between H^{-3} and H^{1/4} landing on L^2
w = F(1,13)
check("S8 interpolation weight: -3 w + (1/4)(1-w) == 0", -3*w + F(1,4)*(1-w) == 0)
# A in L^2: (T^{-1}U^4)^{1/13} (U^{1/2})^{12/13} = T^{-1/13} U^{10/13} <= T^{-1/13} U
check("S8 interpolated velocity average exponent of U: 4/13+6/13 <= 1",
      F(4,13) + F(1,2)*F(12,13) <= 1)
# Weak proximity U^{7/2}: (2U)^3 * sqrt(2U) * M eps
check("S8 weak proximity U power 3 + 1/2 = 7/2", 3 + F(1,2) == F(7,2))
check("S8 H^{-3} norm: U^{7/2} * sqrt(window 2U) = U^4", F(7,2) + F(1,2) == 4)
# Lemma 6 first estimate actually gives U^9 (<= U^20): sqrt(U * (U^7 tau0 + eta U^17 tau0^-6))
check("Lemma6 Q-norm power 9 (sqrt(U*U^17)) <= claimed 20", F(1+17,2) <= 20)
# Lemma 6 second estimate: D^2X ~ U^10, eta^{-3/2}; D X^T grad u DX ~ U^6 eta^{-5/2}; sqrt(U)
check("Lemma6 adjoint sup/grad power max(10,6)+1/2 <= 20", max(10,6)+F(1,2) <= 20)
# Continuation: ||B||_inf <= C||B||_X^{2/5};  int over 2U  = U^{4/5}(M eps)^{2/5} -> 0
check("S8 disk stop: Hoelder exponent 1-1/5 = 4/5", 1 - F(1,5) == F(4,5))
# closure needs ||r|| = o(1/U): U * U^21 * bracket -> 0
check("S8 o(1/U) requirement: (22)u < 1/3000", 22*u < F(1,3000))

# NEGATIVE CONTROLS for Section 8
_, br_bad, cl_bad = sec8(F(1,1500), F(1,200), F(1,80))        # h0 = T^{-1/80}
negctrl("S8 NEG h0=T^{-1/80}: bracket would still decay", br_bad > 0, f"rate={br_bad}")
_, br_bad2, cl_bad2 = sec8(F(1,1500), F(1,400), F(1,65))      # eta too large vs tau0^6
negctrl("S8 NEG eta=T^{-1/400}: eta*tau0^-6 decays", F(1,400) - 6*F(1,1500) > 0,
        f"eta-6tau0={F(1,400)-6*F(1,1500)}")
negctrl("S8 NEG U=T^{1/10000}: closure U^22 T^{-1/3000} decays", F(22,10000) < F(1,3000))
negctrl("S8 NEG interpolation weight 1/12 lands on L^2", -3*F(1,12) + F(1,4)*(1-F(1,12)) == 0)

# ---------------------------------------------------------------------------
# B. feedback_window Proposition 7 (confinement) exponent ledger.
def prop7(xi, Mexp=F(1,3)):
    out = {}
    # good block: F_J <= T^{-4/3+xi}; bad block count from sum F_J^2 <= c^2/T^2
    out["badcount"] = -2 - 2*(-F(4,3)+xi)                    # = 2/3 - 2 xi
    # good-block work: (M log T)^{2/3} F_J^{2/3}  ~ T^{2M/3 + 2(-4/3+xi)/3}
    out["goodwork"] = F(2,3)*Mexp + F(2,3)*(-F(4,3)+xi)       # claimed <= -2/3+2xi
    # exceptional: units = badcount + Mexp ; work (units)^{2/3} (c/T)^{2/3}
    units = out["badcount"] + Mexp
    out["units"] = units
    out["excwork"] = F(2,3)*units - F(2,3)                      # claimed -4xi/3 (=(T^{-2xi})^{2/3})
    # slow error eps0: M * (M^{2/3} F^{2/3} + (M logT)^{2/3}F^{2/3})
    out["eps0"] = Mexp + F(2,3)*Mexp + F(2,3)*(-F(4,3)+xi)     # claimed <= -1/3+2xi
    # (follow): T^{-1/10}[ (M d1)^{-1} + T^{2xi}(1+eps0/d1) ]^{1/2} at d1 = T^{-1/2-xi}
    d1 = -F(1,2) - xi
    a = -(Mexp + d1)
    eps0_relaxed = -F(1,3) + 2*xi        # the paper relaxes (log T)^{2/3} T^{2xi/3} to T^{2xi}
    b = 2*xi + (eps0_relaxed - d1)
    out["follow"] = -F(1,10) + max(a, b)/2                      # claimed worst -1/60+5xi/2
    b_sharp = 2*xi + (out["eps0"] - d1)
    out["follow_sharp"] = -F(1,10) + max(a, b_sharp)/2
    # ball shells up to T^{-1/2+xi/4}: T d1^2 T^{-xi}
    out["ballshell"] = 1 + 2*(-F(1,2)+xi/4) - xi                  # claimed -xi/2
    # large shells: h = T^{-1+xi/2}/d1 ; (d1 h)^{-1/2} sqrt(T) / T  and h T d1 T^{-xi}
    out["large1"] = -F(1,2)*(-1+xi/2) + F(1,2) - 1               # claimed -xi/4
    out["large2"] = (-1+xi/2) + 1 - xi                           # claimed -xi/2
    # tiny radii: T * (T^{-1/2-xi})^2
    out["tiny"] = 1 + 2*(-F(1,2)-xi)                              # claimed -2xi
    # slicethrough: T^{3/5} (1/T)^{4/5}
    out["slice"] = F(3,5) - F(4,5)
    return out

xi = F(1,1000)
P = prop7(xi)
check("P7 bad blocks <= T^{2/3-2xi}", P["badcount"] == F(2,3)-2*xi)
check("P7 good-block work <= T^{-2/3+2xi}", P["goodwork"] <= -F(2,3)+2*xi, f"{P['goodwork']}")
check("P7 exceptional units T^{1-2xi}", P["units"] == 1-2*xi)
check("P7 exceptional work (T^{-2xi})^{2/3} -> 0", P["excwork"] == -F(4,3)*xi and P["excwork"] < 0)
check("P7 eps0 <= T^{-1/3+2xi}", P["eps0"] <= -F(1,3)+2*xi, f"{P['eps0']}")
check("P7 (follow) worst power == -1/60 + 5xi/2", P["follow"] == -F(1,60)+F(5,2)*xi, f"{P['follow']}")
check("P7 (follow) worst power <= -4 xi", P["follow"] <= -4*xi)
check("P7 (follow) with unrelaxed eps0 is even better", P["follow_sharp"] <= P["follow"])
check("P7 ball shells sum T^{-xi/2}", P["ballshell"] == -xi/2)
check("P7 large shells T^{-xi/4}, T^{-xi/2}", P["large1"] == -xi/4 and P["large2"] == -xi/2)
check("P7 h <= d1 iff d1 >= T^{-1/2+xi/4}", (-1+xi/2) - (-F(1,2)+xi/4) == -F(1,2)+xi/4)
check("P7 tiny radii T^{-2xi}", P["tiny"] == -2*xi)
check("P7 slicethrough exponent -1/5", P["slice"] == -F(1,5))
check("P7 (pairsused) e>=T^-xi and l<=C d1^2 with d1<=T^-1/10: l=o(e^2)", -F(1,5) < -2*xi)
check("P7 (follow) for d1>T^{-1/10}: T^{-1/5}/d1 <= T^{-1/10} <= T^{-4xi}", -F(1,10) <= -4*xi)
# all shell costs summed: log T shells times T^{-xi/4} -> 0 (needs xi>0)
check("P7 Hoelder outside ball (2T)^{2/3}(c/T)^{2/3} is O(1) in T", F(2,3) - F(2,3) == 0)
# NEG controls
P_bad = prop7(F(1,100))
negctrl("P7 NEG xi=1/100: (follow) <= -4xi", P_bad["follow"] <= -4*F(1,100), f"{P_bad['follow']}")
P_bad2 = prop7(xi, Mexp=F(1,2))
negctrl("P7 NEG M=T^{1/2}: eps0 still <= T^{-1/3+2xi}", P_bad2["eps0"] <= -F(1,3)+2*xi, f"{P_bad2['eps0']}")

# ---------------------------------------------------------------------------
# C. feedback_window Theorem 2 / Corollary 4 sums.
# Level sum: sum_{parents} f^{3/2} <= q^{1/4} f_J^{3/2}; L_{I'} = L_J q^{-3/4}
lvl = F(1,4) + F(1,2)*(-F(3,4))
check("Thm2 level factor q^{1/4} * (q^{-3/4})^{1/2} = q^{-1/8}", lvl == -F(1,8))
# dyadic-N sum split: sum_N N^{-1/2} min(sqrt m, N X) ~ m^{1/4} X^{1/2}
def ngeom(m, X):
    Ns = [2**i for i in range(0, 200)]
    return sum(N**-0.5*min(math.sqrt(m), N*X) for N in Ns)
ratios = [ngeom(m, X)/(m**0.25*X**0.5) for m in [1e-6, 1e-3, 1.0] for X in [1e-12, 1e-8, 1e-4, 1.0, 1e3]]
check("Thm2 dyadic N sum <= C m^{1/4} X^{1/2} (upper bound, all regimes)", max(ratios) < 10,
      f"max ratio {max(ratios):.3f}")
# the bound is attained (not lossy) when the crossover N*=sqrt(m)/X is >= 1
r_att = ngeom(1e-3, 1e-8)/((1e-3)**0.25*(1e-8)**0.5)
check("Thm2 dyadic N sum comparable to m^{1/4}X^{1/2} when crossover in range", 0.5 < r_att < 10)
# short levels: min{a l^{-1/2}, b l^{1/2}} summed over dyadic l <= 1 -> <= C sqrt(ab)
def lgeom(a, b):
    ls = [2.0**(-i) for i in range(0, 400)]
    return sum(min(a*l**-0.5, b*l**0.5) for l in ls)
ratios = [lgeom(a, b)/math.sqrt(a*b) for a in [1e-3, 1, 1e3] for b in [1e-6, 1e-3, 1, 1e3]]
check("Thm2 short-level dyadic l sum <= C sqrt(ab)", max(ratios) < 10, f"max {max(ratios):.3f}")
# shortsum: l^{1/4} log T <= C T^{1/8} l^{3/8}  (l>=1)
check("Thm2 shortsum: L_J^{1/2} = T^{1/8} l^{3/8} >= l^{1/4}", F(1,8) >= 0 and F(3,8) >= F(1,4))
# angular tail N0 = T^16: sqrt(m) l / N0 <= m^{1/4} f^{3/2}, f >= T^{-6} sqrt(l)
check("Thm2 tail: -16 + 1 <= -9 + 3/4 for l<=T", -16 + 1 <= -9 + F(3,4))
# Chebyshev: |{Z>y}| <= C A^{2/3}(Lf)^2 y^{-4/3}; integral 2y dy over [0,1] finite
check("Thm2 truncation integrand y^{1-4/3} integrable at 0", 1 - F(4,3) > -1)
# A_* <= C(1 + A_*^{1/3}) closes (power < 1)
check("Thm2 bootstrap power 1/3 < 1", F(1,3) < 1)
# Corollary 4: high sum for q<=N^{4/5}:  N^{-1/2} * (N^{4/5})^{1/2};
#              low  sum for q> N^{4/5}:  N^{1/2} * (N^{4/5})^{-3/4}
hi = -F(1,2) + F(4,5)*F(1,2)
lo = F(1,2) - F(4,5)*F(3,4)
check("Cor4 q1 = N^{4/5} split: both N^{-1/10}", hi == -F(1,10) and lo == -F(1,10))
# general split exponent s: need -1/2 + s/2 < 0 and 1/2 - 3s/4 < 0  -> 2/3 < s < 1
def split_ok(s): return (-F(1,2) + s/2 < 0) and (F(1,2) - F(3,4)*s < 0)
check("Cor4 admissible split window 2/3 < s < 1 contains 4/5", split_ok(F(4,5)))
negctrl("Cor4 NEG split s=1/2", split_ok(F(1,2)))
negctrl("Cor4 NEG split s=1", split_ok(F(1)))
# Corollary 4: exceptional volume sqrt(T) F = S/sqrt(T) ; sigma(sigma+(sqrt T F)^{1/2})
check("Cor4 T f (sqrt(T)F)^{1/2} = S (S/sqrtT)^{1/2} -> 0", F(-1,4) < 0)
# large-angle tail: remainder on set of measure sigma^2: T*|G'|^{1/4}*T^{1/2}f^{3/2}=sigma^{1/2+3/2}
check("Cor4 remainder on large-angle set: 2/4 + 3/2 = 2", F(2,4) + F(3,2) == 2)
# Section 6 split lemma: T^{1/3} eps^{2/3} = delta^{2/3} T^{-1/3}
check("Split lemma T^{1/3}(delta/T)^{2/3} -> 0", F(1,3) - F(2,3) < 0)

# ---------------------------------------------------------------------------
# D. relay: Lemma 9, Proposition 8, Theorem 2 thresholds.
eps = F(-24,5)
b2 = eps + 1          # (1+C0) T^{-19/5+kappa}; kappa tracked separately
check("relay eps T^{1+kappa} = T^{-19/5+kappa}", b2 == F(-19,5))
L0 = F(3,7)
check("relay T^2 L0^{-1/2} = T^{25/14}", 2 - L0/2 == F(25,14))
M2 = F(25,14) + b2
b3 = (b2 + M2)/2
coef = 2 + 2*L0 + b3 - b2      # T^2 L0^2 b3 / ... coefficient in front of (T b2 + M2 + b2)
check("relay Lemma 9 coefficient exponent 2+6/7+25/28-19/5 = -1/20",
      2 + 2*L0 + F(25,28) + b2 == -F(1,20), f"{2 + 2*L0 + F(25,28) + b2}")
# the T b2 term inside parentheses must be dominated by M2 bound
check("relay Lemma 9: T^{-1/20} * T b2 << T^{25/14} b2", -F(1,20) + 1 < F(25,14))
check("relay Lemma 9 rough: T b2^{2/5} -> 0", 1 + F(2,5)*b2 < 0)
check("relay Lemma 9 d0 = L0^2 b3 -> 0 with rough M2 <= T^2 b2", 2*L0 + (b2 + (2 + b2))/2 < 0)
z1 = F(25,14) + b2 - eps
check("relay ||z1|| <= T^{39/14+kappa}", z1 == F(39,14), f"{z1}")
prod = eps + 1 + F(39,14) + 2
check("relay product remainder T^{69/70+2kappa}", prod == F(69,70), f"{prod}")
check("relay /T margin 1/70, /T^2 margin 71/70", prod - 1 == -F(1,70) and prod - 2 == -F(71,70))
check("relay kappa<1/1000 keeps 2kappa < 1/70", 2*F(1,1000) < F(1,70))
check("relay kappa<1/1000 keeps kappa < 1/20", F(1,1000) < F(1,20))
# thresholds
check("relay Thm2: 6 nu >= 5 iff k >= 11/6", 6*(F(11,6)-1) == 5)
check("relay Prop8: 24 nu/5 >= 19/5 iff k >= 43/24", F(24,5)*(F(43,24)-1) == F(19,5))
kap = F(1,2000)
gam_C1 = 1 - 5*kap/19
check("relay Prop8 C^1 Hoelder exclusion: T^{-19 g/5} <= T^{-19/5+kappa} at g=1-5k/19",
      -F(19,5)*gam_C1 == -F(19,5) + kap)
gam_inf = (19 - 5*kap)/24
check("relay Prop8 sup-norm exclusion order (19-5k)/24", -F(24,5)*gam_inf == -F(19,5)+kap)
check("relay Prop8 sup-norm exclusion order < 1 (non-trivial Hoelder)", gam_inf < 1)
negctrl("relay NEG L0=T^{1/2}: Lemma 9 coefficient decays",
        2 + 2*F(1,2) + (F(7,4)/2) + b2 < 0, f"{2 + 1 + F(7,8) + b2}")
negctrl("relay NEG eps=T^{-4}: product remainder/T^2 -> 0 (needs 1/70 margin)",
        (F(-4)+1+F(39,14)+2) - 1 < 0)
# Proposition 8 kappa conditions
a_ = F(1,10**5); sig = F(1,2); Lint = 5*10**5 + 10
kmax = min(F(1,1000), a_*sig/(8*Lint+24))
check("relay Prop8 tail T^kappa R^{-sigma}->0", kmax < a_*sig)
check("relay Prop8 mollifier T^kappa rho^sigma -> 0", kmax < a_*sig/(2*Lint+6))
check("relay Prop8 T^{-a} rho^{-L-2} -> 0", -a_ + a_*(Lint+2)/(2*Lint+6) < 0)
# Lemma 11 strip work: L d^2 + J^{2/3}(L/d)^{1/3} optimized at d=(J/L)^{2/7} -> L^{3/7}J^{4/7}
d_exp_J, d_exp_L = F(2,7), -F(2,7)
check("relay Lemma 11 optimizer balances terms",
      (1 + 2*d_exp_L, 2*d_exp_J) == (F(1)/3 - d_exp_L/3, F(2,3) - d_exp_J/3))
check("relay Lemma 11 value L^{3/7} J^{4/7}", (1+2*d_exp_L, 2*d_exp_J) == (F(3,7), F(4,7)))
check("relay Cor12 crossing work T^{3/7}(T^{-1})^{4/7} = T^{-1/7}", F(3,7) - F(4,7) == -F(1,7))
check("relay sharpness: int ||B_d||_X ds ~ d * d^{5/2} = d^{7/2}; (d^{7/2})^{4/7} = d^2",
      F(7,2)*F(4,7) == 2)
check("relay Thm2 stop: T (eps T log T)^{2/5} with eps=T^-6 -> 0", 1 + F(2,5)*(-5) < 0)
check("relay Prop8 rough support: T b2^{2/5} -> 0 with b2=T^{-19/5}", 1 - F(2,5)*F(19,5) < 0)

# ---------------------------------------------------------------------------
# E. physical_echo.
check("PE weak-l2 small-l bound 2(3/4)^{3/5}(1/4)^{2/5} < 1",
      2*(0.75**0.6)*(0.25**0.4) < 1, f"{2*(0.75**0.6)*(0.25**0.4):.6f}")
for p in [1.0, 1.25, 1.5, 1.9, 2.0]:
    pp = math.inf if p == 1 else p/(p-1)
    expo = (1/pp if pp != math.inf else 0) - 0.5
    check(f"PE L^p lower bound exponent at p={p}: -(1/p'-1/2) = 1/p - 1/2",
          abs(-expo - (1/p - 0.5)) < 1e-12)
# Corollary 2: ratio ~ delta N^{1/p-1/2} with delta ~ 1/log N diverges for p<2
def logratio(p, logN):   # log of N^{1/p-1/2}/(1+log N)
    return (1/p - 0.5)*logN - math.log(1 + logN)
ok = all(logratio(p, LN) > logratio(p, LN/2) and logratio(p, 2*LN) > logratio(p, LN)
         for p in [1.0, 1.5, 1.9, 1.99] for LN in [5e3, 5e4])
check("PE Cor2 delta/(1+log N) * N^{1/p-1/2} -> infinity (p<2; very late for p near 2)", ok)
# record when growth starts for p = 1.9: (1/p-1/2) = 1/(1+log N)
LN_star = 1/(1/1.9 - 0.5) - 1
check("PE Cor2 p=1.9 growth starts only near log N ~ 37 (N ~ 2^54)", 36 < LN_star < 38,
      f"logN*={LN_star:.2f}")
negctrl("PE NEG p=2: N^{1/p-1/2} grows", (2.0**40)**(1/2-0.5) > 1)

# ---------------------------------------------------------------------------
fails = [r for r in results if not r[2]]
for kind, name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det and not ok else ""))
print(f"t01 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
