"""T5 (winding Lemmas 'work','better', Theorem 'sharp'): signed work powers 3/4, 5/6.

Kinematic fold model at a fixed observation time.  Sources labelled (s, eta)
sit at radius r0 + |s|^alpha + eta (contact of order alpha with the test
radius r0), carrying signed mass a * wgt(s) * B'(eta/h) ds deta, B' = bump on
(-2,-1) minus bump on (1,2).  Bounded phase height forces wgt(s) <= C |s|^{alpha-2}
for alpha > 2 (the (s,eta)->(z,w') Jacobian vanishes like |s|^{alpha-2}).
We compute enclosed mass at the test radius m0 (signed work ~ m0) and the
field L^2 norm d = (int m(r)^2 / r^2 dr)^{1/2} (shell normalisation).
Exponent theta = log(m0)/log(d) slope as h -> 0.
Claims tested:
  (a) alpha = 2, a fixed: m0 ~ h^{3/2}, d ~ h^2 sqrt(log 1/h): theta -> 3/4.
  (b) a = h (bounded phase gradient, C^1 ~ a/h): theta -> 5/6.
  (c) adversarial sweep over alpha in [1,6] with the height constraint: theta >= 3/4
      (no configuration in this family beats Lemma 'work').
Negative controls:
  NC1 alpha=4 WITHOUT height constraint: theta < 3/4 (would violate Lemma 'work'),
      showing the bounded-height hypothesis is what excludes it -> expected FAIL of theta>=3/4.
  NC2 transverse crossing alpha=1: theta ~ 1, so 3/4 is NOT attained (expected FAIL of 'sharp').
"""
import numpy as np
out = []
def bump(x):
    y = np.zeros_like(x); m = np.abs(x) < 1
    y[m] = np.exp(-1/(1-x[m]**2)); return y
xb = np.linspace(-1, 1, 20001); Zb = np.trapezoid(bump(xb), xb)
def Bfun(x):  # primitive of B' = bump(x+1.5)/Z*2 - bump(x-1.5)/Z*2 (bumps of width 1/2)
    g = np.linspace(-3, 3, 60001)
    bp = (bump((g+1.5)*2) - bump((g-1.5)*2))*2/Zb
    G = np.cumsum(bp)*(g[1]-g[0])
    return np.interp(x, g, G, left=0.0, right=0.0)

def model(h, a, alpha, constrained=True, S=0.5):
    s = np.linspace(-S, S, 40001); ds = s[1]-s[0]
    wgt = np.ones_like(s)
    if constrained and alpha > 2:
        wgt = np.abs(s)**(alpha-2)
    c = np.abs(s)**alpha
    # enclosed signed mass at offset u: a*h*int wgt(s) * B((u - c)/h) ds
    us = np.concatenate([np.linspace(-3*h, 3*h, 600), np.geomspace(3*h, 1.0, 1500)[1:]])
    m = np.array([a*h*np.sum(wgt*Bfun((u-c)/h))*ds for u in us])
    m0 = a*h*np.sum(wgt*Bfun((0-c)/h))*ds
    d = np.sqrt(np.trapezoid(m**2, us))
    return abs(m0), d

def theta(a_of_h, alpha, constrained=True, hs=(1e-3, 3e-4, 1e-4, 3e-5)):
    ms, ds_ = zip(*[model(h, a_of_h(h), alpha, constrained) for h in hs])
    return np.polyfit(np.log(ds_), np.log(ms), 1)[0], ms, ds_

t, ms, dd = theta(lambda h: 1.0, 2.0)
pm = np.polyfit(np.log([1e-3, 3e-4, 1e-4, 3e-5]), np.log(ms), 1)[0]
out.append(("T5a alpha=2 fixed a: m0 ~ h^1.5 and theta ~ 3/4 (log-corrected slightly below 3/4 at finite h is ok >= .70)",
            abs(pm-1.5) < 0.05 and 0.70 < t < 0.80, (pm, t)))
t5, _, _ = theta(lambda h: h, 2.0)
out.append(("T5b a=h (bounded C^1): theta ~ 5/6", 0.80 < t5 < 0.86, t5))
sweep = {al: theta(lambda h: 1.0, al)[0] for al in [1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 6.0]}
out.append(("T5c adversarial contact-order sweep with height constraint: min theta at alpha=2 and >= ~3/4",
            min(sweep.values()) > 0.70 and min(sweep, key=sweep.get) == 2.0, {k: round(v, 3) for k, v in sweep.items()}))
tnc, _, _ = theta(lambda h: 1.0, 4.0, constrained=False)
out.append(("NC1 alpha=4 unconstrained height: theta >= 3/4 (expected to FAIL)", tnc >= 0.74, tnc))
t1, _, _ = theta(lambda h: 1.0, 1.0)
out.append(("NC2 transverse alpha=1 attains 3/4 (expected to FAIL)", abs(t1-0.75) < 0.05, t1))
for name, ok, val in out:
    print(("PASS" if ok else "FAIL"), name, val)
