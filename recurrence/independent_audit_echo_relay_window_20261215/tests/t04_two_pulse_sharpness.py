"""Independent test of feedback_window Proposition 8 (Two prescribed pulses).

Toy: one degree of freedom (E, theta), free flow theta' = Omega(E), E' = 0;
two delta energy kicks E -> E + (s0/T) g(E, theta) at t = aT and t = b1 T.
Measurement over [0,T] (paper: a=0, d=T):
    LHS = int A0(z) [ q(flow z) - q(free z) - L b(z) ] dz
    A0  = chi(E) cos(theta - c T Omega(E)),  c = 1 - a - b1,  q = cos(theta),
    L b = (d_theta q)(Phi_T z) Omega_E int_0^T (T-s) (w b)(Phi_s z) ds.
Paper's claim: LHS = (s0^2/2)(1-b1)^2 int chi Q^2 |j_{-1}|^2 dz + O(s0^3) + o_T(1),
with Q = Omega_E and j_{-1} the e^{-i phi} coefficient of J (= g for delta pulses).

Negative controls:
  NEG-1  dynamics with the phase transport of the second pulse switched off
         (second kick evaluated at the *free* phase): coefficient must change
         to (1-a)(1-b1)/2, i.e. the paper's (1-b1)^2/2 must NOT fit.
  NEG-2  rationally dependent times a=1/10, b1=11/20 = (1+a)/2 with a third angular
         harmonic in g: an extra resonance (j,k)=(-3,3) appears, so the
         paper's formula must NOT fit.
"""
import sys, math
import numpy as np
from numpy.polynomial.legendre import leggauss

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

Om0, Qc, Q2 = 1.0, -0.6, 0.15          # Omega(E) = Om0 + Qc E + Q2 E^2 (nonlinear twist)
def Om(E): return Om0 + Qc*E + Q2*E**2
def OmE(E): return Qc + 2*Q2*E
def G(E): return 1.0 + 0.3*E            # action dependence of the odd kick profile
def chi(E): return np.where(np.abs(E) < 1, np.exp(-1/np.maximum(1 - E**2, 1e-300)), 0.0)

_x16, _w16 = leggauss(16)
def composite_gl(npanel, lo=-1.0, hi=1.0):
    """Composite 16-point Gauss-Legendre rule (leggauss(n) for huge n is O(n^3))."""
    e = np.linspace(lo, hi, npanel + 1); h = np.diff(e)
    x = (0.5*(e[:-1] + e[1:])[:, None] + 0.5*h[:, None]*_x16[None, :]).ravel()
    w = (0.5*h[:, None]*_w16[None, :]).ravel()
    return x, w

def make_g(beta, h=3):
    def g(E, th): return G(E)*(np.sin(th) + beta*np.sin(h*th))
    return g

def lhs(T, s0, a, b1, g, transport=True, npanel=None, nth=96):
    c = 1 - a - b1
    npanel = npanel or int(max(200, 0.6*T))      # <= ~10 rad of total phase per 16-pt panel
    xE, wE = composite_gl(npanel)               # E in (-1,1)
    th0 = 2*np.pi*np.arange(nth)/nth
    E0 = xE[:, None]; TH0 = th0[None, :]
    # free reference
    th_free = TH0 + T*Om(E0)
    # true kicked dynamics
    th_a = TH0 + a*T*Om(E0)
    E1 = E0 + (s0/T)*g(E0, th_a)
    th_b = th_a + (b1 - a)*T*Om(E1)
    if not transport:                   # NEG-1: second kick sees the free phase
        th_b_kick = TH0 + b1*T*Om(E0)
    else:
        th_b_kick = th_b
    E2 = E1 + (s0/T)*g(E1, th_b_kick)
    th_T = th_b + (1 - b1)*T*Om(E2)
    # linearised response along the free flow
    lin = -np.sin(th_free)*OmE(E0)*s0*((1 - a)*g(E0, TH0 + a*T*Om(E0))
                                        + (1 - b1)*g(E0, TH0 + b1*T*Om(E0)))
    integrand = chi(E0)*np.cos(TH0 - c*T*Om(E0))*(np.cos(th_T) - np.cos(th_free) - lin)
    return float(np.sum(wE[:, None]*integrand)*(2*np.pi/nth))

def K_formula(beta):
    # int chi Q^2 |j_{-1}|^2 dz,  j_{-1} = coefficient of e^{-i phi} in G sin(phi): |.|^2 = G^2/4
    xE, wE = composite_gl(400)
    return float(2*np.pi*np.sum(wE*chi(xE)*OmE(xE)**2*G(xE)**2/4))

a, b1 = math.sqrt(2)/8, math.sqrt(3)/4
K = K_formula(0.0)
pred = 0.5*(1 - b1)**2*K
pred_notransport = 0.5*(1 - a)*(1 - b1)*K
print(f"a={a:.6f} b1={b1:.6f} c={1-a-b1:.6f}  K={K:.6e}  paper coef (1-b1)^2/2 K = {pred:.6e}")

# T -> infinity at fixed s0, then s0 -> 0 (Richardson in s0 removes O(s0^3))
coef = {}
for T in [400.0, 1600.0, 6400.0]:
    vals = []
    for s0 in [0.02, 0.04]:
        vals.append(lhs(T, s0, a, b1, make_g(0.0))/s0**2)
    # O(s0^3)/s0^2 = O(s0): linear extrapolation in s0 to s0 -> 0
    coef[T] = 2*vals[0] - vals[1]
    print(f"T={T:7.0f}: LHS/s0^2 at s0=.02,.04 = {vals[0]:.6e}, {vals[1]:.6e}; extrap {coef[T]:.6e}")
rel = abs(coef[6400.0]/pred - 1)
check("Prop8 limit coefficient = (1/2)(1-b1)^2 int chi Q^2|j_-1|^2 (rel err < 2%)", rel < 0.02,
      f"measured {coef[6400.0]:.6e} vs {pred:.6e} (rel {rel:.2e})")
check("Prop8 leading coefficient positive", coef[6400.0] > 0)
check("Prop8 T-stability: T=1600 vs 6400 agree within 2%",
      abs(coef[1600.0]/coef[6400.0] - 1) < 0.02)
# |LHS| >= c s0^2 with c > 0 at fixed small s0 and large T
check("Prop8 |LHS| >= (1/4) pred s0^2 at s0=0.04, T=6400",
      abs(lhs(6400.0, 0.04, a, b1, make_g(0.0))) >= 0.25*pred*0.04**2)
# mixed-coefficient algebra check:  -(1-a)(1-b1) + (1-b1)(b1-a) = -(1-b1)^2
check("Prop8 algebra -(1-a)(1-b1)+(1-b1)(b1-a) == -(1-b1)^2",
      abs(-(1 - a)*(1 - b1) + (1 - b1)*(b1 - a) + (1 - b1)**2) < 1e-15)

# NEG-1: no phase transport
vals = [lhs(6400.0, s0, a, b1, make_g(0.0), transport=False)/s0**2 for s0 in [0.02, 0.04]]
cnt = 2*vals[0] - vals[1]
check("NEG-1 sanity: no-transport dynamics give (1/2)(1-a)(1-b1)K",
      abs(cnt/pred_notransport - 1) < 0.02, f"{cnt:.6e} vs {pred_notransport:.6e}")
negctrl("NEG-1 paper coefficient (1-b1)^2/2 K fits the no-transport dynamics",
        abs(cnt/pred - 1) < 0.02, f"{cnt:.6e} vs {pred:.6e}")

# NEG-2: rationally dependent pulse times with a third harmonic
beta = 0.8
aR, bR = 0.1, 0.55            # b1 = (1+a)/2: resonance j=-k=3 with opposite cosine signs
predR = 0.5*(1 - bR)**2*K       # paper's formula (only the (-1,-1) resonance; uses |j_-1|^2)
vals = [lhs(6400.0, s0, aR, bR, make_g(beta))/s0**2 for s0 in [0.02, 0.04]]
cR = 2*vals[0] - vals[1]
negctrl("NEG-2 rationally dependent a=1/10,b1=11/20 (3rd harmonic): formula still fits",
        abs(cR/predR - 1) < 0.05, f"{cR:.6e} vs {predR:.6e}")
# and with irrational times the second harmonic does NOT change the coefficient
vals = [lhs(6400.0, s0, a, b1, make_g(beta))/s0**2 for s0 in [0.02, 0.04]]
cI = 2*vals[0] - vals[1]
check("Prop8 irrational times: third harmonic in g does not change the coefficient",
      abs(cI/pred - 1) < 0.02, f"{cI:.6e} vs {pred:.6e}")

fails = [r for r in results if not r[2]]
for kind, name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det else ""))
print(f"t04 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
