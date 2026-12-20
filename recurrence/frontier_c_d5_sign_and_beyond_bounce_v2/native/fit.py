"""Optional floating-point provenance only. No certificate depends on this solve.

Run python3 -B native/fit.py from the package root with NumPy and SciPy.
The witness remains immutable. The candidate integers go to stdout.
"""
from contextlib import redirect_stdout
from pathlib import Path
import os
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
sys.dont_write_bytecode = True
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root.parent / "frontier_c_fgr_gamma_positive_v3/verify"))
import numpy as np
from scipy.fft import dct
import scout


def solve():
    with redirect_stdout(sys.stderr):
        P, T, c, b, w, t, _ = scout.solve(88, 50, 116, 84, 48)
    W = np.linalg.solve(P - 1j * T.T @ (w[:, None] * T), c + 1j * T.T @ (w * b))
    return W, b + T @ W, w, t


def fit(W):
    L = 28.678975241883077
    n = 200
    theta = (np.arange(n) + .5) * np.pi / n
    s = L * (1. + np.cos(theta)) / 2
    coeff = dct(scout.basis(s, len(W)) @ W) / n
    coeff[0] /= 2
    both = np.column_stack([coeff.real, coeff.imag])[:len(W)]
    return np.rint(both * 1e15).astype(np.int64)


if __name__ == "__main__":
    W, trace, weights, labels = solve()
    cols = fit(W)
    frozen = np.loadtxt(root / "native/cheb84.dat", dtype=np.int64)
    print("Comparison only. Largest difference in integer units",
          abs(cols - frozen).max(), file=sys.stderr)
    np.savetxt(sys.stdout, cols, fmt="%d")
