"""Independent tests for physical_echo (pe):

  P1  (poly) Rudin-Shapiro pair: |d_h| = N^{-1/2}, sup_{|z|=1}|p_N| <= sqrt2,
      |p|^2+|r|^2 == 2 on the circle, sum d_h^2 = 1.
  P2  Thm 13 unequal pair (xi,eta) = (sqrt3/2, 1/2): squared sum 1, max |d| = xi^j,
      circle bound sqrt2, moduli xi^l eta^(j-l) with multiplicity C(j,l),
      ||d||_{l^{2,inf}}^2 <= C j^{-1/2}, and 2(3/4)^{3/5}(1/4)^{2/5} < 1.
  P3  (lp) scalar sum sum_h d_h psi(t-2hD): L^1 ~ sqrt N, sup ~ N^{-1/2},
      L^{p'} <= C N^{1/p'-1/2}; for the unequal pair: L^2 bounded, sup ~ xi^j,
      weak-L^2 ~ j^{-1/4}.
  P4  (g_N, c_N)_H = 0 exactly when g = -D c (twist-flow model with S(t)
      a(theta) = a(theta - t Om(I))); kappa_N -> kappa as D -> infinity.
  P5  (prod): sine-product identity and the d = 2T+L requirement (sympy);
      Thm 10 profile algebra (sympy); (asymp) limit (d-T)/T -> 1.
  P6  Appendix A: -D^2 p1 = (4 pi rho + U'/r) p1 along an orbit (Plummer),
      and the integration-by-parts identity behind (strict) on one orbit.
Negative controls in each block.
"""
import sys, math, itertools
import numpy as np
import sympy as sp

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

def pair(j, xi, eta):
    p = np.array([1.0]); r = np.array([1.0])
    for _ in range(j):
        N = p.size
        zr = np.concatenate([np.zeros(N), r])
        pp = np.concatenate([p, np.zeros(N)])
        p, r = xi*pp + eta*zr, eta*pp - xi*zr
    return p, r

# ---------------- P1 Rudin-Shapiro -----------------------------------------
s2 = 1/math.sqrt(2)
ok_mod = ok_sup = ok_sum = ok_id = True
for j in range(0, 13):
    p, r = pair(j, s2, s2)
    N = 2**j
    ok_mod &= np.allclose(np.abs(p), N**-0.5) and np.allclose(np.abs(r), N**-0.5)
    ok_sum &= abs(np.sum(p**2) - 1) < 1e-12
    M = max(4096, 16*N)
    P = np.fft.fft(p, M); R = np.fft.fft(r, M)
    ok_sup &= np.max(np.abs(P)) <= math.sqrt(2) + 1e-9
    ok_id &= np.allclose(np.abs(P)**2 + np.abs(R)**2, 2.0)
check("P1 |d_h| = N^{-1/2} for N=2^j, j<=12", ok_mod)
check("P1 sum d_h^2 = 1", ok_sum)
check("P1 sup_{|z|=1} |p_N| <= sqrt2", ok_sup)
check("P1 |p|^2+|r|^2 == 2 on the circle", ok_id)
rng = np.random.default_rng(3)
d_rand = rng.choice([-1, 1], size=4096)/64
negctrl("P1 NEG random signs also obey sup <= sqrt2",
        np.max(np.abs(np.fft.fft(d_rand, 65536))) <= math.sqrt(2))

# ---------------- P2 unequal pair ------------------------------------------
xi, eta = math.sqrt(3)/2, 0.5
ok = True; weak = []
for j in range(1, 19):
    p, r = pair(j, xi, eta)
    for d in (p, r):
        ok &= abs(np.sum(d**2) - 1) < 1e-10
        ok &= abs(np.max(np.abs(d)) - xi**j) < 1e-12
        P = np.fft.fft(d, max(4096, 8*d.size))
        ok &= np.max(np.abs(P)) <= math.sqrt(2) + 1e-9
        # moduli / multiplicities
        mods = np.sort(np.abs(d))[::-1]
        exp_mods = np.sort(np.concatenate([np.full(math.comb(j, l), xi**l*eta**(j-l))
                                           for l in range(j + 1)]))[::-1]
        ok &= np.allclose(mods, exp_mods, rtol=1e-9, atol=1e-15)
    # weak l^2 norm squared: max_k k * (d*_k)^2
    mods = np.sort(np.abs(p))[::-1]
    w2 = np.max(np.arange(1, mods.size + 1)*mods**2)
    formula = max((0.75**l)*(0.25**(j - l))*sum(math.comb(j, rr) for rr in range(l, j + 1))
                  for l in range(j + 1))
    ok &= abs(w2 - formula) < 1e-12*max(1, formula)
    weak.append(w2*math.sqrt(j))
check("P2 squared sum 1, max xi^j, circle bound, multiplicities C(j,l), weak-norm formula", ok)
check("P2 j^{1/2} ||d||_{l^{2,inf}}^2 bounded (j<=18)", max(weak) < 2.0 and max(weak[8:])/min(weak[8:]) < 1.5,
      f"{np.round(weak,3)}")
# large-j check of the binomial bound directly from the formula (exact integers)
vals = []
for j in [50, 100, 200, 400]:
    best = 0.0
    tail = 0
    for l in range(j, -1, -1):
        tail += math.comb(j, l)
        v = math.exp(l*math.log(0.75) + (j - l)*math.log(0.25) + math.log(tail))
        best = max(best, v)
    vals.append(best*math.sqrt(j))
check("P2 j^{1/2} * weak-norm^2 bounded up to j=400", max(vals)/min(vals) < 1.3, f"{np.round(vals,4)}")
check("P2 2(3/4)^{3/5}(1/4)^{2/5} < 1", 2*0.75**0.6*0.25**0.4 < 1, f"{2*0.75**0.6*0.25**0.4:.5f}")
# the split l >= theta j needs (a) theta > 1/2 (geometric binomial tail, ratio (1-theta)/theta < 1)
# and (b) 2(3/4)^theta(1/4)^(1-theta) < 1, i.e. theta < log2/log3 = 0.6309
def split_ok(th): return ((1 - th)/th < 1) and (2*0.75**th*0.25**(1 - th) < 1)
check("P2 split threshold 3/5 lies in the admissible window (1/2, log2/log3)", split_ok(0.6),
      f"window (0.5, {math.log(2)/math.log(3):.4f})")
negctrl("P2 NEG threshold 2/3 (> log2/log3) admissible", split_ok(2/3), f"{2*0.75**(2/3)*0.25**(1/3):.4f}")
negctrl("P2 NEG threshold 1/2 admissible (tail ratio not < 1)", split_ok(0.5))

# ---------------- P3 scalar sums ------------------------------------------
def scalar_sum(d, D, dt=0.05):
    N = d.size
    t = np.arange(-6, 2*D*(N - 1) + 6, dt)
    psi = lambda x: np.exp(-x**2)
    f = np.zeros_like(t)
    for h, dh in enumerate(d):
        c = 2*h*D
        lo = np.searchsorted(t, c - 6); hi = np.searchsorted(t, c + 6)
        f[lo:hi] += dh*psi(t[lo:hi] - c)
    return t, f, dt
L1s, sups, Lps = [], [], []
Ns = [2**j for j in range(2, 12)]
pp = 3.0      # p' = 3  <->  p = 3/2
for j in range(2, 12):
    p, _ = pair(j, s2, s2)
    t, f, dt = scalar_sum(p, 1.0)
    L1s.append(np.sum(np.abs(f))*dt); sups.append(np.max(np.abs(f)))
    Lps.append((np.sum(np.abs(f)**pp)*dt)**(1/pp))
sl1 = np.polyfit(np.log(Ns), np.log(L1s), 1)[0]
ssup = np.polyfit(np.log(Ns), np.log(sups), 1)[0]
slp = np.polyfit(np.log(Ns), np.log(Lps), 1)[0]
check("P3 L^1 of scalar sum ~ N^{1/2}", abs(sl1 - 0.5) < 0.03, f"slope {sl1:.3f}")
check("P3 sup of scalar sum ~ N^{-1/2}", abs(ssup + 0.5) < 0.03, f"slope {ssup:.3f}")
check("P3 L^{p'} (p'=3) <= C N^{1/p'-1/2} (slope <= -1/6 + 0.03)", slp <= 1/3 - 0.5 + 0.03, f"slope {slp:.3f}")
# with D=1 the Gaussian translates overlap (spacing 2): constants, not exponents, change
# unequal pair
L2u, supu, wku = [], [], []
js = list(range(4, 15))
for j in js:
    p, _ = pair(j, xi, eta)
    t, f, dt = scalar_sum(p, 1.0)
    L2u.append(math.sqrt(np.sum(f**2)*dt)); supu.append(np.max(np.abs(f)))
    fs = np.sort(np.abs(f))[::-1]
    cums = np.cumsum(fs)*dt
    meas = np.arange(1, fs.size + 1)*dt
    wku.append(np.max(cums/np.sqrt(meas)))
check("P3 unequal: L^2 of scalar sum bounded", max(L2u) < 2.0 and max(L2u)/min(L2u) < 1.5,
      f"{np.round(L2u,3)}")
rat = np.array(supu)/np.array([xi**j for j in js])
check("P3 unequal: sup = O(xi^j)", rat.max() < 3.0, f"{np.round(rat,3)}")
wk = np.array(wku)*np.array(js)**0.25
check("P3 unequal: weak-L^2 (sup |E|^{-1/2} int_E) = O(j^{-1/4})", wk.max()/wk.min() < 1.6,
      f"j^(1/4)*weak = {np.round(wk,3)}")
negctrl("P3 NEG unequal sup ~ N^{-1/2} (i.e. equal-coefficient rate)",
        np.polyfit(np.log([2.0**j for j in js]), np.log(supu), 1)[0] < -0.45)

# ---------------- P4 (g_N, c_N) = 0 and kappa_N -> kappa --------------------
# action variable I in [0,1] with Om(I) = 1 - 0.5 I (twist); functions on (I, theta)
nI, nth = 4000, 64
I = (np.arange(nI) + 0.5)/nI; wI = 1.0/nI
th = 2*np.pi*np.arange(nth)/nth
Om = 1 - 0.5*I
def S(t, coeffs):          # coeffs[k][iI] = Fourier coefficient of e^{i k theta}
    return {k: v*np.exp(-1j*k*t*Om) for k, v in coeffs.items()}
def inner(a, b):           # (a,b)_H with P = 1 weight, normalized theta measure
    return sum(np.sum(np.conj(a[k])*b.get(k, 0))*wI for k in a).real
amp = np.exp(-((I - 0.5)/0.1)**2)
c = {2: amp*(1 + 0.3*I), -2: amp*(1 + 0.3*I)}                 # real function
g = {k: -(1j*k*Om)*v for k, v in c.items()}                   # g = -D c, D = Om d/dtheta
def poly_apply(d, shift, coeffs):
    out = {k: 0*v for k, v in coeffs.items()}
    for h, dh in enumerate(d):
        Sh = S(-h*shift, coeffs)
        for k in out: out[k] = out[k] + dh*Sh[k]
    return out
p8, _ = pair(3, s2, s2)
for D in [0.7, 3.0, 11.0]:
    gN = poly_apply(p8, D, g); cN = poly_apply(p8, D, c)
    check(f"P4 (g_N, c_N)_H == 0 for D={D}", abs(inner(gN, cN)) < 1e-10*math.sqrt(inner(gN, gN)*inner(cN, cN)),
          f"{inner(gN,cN):.3e}")
gbad = {k: (1 + 0.5*I)*v for k, v in c.items()}               # not of the form -D c
gNb = poly_apply(p8, 3.0, gbad); cN = poly_apply(p8, 3.0, c)
negctrl("P4 NEG (g_N,c_N)=0 when g is not -Dc", abs(inner(gNb, cN)) < 1e-10*math.sqrt(inner(gNb, gNb)*inner(cN, cN)),
        f"{inner(gNb,cN):.3e}")
# kappa_N -> kappa for a toy "outgoing" g+ = g + (phase-mixed perturbation)
gplus = {k: v + 0.4*amp*np.exp(1j*k*3*I) for k, v in g.items()}
kap = inner(gplus, c)
devs = []
for D in [2.0, 20.0, 200.0, 2000.0]:
    kN = inner(poly_apply(p8, D, gplus), poly_apply(p8, D, c))
    devs.append(abs(kN - kap))
check("P4 kappa_N -> kappa as D -> infinity (weak free decay)", devs[-1] < 0.05*abs(kap) and devs[-1] < devs[0],
      f"|kappa_N-kappa| = {np.round(devs,5)}, kappa={kap:.4f}")

# ---------------- P5 symbolic: (prod), (jump), profile ----------------------
th_, Om_, s_, L_, T_, D_, h_, m_ = sp.symbols('theta Omega s L T D h m', real=True)
dd = sp.Symbol('d', real=True)
X = m_*(th_ - Om_*(s_ + L_)); Y = m_*(th_ - Om_*(s_ - dd - 2*h_*D_))
target = 2*m_*(th_ - Om_*(s_ - T_ - h_*D_))
check("P5 (prod) sum of sine arguments = 2m(theta - Om(s-T-hD)) when d = 2T+L",
      sp.simplify((X + Y).subs(dd, 2*T_ + L_) - target) == 0)
check("P5 (prod) difference of sine arguments is theta-free (action function)",
      sp.diff(sp.expand(X - Y), th_) == 0)
check("P5 sin X sin Y = [cos(X-Y) - cos(X+Y)]/2 (coefficient -1/2)",
      sp.simplify(sp.expand_trig(sp.sin(X)*sp.sin(Y) - (sp.cos(X - Y) - sp.cos(X + Y))/2)) == 0)
negctrl("P5 NEG d = 2T (no L) still gives the resonant argument",
        sp.simplify((X + Y).subs(dd, 2*T_) - target) == 0)
Y_half = m_*(th_ - Om_*(s_ - dd - h_*D_))
negctrl("P5 NEG reading shifts hD (not 2hD) still give the resonant argument",
        sp.simplify((X + Y_half).subs(dd, 2*T_ + L_) - target) == 0)
t_, Cm, Cp = sp.symbols('t C_minus C_plus', real=True)
lhs = -(t_/T_)*Cm + Cm + ((t_ - T_)/T_)*Cp
check("P5 Thm 10: -(t/T)C- + C- + ((t-T)/T)C+ == ((t-T)/T)(C+ - C-)",
      sp.simplify(lhs - ((t_ - T_)/T_)*(Cp - Cm)) == 0)
check("P5 (middle)+(jump): (1/2T) * (d-T) * 2 sigma tau kappa -> sigma tau kappa as d/T -> 2",
      sp.limit(((2*T_ + L_) - T_)/T_, T_, sp.oo) == 1)
check("P5 Thm 10 variant L/T -> l gives (1+l) factor",
      sp.limit(((2*T_ + sp.Symbol('l', positive=True)*T_) - T_)/T_, T_, sp.oo) == 1 + sp.Symbol('l', positive=True))

# ---------------- P6 Appendix A identity on a Plummer orbit ----------------
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
fourpirho = lambda r: 3/(1 + r*r)**2.5          # Plummer, G=M=b=1
dU = lambda r: r/(1 + r*r)**1.5
l = 0.05
def rhs(t, y): return [y[1], l/y[0]**3 - dU(y[0])]
tt = np.linspace(0, 40, 40001)
sol = solve_ivp(rhs, [0, 40], [0.4, 0.0], t_eval=tt, rtol=1e-12, atol=1e-13)
r, w = sol.y
p1 = r*w
sp1 = CubicSpline(tt, p1)
d2 = sp1(tt, 2)
pred = -(fourpirho(r) + dU(r)/r)*p1
sl = slice(100, -100)
err = np.max(np.abs(d2[sl] - pred[sl]))/np.max(np.abs(pred[sl]))
check("P6 -D^2 p1 = (4 pi rho + U'/r) p1 along an orbit (Plummer)", err < 1e-5, f"rel err {err:.2e}")
pred_bad = -(dU(r)/r)*p1
err_b = np.max(np.abs(d2[sl] - pred_bad[sl]))/np.max(np.abs(pred_bad[sl]))
negctrl("P6 NEG dropping 4 pi rho still matches", err_b < 1e-3, f"rel err {err_b:.2e}")
# static ratio 4 pi rho/(4 pi rho + U'/r) <= 3/4 for Plummer (max at centre)
rr = np.linspace(1e-4, 20, 20001)
ratio = fourpirho(rr)/(fourpirho(rr) + dU(rr)/rr)
check("P6 Plummer 4pi rho/(4pi rho + U'/r) <= 3/4 (equality only at r=0)", ratio.max() <= 0.75 + 1e-9,
      f"max {ratio.max():.6f}")
# one-orbit integration-by-parts identity behind (strict):
#   int |D u|^2 = int p1^2 |D(u/p1)|^2 + (4 pi rho + U'/r) |u|^2  over a period,
# for u = p1 * phi(t) with phi smooth periodic (u vanishes at turns where p1 = 0)
ev = lambda t, y: y[1]; ev.direction = -1; ev.terminal = True
s1 = solve_ivp(rhs, [0, 40], [0.4, 0.0], events=ev, rtol=1e-12, atol=1e-13, dense_output=True)
Th = s1.t_events[0][0]; Pd = 2*Th
tp = np.linspace(0, Pd, 20001)
def rw(t):
    t = np.mod(t, Pd); out = np.empty((2, t.size)); a = t <= Th
    out[:, a] = s1.sol(t[a]); y = s1.sol(Pd - t[~a]); out[0, ~a] = y[0]; out[1, ~a] = -y[1]
    return out
R_, W_ = rw(tp)
P1 = R_*W_
phi = 0.7 + np.cos(2*np.pi*tp/Pd) + 0.3*np.sin(4*np.pi*tp/Pd)
dphi = (-2*np.pi/Pd)*np.sin(2*np.pi*tp/Pd) + 0.3*(4*np.pi/Pd)*np.cos(4*np.pi*tp/Pd)
u = P1*phi
Du = CubicSpline(tp, u, bc_type='periodic')(tp, 1)
lhs_ = np.trapezoid(Du**2, tp)
rhs_ = np.trapezoid(P1**2*dphi**2 + (fourpirho(R_) + dU(R_)/R_)*u**2, tp)
check("P6 integration-by-parts identity on one orbit", abs(lhs_ - rhs_)/lhs_ < 1e-5,
      f"{lhs_:.8f} vs {rhs_:.8f}")
rhs_bad = np.trapezoid(P1**2*dphi**2 + (dU(R_)/R_)*u**2, tp)
negctrl("P6 NEG identity without 4 pi rho", abs(lhs_ - rhs_bad)/lhs_ < 1e-3)

fails = [r for r in results if not r[2]]
for kind, name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det else ""))
print(f"t07 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
