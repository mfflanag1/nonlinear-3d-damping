"""T1: casimirs Theorem 4 constant B_P (casimirs/paper/main.tex l.711-757) by an independent discretized
convex program, and the p = 1+1/k threshold of Theorem 1 / Theorem 4.
H nonneg nonincreasing on (0,1)  <=>  H = T c, c >= 0 (reverse cumulative sums of cell increments)."""
import numpy as np, sys
from scipy.optimize import nnls
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from poly import report, summary

def minnorm(k, plist, N=600, wgt=3e3, positivity=True):
    t = np.linspace(0, 1, N + 1); h = 1.0 / N
    T = np.triu(np.ones((N, N)))            # H_i = sum_{j>=i} c_j  (nonincreasing, >=0)
    ps = [1.0] + list(plist)
    A = np.array([t[1:]**p - t[:-1]**p for p in ps])   # exact cell integrals of p t^{p-1}
    m = np.array([1.0 / (k * p + 1) for p in ps])
    if positivity:
        big = np.vstack([np.sqrt(h) * T, wgt * A @ T]); rhs = np.concatenate([np.zeros(N), wgt * m])
        c, _ = nnls(big, rhs, maxiter=200000)
        H = T @ c
    else:  # CONTROL: plain affine min-norm (drops H>=0 and monotonicity)
        G = A @ A.T / h
        H = (A.T / h) @ np.linalg.solve(G, m)
    res = np.abs(A @ H - m).max()
    return h * np.sum(H**2), res, H

def Bnum(k, plist, **kw):
    n2, res, H = minnorm(k, plist, **kw)
    H0sq = 2.0 / ((k + 1) * (k + 2))
    return 0.5 * (H0sq - n2), res

for k in (1.2, 2.0, 3.0, 3.4):
    ps = 1 + 1 / k
    # (a) empty list
    Bn, res = Bnum(k, [])
    Bex = k / (2 * (k + 1)**2 * (k + 2))
    report(f'B_empty k={k}', abs(Bn - Bex) < 2e-5 and res < 1e-6, f'num={Bn:.7f} paper={Bex:.7f} constraint_res={res:.1e}')
    # (b) square alone, paper's closed form (l.743-746)
    r = 3 * (k + 1) / (2 * (2 * k + 1))
    n2 = 4.0 / (3 * r * (k + 1)**2)
    Bex2 = 0.5 * (2.0 / ((k + 1) * (k + 2)) - n2)
    Bn2, res = Bnum(k, [2.0])
    report(f'B_{{2}} k={k}', abs(Bn2 - Bex2) < 5e-5 and res < 1e-6, f'num={Bn2:.7f} paper={Bex2:.7f} r={r:.4f}<1')
    # CONTROL 1: wrong support radius r (5% off) in the closed form must NOT match
    rw = 1.05 * r; Bw = 0.5 * (2.0 / ((k + 1) * (k + 2)) - 4.0 / (3 * rw * (k + 1)**2))
    report(f'control wrong-r closed form k={k}', abs(Bn2 - Bw) < 5e-5, f'num={Bn2:.7f} wrong={Bw:.7f}', control=True)
    # CONTROL 2: dropping positivity (affine min norm) must give a different (larger) B for p=2
    Bc, _ = Bnum(k, [2.0], positivity=False)
    report(f'control no-positivity k={k}', abs(Bc - Bex2) < 5e-5, f'affine={Bc:.7f} paper={Bex2:.7f}', control=True)
    # (c) threshold: p* in the list -> B = 0; p near but != p* -> B > 0
    Bs, res = Bnum(k, [ps])
    report(f'B with p*=1+1/k k={k}', abs(Bs) < 3e-5, f'num={Bs:.2e} (paper: 0)')
    for dp in (-0.15, 0.2, 0.6):
        if ps + dp <= 1.02: continue
        Bq, res = Bnum(k, [ps + dp])
        report(f'B>0 for p=p*{dp:+} k={k}', Bq > 1e-5, f'num={Bq:.3e}')
    # CONTROL 3: claim "B>0 at p*" must fail
    report(f'control B>0 at p* k={k}', Bs > 1e-4, f'num={Bs:.2e}', control=True)
    # (d) monotone in list: adding powers cannot increase B; with p* added it collapses to 0
    B3, _ = Bnum(k, [2.0, 3.0]); B4, _ = Bnum(k, [2.0, 3.0, ps])
    report(f'list monotonicity k={k}', B3 <= Bn2 + 2e-5 and B3 > 1e-6 and abs(B4) < 5e-5, f'B{{2,3}}={B3:.3e} <= B{{2}}={Bn2:.3e}; with p*: {B4:.1e}')

# (e) Linear-independence criterion of Theorem 1: y^{1/k} in span{1, y^{p-1}} on (0,a) iff p = p*
def dist_to_span(k, p, a=0.3, N=4000):
    y = (np.arange(N) + 0.5) / N * a
    X = np.stack([np.ones(N), y**(p - 1)], 1); tgt = y**(1 / k)
    c, *_ = np.linalg.lstsq(X, tgt, rcond=None)
    return np.sqrt(np.mean((X @ c - tgt)**2)) / np.sqrt(np.mean(tgt**2))
k = 2.0
report('span test p=p*', dist_to_span(k, 1.5) < 1e-12, f'rel.dist={dist_to_span(k, 1.5):.1e}')
report('span test p=2 (C^2 integrand cannot reproduce y^{1/k})', dist_to_span(k, 2.0) > 1e-2, f'rel.dist={dist_to_span(k, 2.0):.3f}')
report('control: p=2 in span', dist_to_span(k, 2.0) < 1e-6, f'rel.dist={dist_to_span(k, 2.0):.3f}', control=True)
# (f) layer-cake identities used in l.848 and l.901
for k in (1.5, 2.0, 3.0):
    y = (np.arange(200000) + 0.5) / 200000
    lhs = np.mean(y * (1 - y)**k); rhs = 0.5 * np.mean((1 - y**(1 / k))**2)
    report(f'int y(1-y)^k = ||H0||^2/2 k={k}', abs(lhs - rhs) < 1e-8 and abs(lhs - 1 / ((k + 1) * (k + 2))) < 1e-8, f'{lhs:.9f} vs {rhs:.9f}')
summary()
