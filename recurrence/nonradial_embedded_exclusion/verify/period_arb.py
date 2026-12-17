"""Radial-period enclosures, using monotone rectangles in theta."""

from profile_arb import *


def radial(S, b, N):
    # b=None denotes the exact surface
    R = b if b is not None else S.R
    y0 = S.y(R) if b is not None else B(0)
    summ = B(0)
    for i in range(1, N):
        z = (B(i) / (2 * N)).sin_pi()
        summ += (R * R * (1 - z * z) / (2 * (S.y(R * z) - y0))).sqrt()
    return pi / N * (summ + (R / (2 * (1 - y0)).sqrt()).union(1 / S.A(R).sqrt()))


def period(S):
    T = radial(S, None, 32768)
    check(T.rad() < B(".002"), T)
    print("Tmax", T, "edge", 2 * pi / T, flush=True)
    if S.key != 101:
        R = S.R
        a = (R * 4 / 5).mid()
        M = 16
        y = S.y(a)
        u = a * a * S.A(a)
        E = B(0)
        for i in range(M):
            r = a * (B(i) / (2 * M)).sin_pi()
            E += 2 + (r * r * S.A(r) - u) / (S.y(r) - y)
        E /= M
        c = B(".12")
        check(E > 1 and S.A(R) * R**2 < c * E, (E, S.A(R) * R**2))
        for i in range(48):
            x, y = a * i / 48, a * (i + 1) / 48
            T1 = radial(S, y, 128)
            check(T1**2 * (1 + S.y(x) / c) < T**2, ("coarse", i, T1, S.y(x)))
        print("T correction c=0.12 verified, outer exponent lower", E.lower())
    return (2 * pi / T) ** 2


if __name__ == "__main__":
    for index in [150, 200, 101]:
        period(Profile(index))
