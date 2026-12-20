"""Offline checks of finite identities and exponents in extension.tex.

All examples are diagnostics. No numerical bound is an input to the paper.
"""

from cmath import exp
from fractions import Fraction as F
from itertools import permutations
from math import cos, fsum, pi, prod, sin


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def ledger():
    beta, target, iterations = F(999, 500), F(701, 100), 2500
    r, eta, gamma, loss = F(1, 40), F(1, 20), F(2, 5), F(1, 1000)
    fixed_width = 127 * 5 * (2 + 2 * iterations)
    degree = 1000 * (1 + iterations)
    require(fixed_width < F(13, 1000) * (100 * degree), "fixed support")
    require(2 * fixed_width >= F(13, 1000) * (100 * degree),
            "doubled support control")
    graph = 3 + iterations * (2 - beta)
    require(graph == 8 and 3 + iterations * (2 - 2) < target,
            "graph gain must vanish at beta=2")
    longitude = 1 - loss - eta
    sublevel = gamma / 8 - r / 2
    parts = (
        beta - loss - 1 - eta - 2 * gamma,
        longitude - 2 * eta - gamma,
        min(F(1, 2), 1 - 3 * eta) - gamma,
    )
    require(parts == (F(147, 1000), F(449, 1000), F(1, 10)),
            "good-set powers")
    square = min(sublevel, *parts, 2 * eta, F(1, 2),
                 2 * (longitude - eta), 1 + beta - loss - eta)
    gain = min(square / 2 - 3 * loss, eta - 2 * loss, (25 - 3) * loss)
    require(square == F(3, 80) and gain == F(63, 4000),
            "short mean square and shell powers")
    raw = 3 + 2 * beta
    full = min(graph, 4 + 2 * beta, raw + r, raw + gain, 3 + 2 * 3)
    require(raw < 7 < target < full and full - target == F(7, 4000),
            "unaveraged control must miss the target")
    require(8 - target == F(99, 100) and (240 - 32) // 4 > 23,
            "work and angular absorption")
    print(f"Exact graph residual order {graph}, fixed width {fixed_width}")
    print(f"Exact TT* good powers {', '.join(map(str, parts))}")
    print(f"Exact TT* square gain {square}, mean gain {gain}")
    print(f"Exact full order {full}, target {target}, margin {full-target}")
    print(f"Controls rejected: doubled support, beta=2, unaveraged order {raw}")


def determinant(rows):
    indices = range(len(rows))
    total = F(0)
    for p in permutations(indices):
        inversions = sum(p[i] > p[j] for i in indices for j in range(i+1, len(p)))
        total += (-1)**inversions * prod(rows[i][p[i]] for i in indices)
    return total


def finite_type():
    # At any time absorb the phases into the coefficients of cos and sin.
    def matrix(a, b):
        return [[0, a, 0, b],
                [-a**2, 0, -b**2, 0],
                [0, -a**3, 0, -b**3],
                [a**4, 0, b**4, 0]]

    a, b = F(7, 3), F(5, 4)
    value = abs(determinant(matrix(a, b)))
    require(value == (a*b)**3 * (a*a-b*b)**2 > 0, "time derivative matrix")
    require(all(determinant(matrix(*speeds)) == 0
                for speeds in [(a, a), (a, -a), (0, b)]), "colliding controls")
    print(f"Exact finite-type determinant magnitude {value}")
    print("Controls degenerate: equal magnitudes and a zero frequency")


def graph():
    # Real blocks with signature J. Multiplication of J by -i is immaterial.
    def matrix(rows):
        return tuple(tuple(F(x) for x in row) for row in rows)

    def add(*terms):
        return matrix([[sum(row) for row in zip(*rows)] for rows in zip(*terms)])

    def neg(a):
        return matrix([[-x for x in row] for row in a])

    def multiply(a, b):
        return matrix([[sum(x*y for x, y in zip(row, col))
                        for col in zip(*b)] for row in a])

    def symmetric_off(p, q, z):
        return matrix([[0, 0, p, q], [0, 0, q, z],
                       [p, q, 0, 0], [q, z, 0, 0]])

    identity = matrix([[int(i == j) for j in range(4)] for i in range(4)])
    signature = matrix([[int(i == j) * (1 if i < 2 else -1)
                         for j in range(4)] for i in range(4)])
    diagonal = matrix([[0, -2, 0, 0], [2, 0, 0, 0],
                       [0, 0, 0, 3], [0, 0, -3, 0]])
    x = symmetric_off(F(2, 7), F(1, 4), F(-3, 5))
    c = symmetric_off(F(1, 11), F(1, 17), F(-1, 7))
    cdot = symmetric_off(F(-2, 11), F(1, 6), F(2, 9))
    change = add(identity, c)
    xc = multiply(x, c)
    leading = add(x, neg(cdot), multiply(diagonal, c), neg(multiply(c, diagonal)))
    residual = add(multiply(add(diagonal, x), change), neg(cdot),
                   neg(multiply(change, add(diagonal, xc))))
    require(residual == add(leading, neg(multiply(c, xc))), "Riccati residual")
    require(residual != add(leading, multiply(c, xc)), "cubic sign control")
    metric = multiply(multiply(tuple(zip(*change)), signature), change)
    require(metric == multiply(signature, add(identity, neg(multiply(c, c)))),
            "pullback metric")
    require(metric != multiply(signature, add(identity, multiply(c, c))),
            "metric control")
    print("Exact matrix graph and pullback metric agree. Both reversed signs fail.")


def mixed_form():
    """A finite label model of the TT* identity with angular translations.

    The direct adjoint norm uses a periodic grid. The alternative calculation
    uses Fourier products of two pulled-back factors with the same label.
    This checks the composition sign, not a decay rate for the stellar maps.
    """
    labels = ((0.19, 0.31, 0.7, 1.3), (0.52, 0.67, -0.5, 0.4),
              (0.29, 0.43, 1.2, -0.8))
    times = (0.02, 0.17, 0.41, 0.87)
    grid = [2*pi*j/64 for j in range(64)]
    direct, paired, wrong = [], [], []
    for mu, weight, b1, b2 in labels:
        for longitude in (2*pi*j/16 for j in range(16)):
            shifts = [0.27*(b1*cos(2*longitude-2.1*t) +
                            b2*cos(2*longitude-1.6*t)) for t in times]

            def coefficient(i, k):
                t = times[i]
                return (weight * exp(1j*(k*t + longitude)) +
                        (1-weight) * (1 + 0.12j*k) * exp(-1j*(t + k*longitude)))

            def wave(i, angle):
                return (1 + 0.2*cos(angle)) * sum(
                    coefficient(i, k)*exp(1j*k*angle) for k in (2, 3, 7))

            series = []
            for i in range(len(times)):
                modes = {}
                for k in (2, 3, 7):
                    for delta, scale in ((0, 1), (-1, 0.1), (1, 0.1)):
                        modes[k+delta] = modes.get(k+delta, 0j) + scale*coefficient(i, k)
                series.append(modes)
            normalization = mu / (16 * len(times)**2)
            direct.append(normalization*fsum(
                abs(sum(wave(i, angle + shift) for i, shift in enumerate(shifts)))**2
                for angle in grid)/len(grid))
            for i, left in enumerate(series):
                for j, right in enumerate(series):
                    for k, val in left.items():
                        factor = normalization*val.conjugate()*right[k]
                        paired.append((factor*exp(1j*k*(shifts[j]-shifts[i]))).real)
                        wrong.append((factor*exp(1j*k*(shifts[j]+shifts[i]))).real)
    value, check, control = map(fsum, (direct, paired, wrong))
    require(abs(value-check) < 1e-11, "discrete adjoint norm and paired integral")
    require(abs(value-control) > 0.01, "sum of shifts must fail")
    print(f"Discrete TT* direct {value:.9f}, paired {check:.9f}, wrong sign {control:.9f}")


def short_primitive():
    # Independent midpoint quadrature versus the exact mean of one cosine.
    phase, omega, length = 0.23, 17.2, 0.31
    samples = 32768
    times = [length*(j+0.5)/samples for j in range(samples)]
    mean = (sin(phase)-sin(phase-omega*length))/(length*omega)
    target = cos(phase) - mean
    derivative = [-omega*sin(phase-omega*t) for t in times]
    triangular = length*fsum((1-t/length)*v for t, v in zip(times, derivative))/samples
    flat = length*fsum(derivative)/samples
    require(abs(target-triangular) < 1e-8, "short primitive derivative")
    require(abs(target-flat) > 0.1, "unweighted primitive control")
    print(f"Short derivative {triangular:.8f}, endpoint minus mean {target:.8f}, flat {flat:.8f}")


if __name__ == "__main__":
    ledger()
    finite_type()
    graph()
    mixed_form()
    short_primitive()
    print("All checks passed. Diagnostic examples only.")
