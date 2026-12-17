"""Independent test of the relay manuscript's resonance/sign algebra.

  R1  Lemma 7 (res): phase of the equal-sign product is (n+m)(theta-(s-s0)Om)
      with s0 = n t_c/(n+m); the opposite-sign detuning is >= m t_c on [0,t_c].
  R2  pair (t_c,n) = (3T/2,2m) gives s0=T and weight (t_c-s)/T -> 1/2 (first);
      pair (3T, m) gives s0=3T/2 and weight (t_c-s)T/T^2 -> 3/2 (second);
      then D_2 = (alpha/2) R[...] gives the 3 alpha^2/4 coefficient.
  R3  (vn): the j-th angular coefficient of V_b (D V_b = w b) on an orbit is
      (b, v_j)_X with v_j = -sin(j theta)/(pi j r^2) 1_{r-<r<r+}, and
      (w b)_j = i j x1 v_j(b)  (numerical, Plummer orbit).
  R4  (coeff) i-factor chain: (l_2)_{2m} = [6 m^2 x1 Om_E chi/2] (R C^S g, v_{3m}),
      i.e. the product of the two i's is +1 (sympy).
  R5  strict sign: with ||R-1|| <= 1/100 and ||v_j(I)-v_j^0|| <= ||v_j^0||/100,
      each normalised pairing is within 0.04 of 1, and the three-action
      integral is > 0 when both Om_E < 0 (Monte Carlo, adversarial); the one-step
      quantity frak-a is < 0.
Negative controls: wrong s0; ||R-1|| = 0.6; mixed-sign Om_E; non-twisted sign.
"""
import sys, math
import numpy as np
import sympy as sp

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

# ---------------- R1 / R2: symbolic phase algebra ---------------------------
th, s, tc, Om, n, m, T = sp.symbols('theta s t_c Omega n m T', real=True)
# S(s)A carries harmonic m with phase m(theta - s Om); S(s-t_c) q carries n(theta - (s-t_c) Om)
phA = m*(th - s*Om); phq = n*(th - (s - tc)*Om)
s0 = n*tc/(n + m)
check("R1 equal-sign phase == (n+m)(theta-(s-s0)Om)",
      sp.simplify(phA + phq - (n + m)*(th - (s - s0)*Om)) == 0)
det = sp.expand(-(phq - phA).coeff(Om))     # Omega-coefficient of opposite-sign phase (up to sign)
# opposite sign: n(theta+(t_c-s)Om) - m(theta - s Om) -> Omega coefficient n(t_c - s) + m s
detuning = n*(tc - s) + m*s
check("R1 opposite-sign detuning n t_c-(n-m)s >= m t_c for 0<=s<=t_c, n>=m",
      all(float(detuning.subs({n: nn, m: mm, tc: 1, s: ss})) >= mm - 1e-15
          for nn, mm in [(2, 1), (1, 1), (6, 3), (4, 2)] for ss in np.linspace(0, 1, 11)))
check("R2 (t_c,n)=(3T/2,2m): s0 = T", sp.simplify(s0.subs({n: 2*m, tc: sp.Rational(3, 2)*T}) - T) == 0)
check("R2 (t_c,n)=(3T,m): s0 = 3T/2", sp.simplify(s0.subs({n: m, tc: 3*T}) - sp.Rational(3, 2)*T) == 0)
check("R2 first transfer weight (t_c - s0)/T = 1/2",
      sp.simplify((sp.Rational(3, 2)*T - T)/T) == sp.Rational(1, 2))
check("R2 second transfer weight (t_c - s0) T / T^2 = 3/2",
      sp.simplify((3*T - sp.Rational(3, 2)*T)*T/T**2) == sp.Rational(3, 2))
al = sp.symbols('alpha', positive=True)
check("R2 (second): (3 alpha/2)(alpha/2) = 3 alpha^2/4",
      sp.simplify(sp.Rational(3, 2)*al*al/2 - sp.Rational(3, 4)*al**2) == 0)
negctrl("R1 NEG s0 = n t_c/(n-m) makes the equal-sign phase stationary",
        sp.simplify(phA + phq - (n + m)*(th - (s - n*tc/(n - m))*Om)) == 0)

# ---------------- R3: (vn) on a Plummer orbit -------------------------------
from scipy.integrate import solve_ivp
def dU(r): return r/(1 + r*r)**1.5
r_minus = 0.3; Lam = None
# choose an orbit by its turning points (r-, r+) = (0.3, 1.2)
U = lambda r: -1/math.sqrt(1 + r*r)
rm, rp = 0.3, 1.2
l = (U(rp) - U(rm))/(1/(2*rm**2) - 1/(2*rp**2))       # ell = L^2 from E equality
E = U(rm) + l/(2*rm**2)
def rhs(t, y): return [y[1], l/y[0]**3 - dU(y[0])]
ev = lambda t, y: y[1]; ev.direction = -1; ev.terminal = True
sol = solve_ivp(rhs, [0, 100], [rm, 0.0], events=ev, rtol=1e-12, atol=1e-13, dense_output=True, max_step=0.01)
Thalf = sol.t_events[0][0]; P = 2*Thalf; x1 = 2*np.pi/P
tt = np.linspace(0, P, 16384, endpoint=False)
def rw(t):
    t = np.mod(t, P); out = np.empty((2, t.size))
    a_ = t <= Thalf; out[:, a_] = sol.sol(t[a_])
    bt = P - t[~a_]; y = sol.sol(bt); out[0, ~a_] = y[0]; out[1, ~a_] = -y[1]
    return out
r_t, w_t = rw(tt)
b = lambda r: np.exp(-((r - 0.7)/0.2)**2)*(r > 0.05)
from scipy.integrate import cumulative_trapezoid
rr = np.linspace(0, 2.0, 200001)
Vb_tab = cumulative_trapezoid(b(rr), rr, initial=0)          # V_b(r) = int_0^r b, so D V_b = w b
Vb = lambda r: np.interp(r, rr, Vb_tab)
theta_t = x1*tt
# theta(r) on outgoing leg (0<theta<pi)
th_leg = x1*tt[tt <= Thalf]; r_leg = r_t[tt <= Thalf]
rg = np.linspace(rm, rp, 400001)
th_r = np.interp(rg, r_leg, th_leg)
worst3 = 0; worst3b = 0
for j in [1, 2, 3, 6]:
    Vj = np.mean(Vb(r_t)*np.exp(-1j*j*theta_t))
    vjb = np.trapezoid(b(rg)*(-np.sin(j*th_r)/(np.pi*j*rg**2))*rg**2, rg)    # (b, v_j)_X
    worst3 = max(worst3, abs(Vj - vjb)/abs(vjb))
    wbj = np.mean(w_t*b(r_t)*np.exp(-1j*j*theta_t))
    worst3b = max(worst3b, abs(wbj - 1j*j*x1*vjb)/abs(vjb*j*x1))
check("R3 (vn) angular coefficient of V_b equals (b, v_j)_X", worst3 < 1e-4, f"max rel {worst3:.2e}")
check("R3 (w b)_j = i j x1 v_j(b)", worst3b < 1e-4, f"max rel {worst3b:.2e}")
Vj = np.mean(Vb(r_t)*np.exp(-1j*1*theta_t))
vjb_bad = np.trapezoid(b(rg)*(+np.sin(th_r)/(np.pi*rg**2))*rg**2, rg)
negctrl("R3 NEG v_j with + sign matches", abs(Vj - vjb_bad) < 1e-4*abs(vjb_bad))

# ---------------- R4: i-factor chain in (coeff) ------------------------------
I_ = sp.I
x1s, OmE, chi, Rpair, mm = sp.symbols('x1 Omega_E chi Rpair m', real=True)
Lg3m = I_*3*mm*x1s*Rpair
l2 = -I_*2*mm*OmE*chi/2*Lg3m
check("R4 (l_2)_{2m} = 6 m^2 x1 Om_E (chi/2) (R C^S g, v_3m): real, sign of Om_E",
      sp.simplify(l2 - 6*mm**2*x1s*OmE*chi/2*Rpair) == 0)
negctrl("R4 NEG with +i in (l_2) the coefficient is still real-positive-times-Om_E",
        sp.simplify(I_*2*mm*OmE*chi/2*Lg3m - 6*mm**2*x1s*OmE*chi/2*Rpair) == 0)

# ---------------- R5: strict sign Monte Carlo --------------------------------
rng = np.random.default_rng(12345)
def rand_R(d, eps):
    A = rng.standard_normal((d, d)) + 1j*rng.standard_normal((d, d))
    A *= eps/np.linalg.norm(A, 2)
    return np.eye(d) + A
def rand_near(v0, eps, k):
    out = []
    for _ in range(k):
        e = rng.standard_normal(v0.size); e *= eps*np.linalg.norm(v0)*rng.uniform(0, 1)/np.linalg.norm(e)
        out.append(v0 + e)
    return np.array(out)
def three_action_sum(d=12, K=9, epsR=0.01, epsv=0.01, OmE_signs=None, Rfixed=None):
    v30 = rng.standard_normal(d); v20 = rng.standard_normal(d)
    R3 = rand_R(d, epsR) if Rfixed is None else Rfixed(d)
    R2 = rand_R(d, epsR) if Rfixed is None else Rfixed(d)
    V3 = rand_near(v30, epsv, K); V2 = rand_near(v20, epsv, K)
    w = rng.uniform(0.1, 1, K); q = rng.uniform(0.1, 1, K)
    OmE_ = -rng.uniform(0.2, 2, K) if OmE_signs is None else OmE_signs*rng.uniform(0.2, 2, K)
    # normalised pairings
    P3 = np.array([[np.vdot(V3[i], R3 @ V3[k]) for i in range(K)] for k in range(K)])/np.dot(v30, v30)
    P2 = np.array([[np.vdot(V2[k], R2 @ V2[i]) for k in range(K)] for i in range(K)])/np.dot(v20, v20)
    # sum over I' (a), I (b), I'' (c) of w w w OmE(I) OmE(I'') q(I'') P3[a->b] P2[b->c]
    S = np.einsum('a,b,c,b,c,c,ab,bc->', w, w, w, OmE_, OmE_, q, P3, P2)
    dev = max(np.abs(P3 - 1).max(), np.abs(P2 - 1).max())
    # one-step frak-a analogue: single 2m factor, single OmE, positive weights
    a1 = np.einsum('b,c,b,c,bc->', w, w, OmE_, q, P2)
    return S, dev, a1
devs, Ss, As = [], [], []
for _ in range(400):
    S, dev, a1 = three_action_sum()
    devs.append(dev); Ss.append(S.real); As.append(a1.real)
check("R5 each normalised pairing within 0.04 of 1 (bound 0.0303 by hand)", max(devs) < 0.04,
      f"max dev {max(devs):.4f}")
check("R5 three-action integral strictly positive (400 adversarial draws)", min(Ss) > 0, f"min {min(Ss):.3e}")
check("R5 one-step frak-a < 0", max(As) < 0, f"max {max(As):.3e}")
# hand bound: |(Rv,v')/|v0|^2 - 1| <= 0.01*1.01 + 0.01 + 0.01*1.01*1.01
check("R5 hand bound 0.01*1.01+0.01+0.01*1.01^2 < 0.04", 0.01*1.01 + 0.01 + 0.01*1.01**2 < 0.04)
check("R5 Re(1+z1)(1+z2) > 0 when |z_i| <= 0.04", 1 - 0.04 - 0.04 - 0.04**2 > 0)
# NEG: R far from 1 (adversarial phase rotation, ||R-1|| = |e^{0.9i}-1| = 0.87)
negS = []
for _ in range(50):
    S, dev, a1 = three_action_sum(Rfixed=lambda d: np.exp(0.9j)*np.eye(d))
    negS.append(S.real)
negctrl("R5 NEG R = e^{0.9i} Id (||R-1||=0.87): sum still always positive", min(negS) > 0,
        f"min {min(negS):.3e}")
negS = []
for _ in range(400):
    signs = rng.choice([-1.0, 1.0], size=9)
    S, dev, a1 = three_action_sum(OmE_signs=signs)
    negS.append(S.real)
negctrl("R5 NEG mixed-sign Om_E: sum still always positive", min(negS) > 0, f"min {min(negS):.3e}")

fails = [r for r in results if not r[2]]
for kind, name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det else ""))
print(f"t05 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
