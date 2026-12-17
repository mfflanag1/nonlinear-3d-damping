"""Independent numerical check of the stellar geometry hypotheses used by all
three manuscripts, on actual isotropic polytropes f_* = (e0-E)_+^k (G = 1,
units with 4 pi rho = psi^n, psi = e0 - U, n = k + 3/2).

Claims tested:
  (G1) D_*'' > 0 and D_*''' < 0 on the closed stellar disk and in the Kepler
       exterior  [pe Sec.2; feedback_window Sec.9; relay Sec.2-3].
  (G2) radial period p = int_0^pi Q(a+(b-a)sin^2(u/2))^{-1/2} du equals the
       period from direct orbit integration  [pe Sec.2].
  (G3) Omega_E < 0 near noncentral interior diameters  [relay Sec.3, pe Sec.2].
  (G4) l-twist at fixed (r,w): Omega_l + Omega_E/(2r^2) < 0 along the orbit,
       and the relay Sec.3 turn-derivative formula agrees with Cramer's rule
       [feedback_window (twist), relay Sec.3].
  (G5) (period) in Prop 7: c <= -Omega_E <= C uniformly as e = E-U(0) -> 0
       with l = o(e^2)  [feedback_window (period)].
  (G6) static ingredient 4 pi rho <= 3 U'/r, so 4pi rho/(4pi rho+U'/r) <= 3/4
       [pe Appendix A (strict)].
Negative controls: harmonic well (isochronous, D'''=0) and stiffened well
(D'''>0) must violate (G5)/(G3).
"""
import sys, math
import numpy as np
from scipy.integrate import solve_ivp, quad
from numpy.polynomial.legendre import leggauss

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

class Polytrope:
    def __init__(self, k):
        self.k = k; self.n = k + 1.5
        n = self.n
        def rhs(r, y):
            psi, dpsi = y
            src = max(psi, 0.0)**n
            return [dpsi, -src - 2*dpsi/r]
        r0 = 1e-6
        y0 = [1 - r0**2/6, -r0/3]
        ev = lambda r, y: y[0]
        ev.terminal = True; ev.direction = -1
        sol = solve_ivp(rhs, [r0, 1000], y0, rtol=1e-12, atol=1e-14, dense_output=True, events=ev)
        self.R = sol.t_events[0][0]
        self.sol = sol
        dpsiR = sol.sol(self.R)[1]
        self.M = self.R**2*abs(dpsiR)
        self.e0 = -self.M/self.R
    def psi(self, r):
        r = np.asarray(r, float)
        out = np.empty_like(r)
        small = r < 1e-6
        inside = (~small) & (r < self.R)
        out[small] = 1 - r[small]**2/6
        if inside.any(): out[inside] = self.sol.sol(r[inside])[0]
        out[r >= self.R] = 0.0
        return out
    def dpsi(self, r):
        r = np.asarray(r, float)
        out = np.empty_like(r)
        small = r < 1e-6
        inside = (~small) & (r < self.R)
        out[small] = -r[small]/3
        if inside.any(): out[inside] = self.sol.sol(r[inside])[1]
        out[r >= self.R] = -self.M/r[r >= self.R]**2
        return out
    def U(self, r):
        r = np.asarray(r, float)
        return np.where(r < self.R, self.e0 - self.psi(r), -self.M/np.maximum(r, 1e-300))
    def dU(self, r):   # U' = m/r^2 = -psi'
        return -self.dpsi(r)
    def rho4pi(self, r):
        return np.maximum(self.psi(r), 0)**self.n
    def D(self, s):
        s = np.asarray(s, float); return 2*s*self.U(np.sqrt(s))
    def D2(self, s):   # D'' = U'/(2r) + 2 pi rho = U'/(2r) + psi^n/2
        r = np.sqrt(np.asarray(s, float))
        with np.errstate(divide='ignore', invalid='ignore'):
            a = np.where(r > 1e-6, self.dU(r)/(2*np.maximum(r, 1e-300)), 1/6.0)
        return a + self.rho4pi(r)/2
    def D3(self, s):   # D''' = (pi/r^2)(rho - rhobar) + (pi/r) rho'  (in 4pi rho units)
        r = np.sqrt(np.asarray(s, float))
        rho = self.rho4pi(r)
        m = r**2*self.dU(r)              # 4 pi * int s^2 rho = m (G=1 units with 4 pi rho = psi^n)
        rhobar = 3*m/np.maximum(r, 1e-300)**3     # (4 pi rhobar) in same units
        drho = self.n*np.maximum(self.psi(r), 0)**(self.n-1)*self.dpsi(r)
        return (1/(4*r**2))*(rho - rhobar) + (1/(4*r))*drho

GL_u, GL_w = leggauss(48)
def Qdd(D2, a, b, y):
    """second divided difference D[a,b,y] via Hermite-Genocchi (stable)."""
    # f[x0,x1,x2] = int_0^1 int_0^{1-t1} f''(x0 + t1(x1-x0) + t2(x2-x0)) dt2 dt1
    t1 = 0.5*(GL_u + 1); w1 = 0.5*GL_w
    tot = 0.0
    for ti, wi in zip(t1, w1):
        t2 = 0.5*(1 - ti)*(GL_u + 1); w2 = 0.5*(1 - ti)*GL_w
        tot += wi*np.sum(w2*D2(a + ti*(b - a) + t2*(y - a)))
    return tot
GU, GW = leggauss(96)
def period(D2, a, b):
    u = 0.5*np.pi*(GU + 1); w = 0.5*np.pi*GW
    y = a + (b - a)*np.sin(u/2)**2
    Q = np.array([Qdd(D2, a, b, yy) for yy in y])
    return np.sum(w/np.sqrt(Q)), Q
def El(Dfun, D2, a, b):
    E = 0.5*(Dfun(b) - Dfun(a))/(b - a)
    # l = a b D[0,a,b]
    l = a*b*Qdd(D2, 0.0, a, b) if a > 0 else 0.0
    return float(E), float(l)
def Omega(D2, a, b):
    return 2*np.pi/period(D2, a, b)[0]

def derivs(Dfun, D2, a, b, h=None):
    h = h or 1e-5*(b - a)
    def F(a_, b_):
        E, l = El(Dfun, D2, a_, b_); return np.array([E, l, Omega(D2, a_, b_)])
    Fa = (F(a + h, b) - F(a - h, b))/(2*h) if a > h else (F(a + h, b) - F(a, b))/h
    Fb = (F(a, b + h) - F(a, b - h))/(2*h)
    Ea, la, Oa = Fa; Eb, lb, Ob = Fb
    J = Ea*lb - Eb*la
    OE = (Oa*lb - Ob*la)/J
    Ol = (Ob*Ea - Oa*Eb)/J
    return OE, Ol, Oa, Ob

for k in [1.2, 2.0, 3.0, 3.4]:
    P = Polytrope(k)
    R2 = P.R**2
    s = np.linspace(1e-8, R2*(1 - 1e-9), 4000)
    d2 = P.D2(s); d3 = P.D3(s)
    check(f"G1 k={k}: D''>0 on stellar disk", np.all(d2 > 0), f"min {d2.min():.3e}")
    check(f"G1 k={k}: D'''<0 on stellar disk", np.all(d3 < 0), f"max {d3.max():.3e}")
    sext = np.linspace(R2*1.0001, 25*R2, 400)
    check(f"G1 k={k}: Kepler exterior D''>0, D'''<0",
          np.all(P.D2(sext) > 0) and np.all(P.D3(sext) < 0))
    # finite-difference cross-check of D''' formula
    sm = np.linspace(0.05*R2, 0.95*R2, 50); hh = 1e-4*R2
    fd3 = (P.D2(sm + hh) - P.D2(sm - hh))/(2*hh)
    check(f"G1 k={k}: D''' formula matches finite difference",
          np.max(np.abs(fd3 - P.D3(sm)))/np.max(np.abs(fd3)) < 1e-4)
    # G6
    r = np.linspace(1e-4, P.R*(1 - 1e-9), 4000)
    ratio = P.rho4pi(r)/(P.rho4pi(r) + P.dU(r)/r)
    check(f"G6 k={k}: 4pi rho/(4pi rho + U'/r) <= 3/4", ratio.max() <= 0.75 + 1e-9,
          f"max {ratio.max():.6f}")
    if k == 2.0:
        # G2: period formula vs direct orbit integration
        a, b = 0.02*R2, 0.6*R2
        E, l = El(P.D, P.D2, a, b)
        p_formula = period(P.D2, a, b)[0]
        r0 = math.sqrt(a)
        def orb(t, y):
            rr, w = y
            return [w, l/rr**3 - float(P.dU(np.array([rr]))[0])]
        ev = lambda t, y: y[1]
        ev.direction = -1
        sol = solve_ivp(orb, [0, 50], [r0, 0.0], rtol=1e-11, atol=1e-13, events=ev, max_step=0.01)
        # first downward crossing of w=0 at outer turn = half period
        t_half = sol.t_events[0][0]
        check("G2 radial period formula = direct integration (k=2)",
              abs(2*t_half - p_formula)/p_formula < 1e-6, f"{2*t_half:.9f} vs {p_formula:.9f}")
        negctrl("G2 NEG halved-integrand formula matches", abs(2*t_half - p_formula/2)/p_formula < 1e-3)
        # G3/G4 near a noncentral interior diameter: small a, b interior
        worst_twist = -np.inf; worst_OE = -np.inf; maxdiff = 0.0
        for a in [1e-4*R2, 1e-3*R2, 5e-3*R2]:
            for b in [0.3*R2, 0.5*R2, 0.7*R2]:
                OE, Ol, Oa, Ob = derivs(P.D, P.D2, a, b)
                worst_OE = max(worst_OE, OE)
                Qa = Qdd(P.D2, a, b, a); Qb = Qdd(P.D2, a, b, b)
                for r2 in np.linspace(a, b, 9):
                    tw_cramer = Ol + OE/(2*r2)
                    dla = (1 - a/r2)/((b - a)*Qa); dlb = (b/r2 - 1)/((b - a)*Qb)
                    tw_turns = Oa*dla + Ob*dlb
                    worst_twist = max(worst_twist, tw_cramer)
                    maxdiff = max(maxdiff, abs(tw_cramer - tw_turns)/abs(tw_turns))
                check(f"G3 Omega_a<0 and Omega_b<0 at (a,b)=({a/R2:.0e},{b/R2:.1f})R^2",
                      Oa < 0 and Ob < 0, f"{Oa:.3e},{Ob:.3e}")
        check("G3 Omega_E<0 near noncentral interior diameters (k=2)", worst_OE < 0, f"max {worst_OE:.3e}")
        check("G4 l-twist at fixed (r,w) < 0 along whole orbit (k=2)", worst_twist < 0, f"max {worst_twist:.3e}")
        check("G4 relay Sec.3 turn formula == Cramer's rule", maxdiff < 1e-4, f"rel diff {maxdiff:.2e}")
        # G5: -Omega_E bounded below as e -> 0 with l = 0.01 e^2 (relative to central depth)
        vals = []
        U0 = float(P.U(np.array([0.0]))[0])
        for e in [1e-1, 3e-2, 1e-2, 3e-3, 1e-3]:
            # find (a,b) with E-U0 = e, l = 0.01 e^2 by solving in (a,b): use radial-ish orbit
            from scipy.optimize import fsolve
            def eqs(x):
                a_, b_ = np.exp(x)
                E_, l_ = El(P.D, P.D2, a_, b_)
                return [(E_ - U0)/e - 1, l_/(0.01*e**2) - 1]
            bguess = 2*e/ (P.D2(np.array([0.0]))[0]*2) * 2
            x = fsolve(eqs, [np.log(1e-4*bguess), np.log(bguess)], xtol=1e-12)
            a_, b_ = np.exp(x)
            OE, _, _, _ = derivs(P.D, P.D2, a_, b_)
            vals.append(-OE)
        vals = np.array(vals)
        check("G5 (period): -Omega_E bounded below as e->0 with l=o(e^2) (k=2)",
              vals.min() > 0.2*vals.max() and vals.min() > 0, f"-Omega_E = {np.round(vals,5)}")

# ---------------- negative controls: harmonic and stiffened wells -----------
class Model:
    def __init__(self, c4): self.c4 = c4
    def U(self, r): return r**2 + self.c4*r**4 - 1.0
    def D(self, s): return 2*s*(s + self.c4*s**2 - 1.0)
    def D2(self, s): return 4.0 + 12*self.c4*np.asarray(s, float)
for c4, label in [(0.0, "harmonic"), (0.5, "stiffened")]:
    Mo = Model(c4)
    OEs = []
    for e in [0.3, 0.1, 0.03]:
        a, b = 1e-4, e/2     # nearly radial orbits of size ~ e
        OE, _, _, _ = derivs(Mo.D, Mo.D2, a, b)
        OEs.append(OE)
    OEs = np.array(OEs)
    if label == "harmonic":
        negctrl("G5 NEG harmonic (isochronous) well: -Omega_E bounded below",
                np.all(-OEs > 1e-3), f"Omega_E={OEs}")
    else:
        negctrl("G3 NEG stiffened well (D'''>0): Omega_E<0", np.all(OEs < 0), f"Omega_E={OEs}")

fails = [r for r in results if not r[2]]
for kind, name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det else ""))
print(f"t02 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
