"""One radial orbit (pericentre zero) bounds the distinguished static direction."""

from profile_arb import B, pi, check, one


def projection(S, nmax=3, M=512, grid=128):
    g = B("3.5") if S.key == 150 else B("4.125")
    norm = B(".757") if S.key == 150 else B(".570")
    z = [(B(i) / (2 * M)).sin_pi() for i in range(M + 1)]
    dz = [z[i + 1] - z[i] for i in range(M)]
    zz = [1 / (z[i] * z[i + 1]) if i else B(0) for i in range(M)]

    def samples(b, surface=False):
        y = [S.y(b * t) for t in z]
        if surface:
            y[-1] = B(0)
        Q = [b * ((1 - z[i] ** 2) / (2 * (y[i] - y[-1]))).sqrt() for i in range(M)]
        Q.append(1 / S.A(b).sqrt())
        check(min(x.lower() for x in Q) > 0, "radial quadrature")
        yy = [
            max(x.lower(), B(0)).union(max(x.upper(), B(0))) ** g
            if x > 0
            else B(0).union(max(x.upper(), B(0)) ** g)
            for x in y
        ]
        return Q, yy

    b = one / 2
    low, y0 = samples(b)
    lines = []
    while True:
        surf = not (b + one / grid < S.R)
        c = S.R if surf else b + one / grid
        high, y1 = samples(c, surf)
        left = [B(0)]
        for i in range(M):
            left.append(left[-1] + low[i].union(high[i + 1]))
        # Independent right integrals improve angles close to apocentre.
        right = B(0)
        ang = [None] * M
        for i in reversed(range(M)):
            ang[i] = (left[i].union(left[i + 1]) / left[-1]).intersection(
                1 - right.union(right + low[i].union(high[i + 1])) / left[-1]
            )
            right += low[i].union(high[i + 1])
        u = 2 * M / left[-1]
        J = [dz[i] * z[i].union(z[i + 1]) * y0[i].union(y1[i + 1]) for i in range(M)]
        row = []
        for n in range(1, nmax + 1):
            A = B(0)
            # theta <= 2t and sin(t)>=2t/pi control the first cell.
            D = (pi * n) ** 2 * z[1]
            for i in range(M):
                s = (n * ang[i]).sin_pi()
                A += J[i] * s
                if i:
                    D += dz[i] * zz[i] * s.abs_upper() ** 2
            row.append((b**5 * A.abs_lower() ** 2 / (D * norm)).lower())
        lines.append((u.lower(), u.upper(), row))
        if surf:
            break
        low, y0, b = high, y1, c
    print(
        "radial projection",
        S.key,
        len(lines),
        "cells",
        M,
        "angle panels",
        nmax,
        "harmonics",
    )
    return lines
