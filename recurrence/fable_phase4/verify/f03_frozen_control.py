"""F03: the frozen control of F01 on longer windows (added after referee B extended the windows).
Integer times, kernel c_n = n^(-1/2-beta) exp(i n log n), operator (M z)_t = sum_{s<t} c_{t-s} z_s on a window of length T.
The norm is at most the supremum of the symbol of the truncated kernel.  Reported: norm, that supremum, sum |c_n|.
The norm is NOT constant in T (new stationary points of the phase enter); it stays below the symbol.
"""
import numpy as np
from scipy.signal import fftconvolve
from scipy.sparse.linalg import LinearOperator, svds
lines, ok = ["F03 frozen control on long windows", "beta | T | norm | sup of truncated symbol | sum |c_n|"], True
for beta in [0.2, 0.35, 0.5]:
    for T in [800, 1600, 3200, 6400, 12800]:
        n = np.arange(1, T); c = np.concatenate([[0], n**(-0.5-beta)*np.exp(1j*n*np.log(n))])
        mv = lambda z: fftconvolve(np.ravel(z), c)[:T]
        rmv = lambda y: fftconvolve(np.ravel(y)[::-1], np.conj(c))[:T][::-1]
        A = LinearOperator((T, T), matvec=mv, rmatvec=rmv, dtype=complex)
        nrm = float(svds(A, k=1, tol=1e-6, return_singular_vectors=False)[0])
        sup = float(np.abs(np.fft.fft(c, 32*T)).max()); l1 = float(np.abs(c).sum())
        ok &= nrm <= sup*1.001
        lines.append("%.2f | %5d | %.4f | %.4f | %.3f" % (beta, T, nrm, sup, l1))
lines.append("norm <= sup of the truncated symbol in every case: %s" % ok)
open("f03_frozen_control.txt", "w").write("\n".join(lines)+"\n"); print("\n".join(lines))
