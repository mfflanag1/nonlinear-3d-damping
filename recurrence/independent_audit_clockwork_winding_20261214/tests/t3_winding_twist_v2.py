"""T3 (winding): projected boundary variation P(C) of a material disk under a
twist map grows linearly; relative winding about an exterior particle.

Phase plane in action-angle (I, phi), embedded as z = sqrt(2I)(cos phi, sin phi).
Twist flow: phi -> phi - t*Omega(I).  A material disk (offset from the
center, so it spans an action interval) is transported; we compute
P(C) = min over unit axes of int |xi . dz| along its boundary.
Expect P(C(t)) ~ c t with c > 0 when Omega' != 0.
Also checks the winding bound |Delta arg_q along a path| <= 2 pi (1 + N(u(q)))
on random curves, used in Lemma 6 ('wind').
Negative controls:
  NC1 rigid rotation (Omega const): P stays bounded -> linear-growth test FAILS.
  NC2 winding bound with N replaced by 0 must FAIL on some curve.
"""
import numpy as np
rng = np.random.default_rng(2)
out = []
th = np.linspace(0, 2*np.pi, 40001)
c0 = np.array([1.2, 0.0]); rad = 0.5
bx = c0[0] + rad*np.cos(th); by = c0[1] + rad*np.sin(th)
I0 = (bx**2 + by**2)/2; ph0 = np.arctan2(by, bx)

def P_of(t, Om):
    ph = ph0 - t*Om(I0)
    R = np.sqrt(2*I0)
    x, y = R*np.cos(ph), R*np.sin(ph)
    dx, dy = np.diff(x), np.diff(y)
    best = np.inf
    for a in np.linspace(0, np.pi, 181):
        best = min(best, np.sum(np.abs(np.cos(a)*dx + np.sin(a)*dy)))
    return best
ts = np.array([20., 40., 80., 160.])
tw = [P_of(t, lambda I: 1/(1+I)) for t in ts]
sl = np.polyfit(np.log(ts), np.log(tw), 1)[0]
out.append(("T3a twist: P(C(t)) ~ t (log-slope)", abs(sl-1) < 0.15 and tw[-1]/ts[-1] > 0.05, (np.round(tw, 2), sl)))
rr = [P_of(t, lambda I: 1+0*I) for t in ts]
out.append(("NC1 rigid rotation: P ~ t (expected to FAIL)", abs(np.polyfit(np.log(ts), np.log(rr), 1)[0]-1) < 0.15, np.round(rr, 3)))

# winding bound
def winding_check(curve, q):
    d = curve - q
    ang = np.unwrap(np.arctan2(d[:, 1], d[:, 0]))
    tot = abs(ang[-1] - ang[0])  # v2: NET increment, as in the paper (v1 wrongly used total variation)
    u = curve[:, 0]; s = q[0]
    N = np.sum((u[:-1]-s)*(u[1:]-s) < 0)
    return tot, N
bad, bad0 = 0, 0
for k in range(400):
    n = 2000; t = np.linspace(0, 1, n)
    c = np.cumsum(rng.normal(size=(n, 2))*0.05, axis=0)
    c += 0.5*np.stack([np.cos(25*t*rng.uniform(.2, 1)), np.sin(25*t*rng.uniform(.2, 1))], 1)
    q = rng.normal(size=2)*0.4
    tot, N = winding_check(c, q)
    if tot > 2*np.pi*(1+N) + 1e-9: bad += 1
    if tot > 2*np.pi: bad0 += 1
out.append(("T3b |Delta arg| <= 2pi(1+N(u(q))) on 400 random curves", bad == 0, bad))
out.append(("NC2 |Delta arg| <= 2pi without crossing count (expected to FAIL)", bad0 == 0, bad0))
for name, ok, val in out:
    print(("PASS" if ok else "FAIL"), name, val)
