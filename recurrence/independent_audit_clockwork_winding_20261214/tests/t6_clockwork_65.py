"""T6 (clockwork Thm 3): exponent bookkeeping for eps^{-6/5}/log^2 confinement.

Symbolic (sympy) re-derivation of every constraint in Sections 7-8:
  Prop 'frozen' errors:  Fejer H^{-1/2}log H; D_n: (eps H)^{1/3} <= H^{-1/2} iff eps H^{5/2} <= 1;
                          nonlinear eps H^2 Lambda^2 <= H^{-1/2} Lambda^2 iff eps H^{5/2} <= 1.
  Lemma 'actual' Young:  eps H^3 Lambda^2 <= sqrt(H) Lambda^2 iff eps H^{5/2} <= 1.
  Crossing: blocks H* = eps^{-2/5}, per block |dE| <= C eps sqrt(H*) Lambda^2 = eps^{4/5} Lambda^2,
            D/H* blocks -> b1 <= C (eps^{6/5} D + eps^{4/5}) Lambda^2.
Also a numerical fixed-point check of Y <= C sqrt(H) L^2 + C H L sqrt(eps H (1+Y))
(iterated to its maximal solution) showing Y/(sqrt(H)L^2) stays bounded for H <= eps^{-2/5}
and blows up relative to that for H = eps^{-1/2}  (negative control: the block length cannot be
pushed beyond eps^{-2/5} by this argument, so 6/5 is the method's limit, not an overclaim).
NC2: claiming 5/4 (blocks eps^{-1/2}) must FAIL the constraint.
"""
import sympy as sp
import numpy as np
e, H, L, D = sp.symbols('epsilon H Lambda D', positive=True)
out = []
Hs = e**sp.Rational(-2, 5)
out.append(("T6a eps*H*^{5/2} == 1", sp.simplify(e*Hs**sp.Rational(5, 2)) == 1, None))
out.append(("T6b (eps H*)^{1/3} == H*^{-1/2}", sp.simplify((e*Hs)**sp.Rational(1, 3) - Hs**sp.Rational(-1, 2)) == 0, None))
out.append(("T6c eps H*^3 == sqrt(H*)", sp.simplify(e*Hs**3 - sp.sqrt(Hs)) == 0, None))
per_block = sp.simplify(e*sp.sqrt(Hs))
out.append(("T6d per-block energy change eps^{4/5}", sp.simplify(per_block - e**sp.Rational(4, 5)) == 0, per_block))
total = sp.simplify(per_block*D/Hs)
out.append(("T6e crossing budget eps^{6/5} D", sp.simplify(total - e**sp.Rational(6, 5)*D) == 0, total))
Dcross = sp.solve(sp.Eq(total*L**2, 1), D)[0]
out.append(("T6f crossing time eps^{-6/5} Lambda^{-2}", sp.simplify(Dcross - e**sp.Rational(-6, 5)/L**2) == 0, Dcross))

def maxY(eps, Hh, C=1.0):
    Lam = np.log(2/eps); Y = 0.0
    for _ in range(2000):
        Yn = C*np.sqrt(Hh)*Lam**2 + C*Hh*Lam*np.sqrt(eps*Hh*(1+Y))
        if abs(Yn-Y) < 1e-12*(1+Y): break
        Y = Yn
    return Y/(np.sqrt(Hh)*Lam**2)
ok = [maxY(eps, eps**-0.4) for eps in [1e-4, 1e-6, 1e-8, 1e-10]]
out.append(("T6g fixed point Y/(sqrt(H)Lam^2) bounded at H=eps^{-2/5}", max(ok) < 10, np.round(ok, 3)))
bad = [maxY(eps, eps**-0.5) for eps in [1e-4, 1e-6, 1e-8, 1e-10]]
out.append(("NC1 H=eps^{-1/2}: ratio bounded (expected to FAIL)", max(bad) < 10, np.round(bad, 3)))
H5 = e**sp.Rational(-1, 2)
out.append(("NC2 5/4 claim: eps*H^{5/2} <= 1 at H=eps^{-1/2} (expected to FAIL)",
            bool(sp.simplify(e*H5**sp.Rational(5, 2)).subs(e, sp.Rational(1, 10**6)) <= 1), sp.simplify(e*H5**sp.Rational(5, 2))))
for name, okk, val in out:
    print(("PASS" if okk else "FAIL"), name, val)
