"""T06  exponent bookkeeping and quantified endpoints (independent re-derivation).

virial Thm 13 / Cor 14 / Thm 15 / Thm 12 / Thm 11 / Thm 1, angle_time Thm 1,3,7,
Lemma 6, Thm 15, Thm 16.  Exact rational checks with sympy, then a numerical
integration of the endpoint ODEs used to bound the interval lengths.
Negative controls: parameters just outside the stated ranges break the
absorption steps.
"""
import numpy as np
import sympy as sp

k, a_, d_ = sp.symbols("k alpha delta", positive=True)
gam = (2 * k + 1) / (2 * (k + 1))
fails = []


def check(name, cond):
    ok = bool(cond)
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


ks = [sp.Rational(101, 100), sp.Rational(3, 2), 2, 3, sp.Rational(349, 100)]
# ---- virial Thm 13
check("gamma<1 on (1,7/2)", all(gam.subs(k, x) < 1 for x in ks))
check("1/gamma = 1 + 1/(2k+1)", sp.simplify(1 / gam - (1 + 1 / (2 * k + 1))) == 0)
for x in ks:
    g = gam.subs(k, x)
    al = sp.Rational(4, 5) * g
    check(f"k={x}: absorption 5a/2-2g>=0 at a=4g/5", 5 * al / 2 - 2 * g >= 0)
    check(f"k={x}: length restriction 3a>2g", 3 * al > 2 * g)
    check(f"k={x}: delta*D^2 -> 0 exponent (3k-3)/k>0", (3 * x - 3) / x > 0)
    check(f"k={x}: Cor14 6g/5 < 9/7", sp.Rational(6, 5) * g < sp.Rational(9, 7))
g32 = gam.subs(k, sp.Rational(3, 2))
check("k=3/2: (tol,dur,force) = (16/25,24/25,56/25)",
      (sp.Rational(4, 5) * g32, sp.Rational(6, 5) * g32, sp.Rational(14, 5) * g32)
      == (sp.Rational(16, 25), sp.Rational(24, 25), sp.Rational(56, 25)))
check("abstract: 2g - 4g/5 = 24/25 at 3/2", 2 * g32 - sp.Rational(4, 5) * g32 == sp.Rational(24, 25))
# ---- virial Thm 15 parameter algebra: mu = eps^{2g}/delta^2, delta = eps^beta
e, beta = sp.symbols("epsilon beta", positive=True)
for x in ks:
    g = gam.subs(k, x)
    for b in (sp.Rational(4, 5) * g, sp.Rational(1, 2) * g, 0):
        mu2_over_delta = 4 * g - 5 * b         # exponent of eps in mu^2/delta
        check(f"k={x} beta={b}: mu^2/delta bounded (exp>=0)", mu2_over_delta >= 0)
        check(f"k={x} beta={b}: delta^2 mu = eps^2g", sp.simplify(2 * b + (2 * g - 2 * b) - 2 * g) == 0)
    check(f"k={x}: endpoint force exponent 6g-16g/5 = 14g/5",
          sp.simplify(6 * g - 4 * sp.Rational(4, 5) * g - sp.Rational(14, 5) * g) == 0)
# ---- virial Thm 12 floor
N = sp.symbols("N", positive=True)
check("Thm12: b=N^(1/12) balances b^10 and N/b^2 at N^(5/6)",
      sp.simplify(sp.Rational(10, 12) - (1 - sp.Rational(2, 12))) == 0 and sp.Rational(10, 12) == sp.Rational(5, 6))
check("Thm12: N<=T^-4 => T<=eps^-(3/5) from N^(5/6)", sp.Rational(2, 1) / (4 * sp.Rational(5, 6)) == sp.Rational(3, 5))
check("Thm12: p2=1+1/k branch gives k/(k+1)", sp.simplify(2 / (4 * (1 + 1 / k) / 2) - k / (k + 1)) == 0)
check("Thm12: at k=3/2 both powers 3/5", (sp.Rational(3, 2) / sp.Rational(5, 2)) == sp.Rational(3, 5))
# ---- virial Thm 11 margins on 29/20<k<31/20, eta1=1/16, p1=17/16
eta, p1 = sp.Rational(1, 16), sp.Rational(17, 16)
for x in (sp.Rational(29, 20), sp.Rational(3, 2), sp.Rational(31, 20)):
    check(f"Thm11 k={x}: k p1 > 3/2", x * p1 > sp.Rational(3, 2))
    check(f"Thm11 k={x}: thin exponent 1/3-2k eta > 0", sp.Rational(1, 3) - 2 * x * eta > 0)
    check(f"Thm11 k={x}: 2k eta < 1/2 (trace edge)", 2 * x * eta < sp.Rational(1, 2))
    if x <= sp.Rational(3, 2):
        q = 2 * (x + 1) / (x - 1)
        check(f"Thm12 k={x}: k eta q < 1 (value {sp.nsimplify(x*eta*q)})", x * eta * q < 1)
check("Thm11: dyadic exponent 2-16/(7p1) < 0", 2 - sp.Rational(16, 7) / p1 < 0)
# NC for Thm 12's lower index: k eta q at k slightly below 29/20 still <1? report where it reaches 1
kk = sp.symbols("kk", positive=True)
root = sp.nsolve(kk * eta * 2 * (kk + 1) / (kk - 1) - 1, kk, 1.4)
print(f"     (k eta q = 1 at k = {float(root):.4f}; the paper's lower bound 29/20 = 1.45 lies above it)")
# ---- virial Thm 1 tail and fibre exponents
check("Thm1: -W' >= cW^{4/3} => W <= C a^-3", sp.Rational(1, 1) / (sp.Rational(4, 3) - 1) == 3)
check("Thm1: l1 = N^(1/7) balances l1^-3/2 N^1/2 = l1^2 at N^(2/7)",
      sp.Rational(-3, 2) * sp.Rational(1, 7) + sp.Rational(1, 2) == 2 * sp.Rational(1, 7) == sp.Rational(2, 7))
check("Thm1: T^(1+3/7) W^(4/7) <= T^(-2/7)", 1 + sp.Rational(3, 7) - 3 * sp.Rational(4, 7) == sp.Rational(-2, 7))
# ---- angle_time Thm 1 absorption, Lemma 6 ledger, Thm 3, Thm 7 table
h = sp.symbols("h", positive=True)
check("angle Thm1: h^{7/4} eps <= h^{-1/4} at eps=h^-2", sp.Rational(7, 4) - 2 == sp.Rational(-1, 4))
check("angle Thm1: h^{7/4} eps^{2/3} <= h^{5/12}", sp.Rational(7, 4) - sp.Rational(4, 3) == sp.Rational(5, 12))
check("angle Thm1: h (eps Y)^{2/5} <= h^{1/5} Y^{2/5}", 1 - sp.Rational(4, 5) == sp.Rational(1, 5))
check("angle Thm1: Young h^{1/5}Y^{2/5} <= Y/4 + C h^{1/3}", sp.Rational(1, 5) * sp.Rational(5, 3) == sp.Rational(1, 3))
check("angle Lemma6: 1/2+5/32 < 3/4", sp.Rational(1, 2) + sp.Rational(5, 32) < sp.Rational(3, 4))
check("angle Lemma6: sum ||A_n|| exponent N^-11/8 summable", sp.Rational(11, 8) > 1)
check("angle Thm3: eps * eps^{-1/4} * (D eps^{1/2}+1) = eps^{5/4} D + eps^{3/4}",
      sp.Rational(1) - sp.Rational(1, 4) + sp.Rational(1, 2) == sp.Rational(5, 4))
for name, Hw_exp, lam_Hw, beta_ in [("row1", sp.Rational(4, 7), 0, sp.Rational(5, 4)),
                                     ("row2", sp.Rational(2, 3), -4, 1)]:
    # h = eps^{-Hw_exp} Lambda^{lam_Hw}
    zeta_e = 1 - Hw_exp * (beta_ + sp.Rational(1, 2))       # eps exponent of zeta
    zeta_L = lam_Hw * (beta_ + sp.Rational(1, 2))
    alpha_e = 1 - Hw_exp * sp.Rational(3, 2)
    alpha_L = lam_Hw * sp.Rational(3, 2)
    e23 = sp.Rational(2, 3) - Hw_exp
    check(f"angle Thm7 {name}: zeta<=1 (eps exp {zeta_e}, Lambda exp {zeta_L})",
          zeta_e > 0 or (zeta_e == 0 and zeta_L <= 0))
    check(f"angle Thm7 {name}: alpha Lambda^3 = o(1)", alpha_e > 0 or (alpha_e == 0 and alpha_L + 3 < 0))
    check(f"angle Thm7 {name}: alpha Lambda^6 bounded (for sqrt absorption)",
          alpha_e > 0 or (alpha_e == 0 and alpha_L + 6 <= 0))
    check(f"angle Thm7 {name}: eps^(2/3) h <= 1", e23 > 0 or (e23 == 0 and lam_Hw <= 0))
    Tb_e = Hw_exp / 2 + 1
    print(f"     {name}: T_b = sqrt(H_w)/(eps Lambda^4) = eps^-{Tb_e} Lambda^{lam_Hw/2 - 4}")
check("angle Thm7 row1 T_b exponent 9/7", sp.Rational(4, 7) / 2 + 1 == sp.Rational(9, 7))
check("angle Thm7 row2 T_b exponent 4/3", sp.Rational(2, 3) / 2 + 1 == sp.Rational(4, 3))
# NC: a longer work window H_w = eps^{-3/5} in row 1 breaks zeta <= 1
check("NC-expected-to-fail: angle Thm7 with H_w=eps^-3/5 keeps zeta<=1",
      1 - sp.Rational(3, 5) * (sp.Rational(5, 4) + sp.Rational(1, 2)) >= 0)
_nc = "NC-expected-to-fail: angle Thm7 with H_w=eps^-3/5 keeps zeta<=1"
fails.remove(_nc) if _nc in fails else fails.append("NC unexpectedly passed")
# angle Thm 16
check("angle Thm16: d=eps^(1/5): d^10=eps^2", 10 * sp.Rational(1, 5) == 2)
check("angle Thm16: d^(15/2)/eps = eps^(1/2)", sp.Rational(15, 2) * sp.Rational(1, 5) - 1 == sp.Rational(1, 2))
check("angle Thm16: eps^2 t d^(3/2) <= d^(15/2) through t = eps^(-4/5)",
      sp.Rational(15, 2) * sp.Rational(1, 5) - 2 - sp.Rational(3, 2) * sp.Rational(1, 5) == sp.Rational(-4, 5))
check("angle Thm16: eps^(7/3) t <= eps^(3/2) through eps^(-5/6)",
      sp.Rational(3, 2) - 2 - sp.Rational(1, 3) == sp.Rational(-5, 6))
check("angle Thm15: eps/sqrt(S) at S=eps^-2/3 is eps^(4/3)", 1 + sp.Rational(1, 3) == sp.Rational(4, 3))

# ---- numerical endpoint ODE for virial Thm 13: maximal T
print("virial Thm13 endpoint ODE (worst case Y' = c max{eps^4g, min(Y^2/delta^2, Y/D^2)}):")
for kv in (1.2, 1.5, 3.0):
    g = (2 * kv + 1) / (2 * (kv + 1))
    rat = []
    trend = {0.8: [], 1.0: []}
    for ep in (1e-2, 1e-3, 1e-4, 1e-5, 1e-7, 1e-9):
        for fac in (0.8, 1.0):
            al = fac * g
            dl = 0.1 * ep**al
            tau = dl ** (1 / kv)
            D2 = 1 + abs(np.log(tau)) + tau ** (2 * kv - 3)
            Y0, Y1 = ep ** (4 * g), (1 + D2) * dl**2
            ys = np.geomspace(Y0, Y1, 20001)
            rate = np.maximum(ep ** (4 * g), np.minimum(ys**2 / dl**2, ys / D2))
            Tmax = 1 + np.trapezoid(1 / rate, ys)
            rat.append(Tmax / (dl * ep ** (-2 * g)))
            trend[fac].append(rat[-1])
    for fac in trend:
        print(f"   k={kv} alpha={fac}g: T/(delta eps^-2g) at eps=1e-2..1e-9: "
              + " ".join(f"{x:.2f}" for x in trend[fac]))
        # bounded: non-increasing tail as eps -> 0 (v1 used a fixed threshold 20: misdesigned)
        check(f"Thm13 ODE k={kv} alpha={fac}g: ratio bounded (non-increasing for eps<=1e-4)",
              trend[fac][-1] <= trend[fac][3] * 1.05 and trend[fac][3] <= trend[fac][2] * 1.05)
# NC: alpha below 4g/5 makes the absorbed coefficient delta^{5/2} eps^{-2g} blow up
g = gam.subs(k, sp.Rational(3, 2))
expo = sp.Rational(5, 2) * sp.Rational(7, 10) * g - 2 * g
print(f"NC alpha=0.7 g: exponent of absorbed coefficient = {expo} (<0 means it diverges)")
check("NC alpha<4g/5 diverges (expected)", expo < 0)
print("PASS T06 exponent bookkeeping, endpoint ODEs and controls" if not fails else f"FAIL T06 {fails}")
