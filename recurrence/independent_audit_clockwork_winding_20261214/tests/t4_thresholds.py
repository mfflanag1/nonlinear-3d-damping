"""T4 (winding Thm 1 family confinement): exponent thresholds 4/3 (pointwise)
and 3/2 (RMS), coefficient laws A_e = o(b^{1-3p/4}), o(b^{1-2p/3}).

Total particle work bounds used in the proof:
  pointwise: S_pt = sum_{n>=1} min(b, A n^{-p})^{3/4}        (Lemma 'work', d^{3/4})
  RMS:       S_rms = sum_{dyadic T} T * min(b, A T^{-p})^{2/3} (q^{2/3}, Jensen)
Claim: S = C b^{3/4}(1+(A/b)^{1/p}) resp. C b^{2/3}(1+(A/b)^{1/p}); o(1) iff
A = kappa * b^{1-3p/4} (resp. b^{1-2p/3}) with kappa -> 0 (as b -> 0).
Shear: b ~ |eps|.  p=2 -> A = o(eps^{-1/2}); p=5/2 -> o(eps^{-7/8}).
Negative controls:
  NC1 p = 4/3 pointwise: sum diverges with cutoff (expected FAIL of finiteness).
  NC2 p = 3/2 RMS: diverges (expected FAIL).
  NC3 A = b^{1-3p/4} * 1 (kappa fixed): S does not -> 0 (expected FAIL of o(1)).
"""
import numpy as np
out = []
def S_pt(b, A, p, Nmax=10**7):
    n = np.arange(1, Nmax+1, dtype=float)
    return np.sum(np.minimum(b, A*n**-p)**0.75)
def S_rms(b, A, p, kmax=200):
    T = 2.0**np.arange(0, kmax)
    return np.sum(T*np.minimum(b, A*T**-p)**(2/3))
for p in [1.5, 2.0, 2.5]:
    vals = []
    for b in [1e-2, 1e-3, 1e-4]:
        A = 0.01*b**(1-0.75*p)
        vals.append(S_pt(b, A, p, Nmax=2*10**6))
    out.append((f"T4a pointwise p={p}: S bounded by C*kappa^(1/p) uniformly in b (kappa=.01)",
                max(vals) < 5*0.01**(1/p) + 5*1e-2**0.75, np.round(vals, 4)))
for p in [1.75, 2.0, 2.5]:
    vals = [S_rms(b, 0.01*b**(1-2*p/3), p) for b in [1e-2, 1e-3, 1e-4]]
    out.append((f"T4b RMS p={p}: S bounded by C*kappa^(1/p)", max(vals) < 8*0.01**(1/p) + 8*1e-2**(2/3), np.round(vals, 4)))
# kappa -> 0 gives o(1)
seq = [S_pt(b, b**0.1*b**(1-0.75*2), 2.0, Nmax=2*10**6) for b in [1e-2, 1e-4, 1e-6]]
out.append(("T4c p=2, A = b^{0.1} b^{-1/2} = o(b^{-1/2}): S -> 0", seq[-1] < seq[0], np.round(seq, 4)))
nc3 = [S_pt(b, b**(1-0.75*2), 2.0, Nmax=2*10**6) for b in [1e-2, 1e-4, 1e-6]]
out.append(("NC3 kappa fixed: S -> 0 (expected to FAIL)", nc3[-1] < 0.5*nc3[0], np.round(nc3, 4)))
d1 = S_pt(1.0, 1.0, 4/3, Nmax=10**5); d2 = S_pt(1.0, 1.0, 4/3, Nmax=10**7)
out.append(("NC1 p=4/3 pointwise finite (expected to FAIL)", d2 - d1 < 0.1, (d1, d2)))
r1 = S_rms(1.0, 1.0, 1.5, 50); r2 = S_rms(1.0, 1.0, 1.5, 200)
out.append(("NC2 p=3/2 RMS finite (expected to FAIL)", r2 - r1 < 0.1, (r1, r2)))
# exponent arithmetic of the shear translation, b ~ eps
for p, want in [(2.0, -0.5), (2.5, -7/8)]:
    out.append((f"T4d shear exponent p={p}: 1-3p/4 = {want}", abs((1-0.75*p) - want) < 1e-12, 1-0.75*p))
for name, ok, val in out:
    print(("PASS" if ok else "FAIL"), name, val)
