"""Independent test of relay Lemma 11 (work on an energy strip) and the
sharpness example B_d(s,r) = c r eta(r/d) zeta(s/d).

  W1  ||B||_inf-type pointwise bound |B(r)| <= C r^{-2/3} ||B||_X^{2/3} for a
      Lipschitz radial field (random smooth fields, constant uniform in r).
  W2  For B_d: int ||B_d(s)||_X ds ~ d^{7/2} and the work of a diameter particle
      through the center ~ d^2, so work ~ J^{4/7}: the exponent 4/7 is attained.
  W3  For random Lipschitz fields vanishing at the center, on diameters through
      the centre, work <= C J^{4/7} with C uniform (L = 1).
Negative control: a field NOT vanishing at the center (B = c eta(r/d) zeta(s/d))
gives work ~ d and J ~ d^{5/2}, so work/J^{4/7} -> infinity: the Lipschitz
vanishing hypothesis is what produces 4/7.
"""
import sys, math
import numpy as np

results = []
def check(name, cond, detail=""):
    results.append(("CHECK", name, bool(cond), detail))
def negctrl(name, cond_that_should_fail, detail=""):
    results.append(("NEGCTRL", name, not bool(cond_that_should_fail), detail))

def bump(x):                       # smooth, 1 near 0, supported in [0,1)
    x = np.abs(np.asarray(x, float))
    out = np.zeros_like(x)
    m = x < 1
    y = np.clip((x[m] - 0.3)/0.7, 0, 1)
    def phi(t): return np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.0)
    out[m] = phi(1 - y)/(phi(1 - y) + phi(y))
    return out

def X_norm(Bfun, d, nr=4000):
    r = np.linspace(0, d, nr)
    return math.sqrt(np.trapezoid(Bfun(r)**2*r**2, r))

def run(d, vanish=True, c=0.05, v0=0.6):
    if vanish:
        Br = lambda r: c*r*bump(r/d)
    else:
        Br = lambda r: c*bump(r/d)
    s = np.linspace(0, d, 4001)
    J = np.trapezoid(np.array([X_norm(Br, d)*bump(si/d) for si in s[::40]]), s[::40])
    # diameter particle through the centre: r(s) = v0 s (radial field perturbation is a
    # higher-order correction on 0<s<d), w = v0.
    work = np.trapezoid(np.abs(v0*Br(v0*s)*bump(s/d)), s)
    return J, work

ds = np.array([0.2, 0.1, 0.05, 0.025, 0.0125])
Js, Ws = np.array([run(d) for d in ds]).T
pJ = np.polyfit(np.log(ds), np.log(Js), 1)[0]
pW = np.polyfit(np.log(ds), np.log(Ws), 1)[0]
check("W2 int ||B_d||_X ds ~ d^{7/2}", abs(pJ - 3.5) < 0.05, f"slope {pJ:.4f}")
check("W2 diameter work ~ d^2", abs(pW - 2.0) < 0.05, f"slope {pW:.4f}")
ratio = Ws/Js**(4/7)
check("W2 work / J^{4/7} bounded above and below (exponent 4/7 attained)",
      ratio.max()/ratio.min() < 1.1, f"{np.round(ratio,4)}")

# NEG: field not vanishing at the centre
Jn, Wn = np.array([run(d, vanish=False) for d in ds]).T
pJn = np.polyfit(np.log(ds), np.log(Jn), 1)[0]
pWn = np.polyfit(np.log(ds), np.log(Wn), 1)[0]
rn = Wn/Jn**(4/7)
negctrl("W2 NEG non-vanishing field: work/J^{4/7} stays bounded",
        rn.max()/rn.min() < 2, f"J slope {pJn:.3f}, work slope {pWn:.3f}, ratios {np.round(rn,3)}")

# W1: pointwise bound with random Lipschitz fields (Lip <= 1)
rng = np.random.default_rng(7)
r = np.linspace(1e-4, 3, 30001)
worst = 0
for _ in range(200):
    k = rng.integers(1, 40)
    amp = rng.standard_normal(k)/np.arange(1, k + 1)**1.5
    ph = rng.uniform(0, 2*np.pi, k)
    B = sum(a*np.sin((i + 1)*r + p) for i, (a, p) in enumerate(zip(amp, ph)))
    B *= rng.uniform(0.001, 1)/max(np.max(np.abs(np.gradient(B, r))), 1e-12)   # Lipschitz <= 1
    Xn = math.sqrt(np.trapezoid(B**2*r**2, r))
    worst = max(worst, np.max(np.abs(B)*r**(2/3))/Xn**(2/3))
check("W1 |B(r)| r^{2/3} <= C ||B||_X^{2/3} for Lip<=1 fields (C <= 3)", worst <= 3.0, f"max C {worst:.3f}")

# W3: random Lipschitz fields vanishing at 0, particle through the centre, L = 1
worst3 = 0
for _ in range(200):
    d = 10**rng.uniform(-2.5, -0.5)
    a = rng.uniform(0.2, 1.0)
    def Bst(s_, r_):
        return a*r_*np.exp(-(r_/d)**2)*np.cos(rng_ph + s_)   # |B| <= a r
    rng_ph = rng.uniform(0, 2*np.pi)
    s = np.linspace(-0.5, 0.5, 20001)
    v0 = rng.uniform(0.3, 1.0)
    rr = np.abs(v0*s)
    work = np.trapezoid(np.abs(v0*Bst(s, rr)), s)
    rx = np.linspace(0, 6*d, 3000)
    Xs = np.array([math.sqrt(np.trapezoid(Bst(si, rx)**2*rx**2, rx)) for si in s[::200]])
    J = np.trapezoid(Xs, s[::200])
    worst3 = max(worst3, work/J**(4/7))
check("W3 work <= C J^{4/7} on random centre-vanishing Lipschitz fields (C <= 5)",
      worst3 <= 5.0, f"max ratio {worst3:.3f}")

fails = [r for r in results if not r[2]]
for kind, name, ok, det in results:
    print(f"{'PASS' if ok else 'FAIL'} [{kind}] {name}" + (f"  ({det})" if det else ""))
print(f"t06 SUMMARY: {sum(r[2] for r in results)}/{len(results)} passed; "
      f"{sum(1 for r in results if r[0]=='NEGCTRL')} negative controls")
sys.exit(1 if fails else 0)
