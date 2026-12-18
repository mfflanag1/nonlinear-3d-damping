"""Constant potential upper comparison in log radius."""

from profile_arb import B, one, check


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
