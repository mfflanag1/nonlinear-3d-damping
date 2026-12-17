"""Independent test of feedback_window Section 7 (analytic observation from
one side): the L^2 -> sup step, the harmonic majorant on the rectangle,
three-circles halving on radii 1:2:4, and the kappa < 1/C0 threshold for
t_- = 2T - kappa log log T.
Negative controls: kappa > 1/C0; a non-harmonic 'majorant' (cosh instead
of sinh) violating a boundary condition; radii ratio 1:2:3 loses more than half.
"""
import sys, math
import numpy as np
import sympy as sp

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

# ---- L^2 -> sup with bounded derivative: s <= C eps^{2/3} M^{1/3} -----------
rng = np.random.default_rng(11)
x = np.linspace(-1, 0, 20001)
worst = 0
for _ in range(300):
    k = rng.integers(1, 30)
    f = sum(rng.standard_normal()*np.sin(rng.uniform(0, 40)*x + rng.uniform(0, 6.3)) for _ in range(k))
    M = np.max(np.abs(np.gradient(f, x)))
    eps = math.sqrt(np.trapezoid(f**2, x))
    s = np.max(np.abs(f[(x >= -0.75) & (x <= -0.25)]))
    worst = max(worst, s/(eps**(2/3)*M**(1/3)))
check("S7 sup on [-3/4,-1/4] <= C ||f||_2^{2/3} ||f'||_inf^{1/3} (C <= 2)", worst <= 2.0, f"max C {worst:.3f}")
check("S7 (T^{-1/2})^{2/3} = T^{-1/3}", sp.Rational(1, 2)*sp.Rational(2, 3) == sp.Rational(1, 3))

# ---- harmonic majorant -----------------------------------------------------
X, Y, r0, c, lT = sp.symbols('x y r_0 c logT', positive=True)
u = -c*lT*sp.cos(sp.pi*X/(2*r0))*sp.sinh(sp.pi*(r0 - Y)/(2*r0))/sp.sinh(sp.pi/2)
check("S7 majorant is harmonic", sp.simplify(sp.diff(u, X, 2) + sp.diff(u, Y, 2)) == 0)
check("S7 majorant = 0 on sides x = +-r0", sp.simplify(u.subs(X, r0)) == 0 and sp.simplify(u.subs(X, -r0)) == 0)
check("S7 majorant = 0 on top y = r0", sp.simplify(u.subs(Y, r0)) == 0)
check("S7 majorant on bottom = -c logT cos(pi x/2r0) >= -c logT",
      sp.simplify(u.subs(Y, 0) + c*lT*sp.cos(sp.pi*X/(2*r0))) == 0)
# value on the disk of radius r0/8 about (0, r0/2): fixed fraction of -c log T
un = sp.lambdify((X, Y), u.subs({c: 1, lT: 1, r0: 1}), 'numpy')
th = np.linspace(0, 2*np.pi, 721); rr = np.linspace(0, 1/8, 50)
vals = un((rr[:, None]*np.cos(th))[None].ravel(), (0.5 + rr[:, None]*np.sin(th)).ravel())
check("S7 majorant <= -0.26 c log T on the disk of radius r0/8 at the centre (fixed power saving)",
      np.max(vals) <= -0.26, f"max {np.max(vals):.4f}")
ubad = -c*lT*sp.cos(sp.pi*X/(2*r0))*sp.cosh(sp.pi*(r0 - Y)/(2*r0))/sp.cosh(sp.pi/2)
negctrl("S7 NEG cosh 'majorant' vanishes on the top edge", sp.simplify(ubad.subs(Y, r0)) == 0)

# ---- three circles 1:2:4 ---------------------------------------------------
def logM(coefs, rad, n=2048):
    z = rad*np.exp(2j*np.pi*np.arange(n)/n)
    return math.log(np.max(np.abs(np.polyval(coefs, z))))
ok = True; eq_dev = 0
for _ in range(300):
    deg = rng.integers(1, 25)
    co = rng.standard_normal(deg + 1) + 1j*rng.standard_normal(deg + 1)
    a, b, cc = logM(co, 0.25), logM(co, 0.5), logM(co, 1.0)
    ok &= b <= 0.5*a + 0.5*cc + 1e-9
check("S7 Hadamard: log M(2rho) <= (log M(rho) + log M(4rho))/2 (300 random polynomials)", ok)
for n in [1, 5, 20]:
    co = np.zeros(n + 1, complex); co[0] = 1      # z^n
    a, b, cc = logM(co, 0.25), logM(co, 0.5), logM(co, 1.0)
    eq_dev = max(eq_dev, abs(b - 0.5*a - 0.5*cc))
check("S7 halving is sharp (equality for monomials)", eq_dev < 1e-9)
# ratio 1:2:3 negative control: weight on the inner circle is log(3/2)/log 3 < 1/2
w_inner_123 = math.log(3/2)/math.log(3)
negctrl("S7 NEG radii 1:2:3 also keep at least half the exponent", w_inner_123 >= 0.5, f"{w_inner_123:.4f}")

# ---- iteration and the kappa threshold -------------------------------------
r0v = 0.2
C0 = 8*math.log(2)/r0v                         # steps of r0/8, half per step
def log_bound(logT, v, a=0.26):                # log |A_T(v)| <= -a e^{-C0 |v|} log T  (+const)
    return -a*math.exp(-C0*abs(v))*logT
def at_gT(logT, kappa):
    return log_bound(logT, kappa*math.log(logT))
kap_good, kap_bad = 0.8/C0, 1.2/C0
seq_good = [at_gT(L, kap_good) for L in [1e2, 1e4, 1e8, 1e16]]
seq_bad = [at_gT(L, kap_bad) for L in [1e2, 1e4, 1e8, 1e16]]
check("S7 kappa < 1/C0: log-bound at g_T -> -infinity (A_T -> 0)",
      all(np.diff(seq_good) < 0) and seq_good[-1] < -10, f"{np.round(seq_good,3)}")
negctrl("S7 NEG kappa > 1/C0: log-bound at g_T -> -infinity",
        all(np.diff(seq_bad) < 0) and seq_bad[-1] < -10, f"{np.round(seq_bad,5)}")
check("S7 exponent at g_T = c (log T)^{1 - C0 kappa}",
      abs(at_gT(1e8, kap_good) - (-0.26*(1e8)**(1 - C0*kap_good))) < 1e-9*abs(at_gT(1e8, kap_good)))
# steps: moving distance v needs ceil(8 v / r0) steps; exponent a 2^{-steps} >= a e^{-C0 (|v| + r0/8)}
ok = all(0.26*2.0**(-math.ceil(8*v/r0v)) >= 0.26*math.exp(-C0*(v + r0v/8)) - 1e-15
         for v in np.linspace(0, 5, 101))
check("S7 discrete step count gives e^{-C0(1+|v|)} form (C0 absorbs one step)", ok)

fails = [r for r in results if not r[2]]
for kind, name, ok_, det in results:
    print(f"{'PASS' if ok_ else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det else ""))
print(f"t09 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
