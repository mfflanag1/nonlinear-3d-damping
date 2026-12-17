"""Apsidal monotonicity by a divided-difference concavity test."""

from functools import lru_cache
from profile_arb import *


def twist(S):
    p = S.p
    M = 2**17
    check(S.C.lower() > S.C.upper() * (M - 1) / M, "circular row")
    cap = (S.C**4 * S.A(S.C) * (S.A(S.C) + power(S.y(S.C), p))).sqrt() / 2
    print("applied upper bound on L times dipole frequency", cap)

    @lru_cache(None)
    def data(i, j):
        r = (S.C.upper() if j else S.R.upper()) * i / M
        if i == 0:
            y, A, rho, da, dr, dda, ddr = S.centre(B(0))
        elif r < S.R:
            y, A, rho, da, dr, dda, ddr = S.shape(r)
        else:
            y = S.y(r)
            A = S.A(r)
            rho = B(0).union(abs(y).upper() ** p)
            dr = B(0, p * abs(y).upper() ** (p - 1) * A / 2)
            da = (rho - 3 * A) / (2 * r * r)
            ddr = B(0, p * p * abs(y).upper() ** (p - 2))
            dda = (dr - 5 * da) / (2 * r * r)
        z = r * r
        return (
            z,
            y,
            A,
            da,
            -2 * z * y,
            z * A - 2 * y,
            (A + rho) / 2,
            (da + dr) / 2,
            (dda + ddr) / 2,
        )

    @lru_cache(200000)
    def moments(i, j):
        c, _, _, _, v, u, H0, D0, Q0 = data(i, True)
        s, y, A, da, w, m, H, D, Q = data(j, False)
        d = s - c
        if abs(d) < one / 10000:
            a = H.union(H0)
            b = D.union(D0)
            f = Q.union(Q0)
            return a, a / 2, b / 2, b / 6, f / 3, f / 12
        a = (m - u) / d
        e = (w - v - u * d) / d**2
        b = (H - a) / d
        t = (a - 2 * e) / d
        return a, e, b, t, (D - 2 * b) / d, (b - 3 * t) / d

    def go(i, j, d):
        _, _, _, _, _, w, _, _, _ = data(i, True)
        _, _, _, _, _, v, _, _, _ = data(i + d, True)
        _, y, A, L, _, _, _, _, _ = data(j, False)
        _, u, B1, D, _, _, _, _, _ = data(j + d, False)
        if 2 * y + v < 0:
            return 1
        U = (2 * y + v).union(2 * u + w)
        a, e, b, t, f, g = [
            x.union(z) for x, z in zip(moments(i, j), moments(i + d, j + d))
        ]
        G = (t * a - 2 * e * b) / a**3
        J = (g * a * a - 4 * t * b * a - 2 * e * f * a + 6 * e * b * b) / a**4
        # The row reaching C also bounds the derivative of (2*pi-Delta)/T.
        if i + d == M:
            U += B(0).union(cap)
        if -2 * L.union(D) * e / a**2 - 3 * A.union(B1) * G + U * J < 0:
            return 1
        check(d > 1, ("twist", i, j, d, G, J))
        h = d // 2
        return sum(go(i + x, j + y, h) for x in [0, h] for y in [0, h])

    N = 16
    s = 0
    for i in range(N):
        s += sum(go(i * (M // N), j * (M // N), M // N) for j in range(N))
        print("twist slab", S.key, i, s, flush=True)


if __name__ == "__main__":
    for index in [150, 200]:
        twist(Profile(index))
