"""Radial-period enclosures, using monotone rectangles in theta."""

from profile_arb import B, pi


def radial(S, b, N):
    # b=None denotes the exact surface
    R = b if b is not None else S.R
    y0 = S.y(R) if b is not None else B(0)
    summ = B(0)
    for i in range(1, N):
        z = (B(i) / (2 * N)).sin_pi()
        summ += (R * R * (1 - z * z) / (2 * (S.y(R * z) - y0))).sqrt()
    return pi / N * (summ + (R / (2 * (1 - y0)).sqrt()).union(1 / S.A(R).sqrt()))
