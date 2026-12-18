"""F02: spectral summability (H4).  Integer times, circle model b in [0, 2 pi).
G(s,b) = sum_j a_j exp(i lam_j s) G_j(b),  G_j frozen Hardy-Littlewood functions (kernel not summable, beta = 0.2).
Claim: norm <= sum_j a_j sup|symbol_j| for every choice of the lam_j, also with a tiny difference lam_1 - lam_2.
Kills H4 if the norm exceeds the bound or grows with T.
"""
import numpy as np
from scipy.sparse.linalg import svds
beta, kap, a = 0.2, [1.0, 1.3], [1.0, 0.7]
pairs = [(0.3, 0.3+1e-6), (0.3, 0.3+1e-3), (0.3, 0.3*np.sqrt(2)), (0.0, np.pi*(np.sqrt(5)-1)/2)]
lines, ok = ["F02 spectral summability, beta=%g" % beta, "lam1 lam2 | T | norm | bound"], True
for lam in pairs:
    for T in [200, 400, 800, 1600]:
        n = np.arange(1, T); i, j = np.meshgrid(np.arange(T), np.arange(T), indexing="ij"); d = i-j
        M = np.zeros((T, T), complex); bound = 0.0
        for k in range(2):
            c = n**(-0.5-beta)*np.exp(1j*kap[k]*n*np.log(n))
            M += a[k]*np.where(d > 0, c[np.clip(d-1, 0, T-2)], 0)*np.exp(1j*lam[k]*j)
            bound += a[k]*np.abs(np.fft.fft(np.concatenate([[0], c]), 16*T)).max()
        nrm = float(svds(M, k=1, tol=1e-7, return_singular_vectors=False)[0])
        ok &= nrm <= bound*1.001
        lines.append("%.7f %.7f | %4d | %.4f | %.4f" % (lam[0], lam[1], T, nrm, bound))
lines.append("H4 survives (norm <= bound in every case): %s" % ok)
open("f02_spectral_sum.txt", "w").write("\n".join(lines)+"\n"); print("\n".join(lines))
