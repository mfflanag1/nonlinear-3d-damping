"""T6 (+T4): numerical annihilator space of the physical period charts on I = [1/sigma, S - C/sigma].

VIII Theorem 2 claims: for large sigma the bounded tests annihilating all physical interior
period chords (m = 0, T(a,b) = 2 pi p / sigma, e > 0, both turns in I) are exactly
span{1, P'(s) + sigma^2 s/2}.  This test could fail: if a third robust null vector appears
(stable under refinement of basis and quadrature), Theorem 2 would be in doubt at that sigma.

Discretization: v = sum_k c_k T_k(map(s)), Chebyshev on I.  Rows: chords sampled along every
level.  Row entry = int_0^pi T_k(s(phi)) cos(sigma tau(phi)) dphi / sqrt(Q), tau via
spectral cumulative integration of 1/(2 sqrt Q).
T4: explicit tests 1 and P' + sigma^2 s/2 must give ~0 rows; wrong-sign P' - sigma^2 s/2 must not.
Positive control: rows from a single level -> large near-null space (method detects it).
"""
import sys
import numpy as np
from scipy.optimize import brentq
import lestar

N = 3.3
st = lestar.FullStar(N)
S = st.S
NPH = 128
k = np.arange(NPH); xc = np.cos(np.pi * (k + 0.5) / NPH)  # first-kind nodes
PH = (xc + 1) * np.pi / 2
# Fejer first-rule weights on [-1,1]
def fejer1(n):
    kk = np.arange(n); th = np.pi * (kk + 0.5) / n
    w = np.empty(n)
    for i in range(n):
        ssum = 0.0
        for j in range(1, n // 2 + 1):
            ssum += np.cos(2 * j * th[i]) / (4 * j * j - 1)
        w[i] = 2 / n * (1 - 2 * ssum)
    return w
WF = fejer1(NPH) * np.pi / 2
# cumulative integration matrix: values at nodes -> integral from 0 to node
V = np.polynomial.chebyshev.chebvander(xc, NPH - 1)
Vinv = np.linalg.inv(V)
CUM = np.zeros((NPH, NPH))
for m in range(NPH):
    c = np.zeros(NPH); c[m] = 1
    ci = np.polynomial.chebyshev.chebint(c, lbnd=-1) * (np.pi / 2)
    CUM[:, m] = np.polynomial.chebyshev.chebval(xc, ci)
CUM = CUM @ Vinv

def s_of(a, b): return a + (b - a) * np.sin(PH / 2) ** 2
def T(a, b): return np.dot(WF, st.Q(a, b, s_of(a, b)) ** -0.5)

def chord_row(a, b, sigma, basis):
    s = s_of(a, b); Q = st.Q(a, b, s)
    tau = CUM @ (0.5 / np.sqrt(Q))
    w = WF * np.cos(sigma * tau) / np.sqrt(Q)
    return basis(s) @ w, tau[-1] if False else None

def run(sigma, C=3.0, K=60, per_level=40, single_level=False):
    lo, hi = 1.0 / sigma, S - C / sigma
    mapx = lambda s: 2 * (s - lo) / (hi - lo) - 1
    basis = lambda s: np.polynomial.chebyshev.chebvander(mapx(s), K - 1).T  # K x NPH
    # range of T over physical pairs: scan
    grid = np.linspace(lo, hi, 60)
    Tvals = [T(a, b) for i, a in enumerate(grid) for b in grid[i + 1:] if st.P(b) > st.P(a)]
    Tmin, Tmax = min(Tvals), max(Tvals)
    ps = list(range(int(np.ceil(sigma * Tmin / (2 * np.pi))), int(np.floor(sigma * Tmax / (2 * np.pi))) + 1))
    if single_level: ps = ps[len(ps) // 2:len(ps) // 2 + 1]
    rows, chords = [], []
    for p in ps:
        L = 2 * np.pi * p / sigma
        avals = np.linspace(lo, hi, 2 * per_level + 1)[1:-1]
        found = []
        for a in avals:
            f = lambda b: T(a, b) - L
            bl, bh = a + 1e-3 * (hi - lo), hi
            try:
                if f(bl) * f(bh) >= 0: continue
            except FloatingPointError:
                continue
            b = brentq(f, bl, bh, xtol=1e-14, rtol=1e-14)
            if b - a < 2e-2 * (hi - lo) or not (st.P(b) > st.P(a)): continue
            found.append((a, b))
        if len(found) > per_level:
            idx = np.linspace(0, len(found) - 1, per_level).round().astype(int)
            found = [found[i] for i in idx]
        for a, b in found:
            r, _ = chord_row(a, b, sigma, basis)
            rows.append(r); chords.append((p, a, b))
    A = np.array(rows)
    sv = np.linalg.svd(A, compute_uv=False)
    _, _, Vt = np.linalg.svd(A)
    # explicit tests in Chebyshev coefficients (interpolate on 400 nodes)
    xs = np.cos(np.pi * (np.arange(400) + 0.5) / 400); ss = lo + (xs + 1) * (hi - lo) / 2
    def coeffs(fun):
        return np.polynomial.chebyshev.chebfit(xs, fun(ss), K - 1)
    t1 = coeffs(lambda s: np.ones_like(s))
    t2 = coeffs(lambda s: st.dP(s) + sigma ** 2 * s / 2)
    t2w = coeffs(lambda s: st.dP(s) - sigma ** 2 * s / 2)
    res = lambda c: np.linalg.norm(A @ c) / np.linalg.norm(c) / sv[0]
    null2 = Vt[-2:]
    proj = lambda c: np.linalg.norm(c - null2.T @ (null2 @ c)) / np.linalg.norm(c)
    return dict(sigma=sigma, K=K, levels=len(ps), rows=len(A), sv=sv,
                res1=res(t1), res2=res(t2), res2w=res(t2w), proj1=proj(t1), proj2=proj(t2),
                tail=np.linalg.norm(t2[-5:]) / np.linalg.norm(t2))

lines = [f"star N={N} S={S:.10f}"]
def report(d, tag=""):
    sv = d['sv']
    s = (f"{tag} sigma={d['sigma']} K={d['K']} levels={d['levels']} rows={d['rows']}  "
         f"smallest sv/max: " + " ".join(f"{x/sv[0]:.2e}" for x in sv[::-1][:6]) +
         f" | T4 rms row residual: v=1 {d['res1']:.1e}, P'+s^2s/2 {d['res2']:.1e}, wrong-sign {d['res2w']:.1e}"
         f" | dist of explicit tests from 2-dim numerical null space: {d['proj1']:.1e}, {d['proj2']:.1e}"
         f" | cheb tail of test2 {d['tail']:.1e}")
    print(s, flush=True); lines.append(s)

for sigma in [8.0, 12.0, 16.0]:
    for K in [40, 60, 80]:
        report(run(sigma, K=K))
report(run(12.0, K=60, single_level=True), tag="POSITIVE CONTROL single level:")
open(__file__.replace('.py', '.log'), 'w').write("\n".join(lines) + "\n")
