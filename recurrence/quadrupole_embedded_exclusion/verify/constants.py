"""Rational checks of numerical relaxations in the analytic estimates.

This file uses no profile or orbit computations. The simple bounds on pi,
sqrt(2) and log(2) are checked here using rational arithmetic.
"""

from fractions import Fraction as F


def verify(label, *tests):
    if not all(tests):
        raise ArithmeticError((label, tests))
    print("PASS", label)


def atan_bounds(q):
    # Enclose atan(1/q) by two successive alternating truncations.
    terms = [F((-1) ** i, (2 * i + 1) * q ** (2 * i + 1)) for i in range(12)]
    return sum(terms), sum(terms[:-1])


def verify_constants():
    pl, pu = F(314, 100), F(22, 7)
    sl, su = F(141421, 100000), F(141422, 100000)
    om = F(231, 200)
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    low = sum(F(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(16))
    high = low + F(2, 33 * 3**33) * F(9, 8)
    verify(
        "Machin formula, roots and logarithms",
        pl < 16 * a - 4 * d < 16 * b - 4 * c < pu,
        sl**2 < 2 < su**2,
        3 * om**2 > 4,
        F(69, 100) < low < high < F.from_float(0.693147180559946),
        12 * high < F(208, 25),
        F.from_float(0.45) > F(9, 20),
        F.from_float(0.12) < F(1, 8),
    )
    p = F(11, 20 * 132)
    X = F(25, 256)
    verify(
        "strip slopes, central comparison, group truncations",
        p > F(1, 250),
        2 * F(11, 20) > F(35, 32),
        1 - 5 * X > F(1, 2),
        X + pu * X / 4 + 1 + pu * (1 + 2 * X) / 2 < F(41, 10),
        29 * F(3, 25) > 3 * F(9, 8),
        (24 * F(3, 25)) ** 2 > 8,
        65**2 > 64**2 + 8,
    )
    # Worst d=13 for the quadrupole and d=13 ell for ell>=3.
    sigma = F(115, 128)
    high_per_degree = F(1, 2 * 39) + pu * (1 + F(1, 26)) / 8 + (pu / 2 + F(4, 5)) / 13
    quad = ((1 + pu * 14 / 4) / 2 + 2 * (pu / 2 + F(4, 5))) / 13
    Croot = 1 / pl + 2 / F(2236, 1000)
    verify(
        "periodic estimates and scaling",
        (F(2236, 1000)) ** 2 < 5,
        1 - 2 * F(9, 20) * om / 64 > sigma,
        1 + om / (64 * sigma) < F(9, 8),
        quad**2 < 3 * F(3, 5) ** 2,
        1 + F(6, 5) * Croot < 3,
        3 * (1 + om / 16) / (2 * sigma) < 2,
        high_per_degree < F(7, 10),
        F(2645, 1000) ** 2 < 7,
        1 / (pl * F(2645, 1000)) + F(1, 2) < F(65, 100),
        64 * 5 < 54 * 6,
    )
    A = F(41, 100)
    J = F(13, 10) + A * 19 * F(69, 100)
    verify(
        "localized Green integrals",
        pu**2 / 4 < F(5, 2),
        4 / pl**2 < A,
        (2 - F(5, 12)) / (6 * (1 - F(5, 12)) ** 2) < F(4, 5),
        1 + F(1, 5) + F(1, 50) > F(50, 41),
        A * F(6, 5) + F(4, 5) < F(13, 10),
        J > F(66, 10) > F(2569, 1000) ** 2,
        om * (F(8, 5) + 1 / (pl * F(2569, 1000))) < 2,
    )
    drift = F(9, 20) * om
    verify(
        "fixed-pericentre counts",
        22 * (2 * su + drift) < 54 * sl + drift,
        34 * (F(6, 5) * su + drift) < 54 * sl + drift,
        (1 + F(35, 64)) / 2 < F(78, 100),
        43 * F(78, 100) < 34,
        28 * F(78, 100) < 22,
    )
    verify(
        "ordinary interior and terminal pole estimates",
        54 * su * 8 < 611,
        (F(1, 2) + pu * 611 / 8 + pu / 2 + F(4, 5)) / sl < 260,
        1 + 2 * 260 / sl < 400,
        F(250, 12) < 25,
        F(255, 9) < 30,
        614 * 5 * 30 * 125 * 50000 < 6 * 10**11,
        614 * 5 * 30 * 125 * 500 < 6 * 10**9,
    )
    l = 2**19
    verify(
        "two-sided angular count and second moment",
        F(387, 1000) ** 2 < F(3, 20),
        3 / (F(23, 20) ** 2 + 2 * F(23, 20) * F(387, 1000)) < F(36, 25),
        F(20, 17) ** 2 < F(36, 25),
        F(l + 1, 8 * l) < F(354, 1000) ** 2,
        F(12, 5) * F(354, 1000) < F(85, 100),
        l > 700**2,
    )
    verify(
        "small angular gaps and extreme solutions",
        2 + pu / 2 + 2 * pu + F(8, 5) + 2 * pu < 20,
        (2 + 20 * F(5, 4)) ** 2 < 1000,
        1 / (2 * (1 - 1 / sl)) < 2,
        F(3, 4 * 512) > F(1, 1024),
        4096000 * su * 8 < 6 * 10**7,
        6 * 10**7 < 10**8,
        64 * 255 * 10**4 * 4 < 7 * 10**8,
        4096000 * su * 64 < 4 * 10**8,
        255 * 4 * 10**8 * F(6, 5) / 2 < 62 * 10**9,
    )


if __name__ == "__main__":
    verify_constants()
