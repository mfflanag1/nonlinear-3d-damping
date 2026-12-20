"""Deterministic integer brackets for finite sections of (5.4).

All entries are positive. For any x>0 the component ratios of K^t K x
bound its spectral radius above and below. The all-T proof is in Section 5.2.
"""
from fractions import Fraction
from math import isqrt

Q = 1 << 36


def root(p, q):
    """Lower endpoint for Q sqrt(p/q), absolute error less than one."""
    return isqrt((Q * Q * p) // q)


def cell(m, n, j, case):
    b = 1 + abs(m - n)
    u, v = j + abs(m), j + abs(n)
    if case == "plain":
        return Q // b + root(1, b * v)
    if case == "conjugated":
        return root(v, b * b * u) + root(1, b * u)
    if case == "excess weight":
        # Replace the weight ratio w_n/w_m by its square.
        return (Q * v) // (b * u) + root(v, b * u * u)
    if case == "lost width":
        return Q // b + root(1, b)
    raise ValueError(case)


def matvec(rows, x):
    return [sum(a * u for a, u in zip(row, x)) for row in rows]


def section(N, J, case):
    # Preserve even vectors under simultaneous reflection of both indices.
    # A[m,n] pairs the +/- n columns, E[n,m] pairs +/- m in the transpose.
    # The omitted upper correction in either application is 2 per cell.
    A, E = [], [[] for n in range(N + 1)]
    for m in range(N + 1):
        row = []
        for n in range(N + 1):
            same = cell(m, n, J, case)
            mirrored = cell(m, -n, J, case)
            row.append(same + (mirrored if n else 0))
            E[n].append(same + (mirrored if m else 0))
        A.append(row)
    return A, E


def inflate(y, x):
    error = 2 * (2 * sum(x) - x[0])
    return [v + error for v in y]


def bracket(N, J, case):
    A, E = section(N, J, case)
    x = [Q] * (N + 1)
    for step in range(80):
        y = matvec(A, x)
        z = matvec(E, y)
        lower = min(v // u for v, u in zip(z, x))
        upper = max((v + u - 1) // u for v, u in zip(z, x))
        if step > 0 and (upper - lower) * 100000 < lower:
            yplus = inflate(y, x)
            zplus = inflate(matvec(E, yplus), yplus)
            upper = max((v + u - 1) // u for v, u in zip(zplus, x))
            lo, hi = isqrt(lower), isqrt(upper) + 1
            if not 0 < lo <= hi or 10000 * (hi - lo) > lo:
                raise ValueError("unresolved singular value")
            return lo, hi
        top = max(z)
        x = [max(1, (v * Q) // top) for v in z]
    raise ValueError("iteration exhausted")


def check(N, J, case, limit):
    R = 1 + 2 * sum(Fraction(1, k + 1) for k in range(1, 2 * N + 1))
    lo, hi = bracket(N, J, case)
    if lo > limit * R * Q:
        raise ValueError("violates norm bound")
    if hi > limit * R * Q:
        raise ValueError("inconclusive enclosure")
    a, b = Fraction(10000 * lo, Q) / R, Fraction(10000 * hi, Q) / R
    return f"[{int(a)},{int(b)+1}]"


print("Integer enclosures for 10000 ||K||/R_N. Full indices -N through N.")
print("N J plain conjugated")
count = 0
for N in (8, 16, 32, 64, 128, 256):
    for J in sorted({1, isqrt(N), N // 4}):
        print(N, J, check(N, J, "plain", 2), check(N, J, "conjugated", 3))
        count += 2
print(count, "finite operator norm bounds verified.")
for case, limit in [("excess weight", 3), ("lost width", 2)]:
    try:
        check(256, 1, case, limit)
    except ValueError as err:
        if str(err) != "violates norm bound":
            raise
    else:
        raise ValueError("control escaped " + case)
    print("reject", case)
