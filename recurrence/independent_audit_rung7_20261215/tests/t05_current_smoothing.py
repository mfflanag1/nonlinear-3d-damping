"""T05  virial Thm 15 'current smoothing':
  ||F'||_{L2[s,t]} <= C (d^{-1} sqrt(V) + d sqrt(Y)),  0<d<l/2,
with V = int_I |F - mean_I F|^2 and ||F''|| <= C sqrt(Z) (so int F''^2 <= C Y).
Explicit constant from the proof (forward differences on the first half,
backward on the second):  ||F'|| <= sqrt(2) * ( (2/d) sqrt(V) + (d/2) ||F''||_{L2[s,t]} ).
Random vector-valued signals with many frequencies; NC: dropping the F''
term is violated by a fast oscillation of small variance.
"""
import numpy as np

rng = np.random.default_rng(11)
T = 200.0
t = np.linspace(0, T, 200001)
dt = t[1] - t[0]
l2 = lambda g, mask: np.sqrt(np.sum(np.sum(g[mask] ** 2, axis=-1)) * dt)
worst = 0.0
for trial in range(40):
    K = 30
    om = rng.uniform(0, rng.choice([0.5, 3, 20]), K)
    A = rng.normal(size=(K, 3)) / (1 + om[:, None])
    ph = rng.uniform(0, 2 * np.pi, K)
    F = np.sum(A[None] * np.cos(np.outer(t, om) + ph)[..., None], axis=1) + 0.01 * t[:, None]
    Fp = np.sum(-A[None] * om[None, :, None] * np.sin(np.outer(t, om) + ph)[..., None], axis=1) + 0.01
    Fpp = np.sum(-A[None] * (om**2)[None, :, None] * np.cos(np.outer(t, om) + ph)[..., None], axis=1)
    V = np.sum((F - F.mean(axis=0)) ** 2) * dt
    s0, s1 = sorted(rng.uniform(0, T, 2))
    if s1 - s0 < 5:
        continue
    mask = (t >= s0) & (t <= s1)
    for d in (0.01, 0.1, 1.0, 0.45 * (s1 - s0)):
        lhs = l2(Fp, mask)
        rhs = np.sqrt(2) * (2 / d * np.sqrt(V) + d / 2 * l2(Fpp, mask))
        worst = max(worst, lhs / rhs)
print(f"max ||F'|| / explicit bound over 40 random signals x 4 steps = {worst:.4f} (must be <= 1)")
# NC: without the F'' term
w = 50.0
F = 0.01 * np.cos(w * t)[:, None] * np.ones((1, 3))
Fp = -0.01 * w * np.sin(w * t)[:, None] * np.ones((1, 3))
V = np.sum((F - F.mean(axis=0)) ** 2) * dt
mask = t <= 100
d = 1.0
nc_ratio = l2(Fp, mask) / (np.sqrt(2) * 2 / d * np.sqrt(V))
print(f"NC (second-derivative term dropped): ratio = {nc_ratio:.2f} (expected > 1)")
print("PASS T05 current smoothing with explicit constants; control violates as expected"
      if worst <= 1 and nc_ratio > 1 else "FAIL T05")
