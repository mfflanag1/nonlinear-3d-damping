"""Finite-rank upper form and trial lower form. No orbit sampling."""

from flint import arb_series as Series, arb_mat as Mat
from period_arb import *

ctx.cap = 12


def inertia(M):
    # symmetric unpivoted congruence
    a = M.tolist()
    neg = 0
    for j in range(len(a)):
        d = a[j][j]
        check(d > 0 or d < 0, ("uncertain pivot", j, d, M))
        neg += int(d < 0)
        for i in range(j + 1, len(a)):
            for l in range(j + 1, len(a)):
                a[i][l] -= a[i][j] * a[j][l] / d
    return neg


def values(S, x, N):
    if N == 1:
        y, v = S.raw(x)

        # End cells intersect the boundary. Enclose powers for y>=0 separately.
        def ex(a):
            if y > 0:
                return y**a
            return B(0).union(y.upper() ** a)

        return x, y, v, ex
    y, v = S.raw(x)
    check(y > 0 and x > 0, "Taylor domain")
    r = Series([x, 1])
    w = Series(jet(x, x * y, v, S.p, N))
    Y = w / r
    return r, Y, w.derivative(), lambda a: Y**a


def fields(S, x, N, tau, n, edge):
    p, k = S.p, S.k
    r, y, v, ex = values(S, x, N)
    U = y - v
    rho = ex(p)
    b = p * ex(p - 1)
    z = B(".12") * p * (p - 1) / (k - 1) * ex(p - 2) if edge is not None else 0
    mu = []
    for j in range(2 * n - 1):
        mu.append(b + z)
        b = b * y * (k + j) / (p + j)
        z = z * y * (k - 1 + j) / (p - 1 + j)
    f = [r * m for m in mu[:n]]
    D = [[r * r * mu[i + j] for j in range(n)] for i in range(n)]
    if edge is None and S.key != 101:
        powerq = B("3.5") if S.key == 150 else B("4.125")
        f.append(r * (3 * ex(powerq) - powerq * U * ex(powerq - 1)))
        zero = r * 0
        for row in D:
            row.append(zero)
        D.append([zero] * n + [r**4 * ex(2 * powerq) / B(".285")])
    if edge is not None:
        V = -y - v - edge * r * r / 2
        sig = p * ex(p - 1) * U - 3 * rho
        f.append(r * (mu[0] * V - sig))
        for i in range(n):
            D[i].append(r * r * mu[i] * V)
        D.append([D[j][-1] for j in range(n)] + [r * V * f[-1]])
    return mu[0] / tau, f, D


def grid(S, H):
    a = B(0)
    h = one / 2**23
    yield a, h, 1
    a = h
    while S.R - a > one / 2**22:
        h = H
        while not (h * 8 <= a and h * 8 < S.R - a):
            h /= 2
        yield a, h, 7
        a += h
    yield a, S.R - a, 1


def cell(S, x, h, N, tau, n, edge, X, V):
    # X,V include the homogeneous column (last)
    q, f, D = fields(S, x.union(x + h), N, tau, n, edge)
    l = len(f)
    f.append(B(0) if N == 1 else Series([0]))
    c = lambda a, i: a[i] if N != 1 else a
    # Separate tubes for u and u', with the Taylor remainder on the entire cell.
    Z = []
    W = []
    for j in range(l + 1):
        a, b = X[j], V[j]
        t = h.upper()
        u = abs(c(q, 0)).upper()
        check(t * t * u < 1, "tube")
        M = (abs(a) + t * abs(b) + t * t * abs(c(f[j], 0)) / tau) / (1 - t * t * u)
        L = u * M + abs(c(f[j], 0)) / tau
        W.append(b + B(0, t) * L)
        Z.append(a + B(0, t) * W[-1])

    def coeff(q, f, D, Z, W, count):
        A = []
        P = []
        F = []
        for j in range(l + 1):
            # u''=-q*u-f/tau
            u = [Z[j], W[j]]
            for i in range(count):
                u.append(
                    -(sum(c(q, m) * u[i - m] for m in range(i + 1)) + c(f[j], i) / tau)
                    / ((i + 1) * (i + 2))
                )
            A.append(u[1 : count + 1])
            P.append([(i + 1) * u[i + 1] for i in range(1, count + 1)])
            F.append(u)
        C = [
            [
                [
                    (
                        sum(c(f[i], m) * F[j][s - m] for m in range(s + 1))
                        + (c(D[i][j], s) if j < l else 0)
                    )
                    / (s + 1)
                    for s in range(count)
                ]
                for j in range(l + 1)
            ]
            for i in range(l)
        ]
        G = [[[c(d, s) / (s + 1) for s in range(count)] for d in row] for row in D]
        return A, P, C, G

    A, P, C, G = coeff(q, f, D, Z, W, N)
    if N > 1:
        Q, J, T = fields(S, x, N, tau, n, edge)
        J.append(Series([0]))
        AA, PP, CC, GG = coeff(Q, J, T, X, V, N - 1)
        for M, L in [(A, AA), (P, PP)]:
            for j in range(l + 1):
                M[j][:-1] = L[j]
        for M, L in [(C, CC), (G, GG)]:
            for row, r in zip(M, L):
                for col, k in zip(row, r):
                    col[:-1] = k
    delta = lambda a: h * horner(a, h)
    mat = lambda rows: Mat([[delta(col) for col in row] for row in rows])
    return (
        [a + delta(d) for a, d in zip(X, A)],
        [b + delta(d) for b, d in zip(V, P)],
        mat(C),
        mat(G),
    )


def upper(S, edge=None):
    if edge is None:
        tau, n = (B(".96"), 1) if S.key == 101 else (B(".32"), 3)
    else:
        tau, n = (B(".95"), 3) if S.key == 150 else (B(".80"), 1)
    l = n + int(S.key != 101)
    X = [B(0)] * (l + 1)
    V = [B(0)] * l + [B(1)]
    C = Mat(l, l + 1)
    D = Mat(l, l)
    count = 0
    H = one / 128
    for step, (a, h, N) in enumerate(grid(S, H)):
        s = V[-1] > 0
        X, V, c, d = cell(S, a, h, N, tau, n, edge, X, V)
        C += c
        D += d
        check(V[-1] > 0 or V[-1] < 0, ("shooting sign", a, V[-1]))
        count += int(s != (V[-1] > 0))
    M = Mat([[C[i, j] - C[i, l] * V[j] / V[l] for j in range(l)] for i in range(l)])
    print(
        "upper",
        S.key,
        "edge" if edge is not None else "static",
        "steps",
        step + 1,
        "shooting",
        V[-1],
        "index",
        count,
        "D-, Schur-",
        inertia(D),
        inertia(M),
        flush=True,
    )
    check(M.overlaps(M.transpose()), "symmetry test")
    check(inertia(D) == 0 and inertia(M) == count, "index test")
    if edge is None and S.key != 101:
        print(
            "static <= ",
            tau,
            "times I plus .285 normalized rank one, q norm^2",
            D[l - 1, l - 1] * B(".285"),
            flush=True,
        )
        check(
            D[l - 1, l - 1] * B(".285") < B(".757" if S.key == 150 else ".570"),
            "rank norm",
        )
        return tau + B(".285")
    print("radial norm <=", tau, flush=True)
    return tau


def lower(S, edge):
    p, k = S.p, S.k
    alpha = B("1.35") if S.key == 150 else one
    q = [one] if S.key == 150 else [one, B("-2.2"), B("2.6")]
    u = [
        sum(q[j] * q[i - j] for j in range(len(q)) if 0 <= i - j < len(q))
        for i in range(2 * len(q) - 1)
    ]

    def term(x, N):
        r, y, v, ex = values(S, x, N)
        rho = ex(p)

        def avg(a):
            m = one
            s = 0
            for i, c in enumerate(a):
                s = s + c * m
                m = m * y * (k + i) / (p + 1 + i)
            return s

        return [
            alpha * r**4 * rho * rho * avg(q) ** 2,
            r * r * rho * avg(u) * (y - v + r * r * (rho - edge)),
        ]

    total = [B(0), B(0)]
    for x, h, N in grid(S, one / 32):
        I = term(x.union(x + h), N)
        if N == 1:
            total = [s + h * a for s, a in zip(total, I)]
        else:
            t = term(x, N)
            for j in range(2):
                total[j] += h * horner(
                    [t[j][i] / (i + 1) for i in range(N - 1)] + [I[j][N - 1] / N], h
                )
    a, b = total
    print("lower", S.key, "alpha", alpha, "Rayleigh ratio at edge", a / b, flush=True)
    target = B("1.015") if S.key == 101 else B("1.017")
    check(a > target * b and b > 0, "positive control failed")
    return alpha
