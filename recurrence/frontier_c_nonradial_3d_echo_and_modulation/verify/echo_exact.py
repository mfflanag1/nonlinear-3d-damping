"""Exact checks for the return calculation. No PDE or spectral input."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial


def require(value, name):
    if not value:
        raise ArithmeticError(name)


def add(*terms):
    out = [Q(0)] * max(map(len, terms))
    for term in terms:
        for j, x in enumerate(term):
            out[j] += x
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def prod(*terms):
    out = (Q(1),)
    for term in terms:
        acc = [Q(0)] * (len(out) + len(term) - 1)
        for j, x in enumerate(term):
            for k, y in enumerate(out):
                acc[j + k] += x * y
        out = tuple(acc)
    return out


def power(poly, n):
    return prod(*([poly] * n))


def integral(poly):
    return sum(x / (j + 1) for j, x in enumerate(poly) if j % 2 == 0)


plus = (Q(1), Q(1))
minus = (Q(1), Q(-1))


@lru_cache(None)
def direct(p, a):
    # Legendre derivative times the Laurent expansion of the rotated circle.
    # Suppress normalization and divide by the value at the north pole.
    degree = p + a
    total = (Q(0),)
    for j in range(a // 2 + 1):
        n = a - 2 * j
        if n % 2:
            continue
        c = Q((-1) ** j * factorial(2 * degree - 2 * j),
              2 ** degree * factorial(j) * factorial(degree - j) * factorial(n))
        for k in range(min(n // 2, p) + 1):
            factor = Q((-1) ** k * comb(p, k) * comb(n, n // 2 + k), 2 ** (p + n))
            term = prod((factor * c,), power(plus, p - k + n // 2),
                        power(minus, k + n // 2))
            total = add(total, term)
    val = sum(total)
    if a % 2:
        return total
    return tuple(t * (2 ** p) / val for t in total)


@lru_cache(None)
def jacobi(a, b):
    # Binomial expansion of the Rodrigues expression.
    return add(*(prod((Q((-1) ** (a - j) * comb(a, j) * comb(a + b, a - j), 2 ** a),),
                      power(minus, a - j), power(plus, j)) for j in range(a + 1)))


def connection(a, b, count):
    # Positive two-term raising recurrence, independent of integration.
    coeff = {a: Q(1)}
    for i in range(count):
        new = {}
        for j, w in coeff.items():
            x = Q(j + b + i + 1, 2 * j + b + i + 1)
            new[j] = new.get(j, Q(0)) + x * w
            if j:
                new[j - 1] = new.get(j - 1, Q(0)) + (1 - x) * w
        coeff = new
    return coeff


def angular():
    comparisons = 0
    forbidden = 0
    branch = 0
    for p in range(9):
        for a in range(10):
            ref = direct(p, a)
            if a % 2:
                require(ref == (0,), "great-circle parity")
                forbidden += 1
                continue
            require(ref == prod(power(plus, p), jacobi(a, 2 * p)), "orientation identity")
            comparisons += 1
    for ell in range(1, 4):
        for m in range(2, 6):
            p = m * ell
            for row in range(0, 9, 2):
                expansion = connection(row, 2 * (p - ell), 2 * ell)
                for col in range(0, 9, 2):
                    observed = integral(prod(direct(p - ell, row), direct(ell, 0), direct(p, col)))
                    norm = Q(2 ** (2 * p), 2 * p + 2 * col + 1)
                    predicted = expansion.get(col, 0) * norm
                    require(observed == predicted, "coupling normalization")
                    require((observed > 0) == (0 <= row - col <= 2 * ell), "angular support")
                    if observed and row > col:
                        branch += 1
    leg = direct(0, 2)
    require(integral(prod(leg, leg, leg)) / integral(prod(leg, leg)) == Q(2, 7),
            "pure quadrupole return")
    require(integral(prod(leg, leg, leg)) != Q(2, 7), "omitted norm control")
    require(direct(1, 2) != prod(plus, jacobi(2, 0)), "wrong Jacobi weight control")
    require(branch > 0, "discarding higher branches must fail")
    print(f"angular identities {comparisons}   forbidden {forbidden}   higher branches {branch}")
    print("quadrupole diagonal 2/7   wrong weight, omitted norm and one-branch controls rejected")


def schedules():
    count = 0
    for d in range(2, 13):
        for L, M in ((47, 3), (103, 5), (Q(73, 2), Q(5, 3))):
            for j in range(d - 1):
                m = d - j
                t = Q(d * L + j * M, m)
                later = Q(d * L + (j + 1) * M, m - 1)
                earlier = Q(m * t - M, m + 1)
                require(earlier < t < later, "causality")
                require(m * t + M == (m - 1) * later, "phase cancellation")
                require(m * (t + M) == (later - t) * m * (m - 1), "bracket transfer")
                require(m * t - M != (m - 1) * later, "wrong old-age sign control")
                require(m * t != (m - 1) * later, "omitted old age control")
                count += 1
    for incoming in (-1, 1):
        for old in (-1, 0, 1):
            n = incoming + old
            require(not n or Q(incoming, n) <= 1, "dipole forbidden future ratio")
    print(f"causal transfers {count}   wrong sign and missing age rejected   pure dipole blocked")


def abel_moments():
    # A^2 on y^k, integrated from zero, with pi removed in the second factor.
    first = Q(2)
    second = Q(1, 2)
    for k in range(25):
        require(first * second == Q(1, k + 1), "Abel composition")
        require(first * second != Q(1, k + 2), "shifted power control")
        first *= Q(2 * k + 2, 2 * k + 3)
        second *= Q(2 * k + 3, 2 * k + 4)
    print("Abel composition 25 rational moments   shifted power rejected")


if __name__ == "__main__":
    angular()
    schedules()
    abel_moments()
