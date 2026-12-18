"""Construct an inexpensive finite rank approximation. All vectors checked in C++."""

import numpy as np
from scipy.linalg import eigh
from profile_arb import B, Profile, check, ctx
import sys, struct


def generate(key, path, dr, rank):
    S = Profile(key)
    step = 4096 // dr
    check(4096 % dr == 0 and key in [150, 200], "parameter")

    def pot(i):
        y = S.y(B(i) / 4096)
        return S.p * max(B(0), y.lower()).union(max(B(0), y.upper())) ** (S.p - 1)

    J = [B(0)]
    H = B(0)
    prev = pot(0)
    R = S.R
    for i in range(10 * 4096):
        l = B(i) / 4096
        z = B(i + 1) / 4096
        v = pot(i + 1)
        H += (z**7 - l**7) * prev.union(v) / 7
        if (i + 1) % step == 0:
            J.append(H)
        prev = v
    N = int(float(R) * dr)
    check(B(N) / dr < R and R < B(N + 1) / dr, "finite extension")
    J = J[: N + 2]
    rad = np.arange(1, N + 2) / dr
    scale = np.sqrt(-np.diff(np.r_[rad[:-1] ** (-5), 0]) / 5)
    j = np.array([float((a + b) / 2) for a, b in zip(J[1:-1], J[2:])])
    M = np.minimum.outer(j, j) * np.outer(scale, scale)
    eig, V = eigh(M, subset_by_index=[N - rank, N - 1])
    U = (V * np.sqrt(eig))[:, ::-1].copy()
    check(np.all(np.isfinite(U)), "basis")
    print("static proposals", key, ctx.prec, N, rank, eig[::-1])
    with open(path, "wb") as f:
        f.write(struct.pack("=5i", key, ctx.prec, N, rank, dr))

        def put(x):
            a, b = float(x.lower()), float(x.upper())
            a -= abs(a) * 2**-49 + 2**-90
            b += abs(b) * 2**-49 + 2**-90
            check(B(a) < x and B(b) > x, "export")
            f.write(struct.pack("=dd", a, b))

        for x in J:
            put(x)
        f.write(U.tobytes())


if __name__ == "__main__":
    generate(int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
