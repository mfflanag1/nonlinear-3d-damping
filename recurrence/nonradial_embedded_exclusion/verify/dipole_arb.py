"""Lower bound on logarithmic period slope and the dipole index."""

from functools import lru_cache
from profile_arb import *


def slope(S):
    p = S.p

    # Include the full rectangle, in radius variables (squares in formulae).
    @lru_cache(None)
    def data(i, inner):
        x = (S.C.upper() if inner else S.R.upper()) * i / 2**18
        y = S.y(x)
        A = S.A(x)
        rho = power(y, p) if y > 0 else B(0).union(abs(y).upper() ** p)
        H = (rho + A) / 2
        if i == 0:
            neg = p / 10
        elif x <= one / 1024:
            neg = -sum(S.centre(x)[3:5]) / 2
        else:
            neg = (
                ((3 * A - rho) / (2 * x * x) + p * abs(y) ** (p - 1) * A / 2) / 2
                if y > 0
                else (3 * A - rho) / (4 * x * x) + B(0, abs(y).upper() ** (p - 1))
            )
        return x * x, x * x * A - 2 * y, H, neg

    @lru_cache(None)
    def terms(i, j):
        c, u, H, b = data(i, True)
        s, v, U, a = data(j, False)
        if abs(s - c) > one / 100000:
            return (v - u) / (s - c), 2 * (v - u - (s - c) * U) / (s - c) ** 2
        return H.union(U), b.union(a)

    def go(i, j, d):
        F, _ = terms(i, j)
        _, G = terms(i + d, j + d)
        if G * (B(".32") - data(i + d, True)[1]) > F**2:
            return 1
        check(d > 1, ("slope", i, j, d, F, G))
        h = d // 2
        return sum(go(i + x, j + y, h) for x in [0, h] for y in [0, h])

    n = go(0, 0, 2**18)
    print("slope boxes", n, "correction 0.16", flush=True)


def index(S, l, tau, xi, expected):
    p = S.p
    k = S.k

    def mu(y):
        return p * y ** (p - 1) + B(xi) * p * (p - 1) / (k - 1) * y ** (p - 2)

    a = one / 16
    z = B((2 * l + 1) ** 2) / 4
    tau = B(tau)
    X = one
    V = (z - a * a * mu(one) / tau).sqrt()
    j = 0
    h = one / 512
    n = 0
    while a < S.R:
        b = a * h.exp()
        g = z - b * b * mu(S.y(a)) / tau
        check(h * h * abs(g) < 1, "frequency")
        if g > 0:
            u = g.sqrt()
            C = (h * u).cosh()
            L = (h * u).sinh() / u
        else:
            check(g < 0, "zero potential")
            u = (-g).sqrt()
            C = (h * u).cos()
            L = (h * u).sin() / u
        Z = C * X + L * V
        W = C * V + g * L * X
        check(Z > 0 or Z < 0, "zero sign")
        j += int((X > 0) != (Z > 0))
        X, V = Z, W
        a = b
        n += 1
    check(a > S.R and X * (V + (2 * l + 1) * X / 2) > 0, "exterior zero")
    print(
        "Sturm",
        S.key,
        l,
        tau,
        xi,
        "log intervals",
        n,
        "zeros",
        j,
        "end",
        X,
        V,
        flush=True,
    )
    check(j == expected, "wrong index")


if __name__ == "__main__":
    for key in [150, 200]:
        S = Profile(key)
        slope(S)
        index(S, 1, ".4", "0", 1)
        index(S, 2, ".5", "0", 0)
