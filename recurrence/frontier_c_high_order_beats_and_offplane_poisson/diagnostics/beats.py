"""Arithmetic and independent finite-dimensional checks, outside the proof."""
from fractions import Fraction as F
from math import ceil, cos, sin, pi


def powers():
    for m in (F(11, 2), F(6), F(13, 2), F(55, 8)):
        beta = (m-3)/2
        steps = ceil(2*beta/(2-beta))
        jmax = 2*steps
        cutoff = 5*(2+jmax)
        prep = 1000*(1+steps)
        assert F(127*cutoff, 100*prep) == F(127, 10000)
        assert 3+(steps-1)*(2-beta) < m <= 3+steps*(2-beta)
        p = [F(3-beta+j) for j in range(jmax+1)]
        for i in range(1, steps+1):
            p = [min(p[j+2-r]+r for r in range(3))-beta
                 for j in range(len(p)-2)]
            assert all(x == 3-beta+j+i*(2-beta) for j, x in enumerate(p))
        assert p[0]+beta >= m
        print(f"m={m}, beta={beta}, steps={steps}, final powers: "
              f"tail={3+2*beta}, iteration={p[0]+beta}")
    assert F(240-32, 4) > 2*8+6+1
    assert all(3+n*(2-2) < 7 for n in range(100))  # endpoint fails


def gap():
    # The normalized gap |rp-n|/(p+n) decreases then increases in n.
    # Include the clipped minimizer if the nearest integer lies outside.
    eps, detuning, rational = F(1, 2**14), F(1, 2**21), F(33, 31)
    assert detuning**2 == eps**3
    ratio = rational+detuning-eps**2
    k = int(1/(8*rational.denominator*detuning))
    best = None
    for p in range(1, 2*k+1):
        r = int(p*ratio)
        for n in {min(r, 2*k-p), min(r+1, 2*k-p)}:
            value = abs(p*ratio-n)/(detuning*(p+n))
            best = value if best is None else min(value, best)
    assert best == (1-eps**2/detuning)/(1+rational)
    assert abs(31*(rational+eps**2)-33) <= eps**2*(31+33)
    print(f"model detuning: K={k}, minimum normalized divisor={best}")
    print("control: order-epsilon-squared detuning enters the shear band")


def add(*args):
    return [[sum(x[i][j] for x in args) for j in range(4)] for i in range(4)]


def scale(c, x):
    return [[c*v for v in row] for row in x]


def transpose(x):
    return list(zip(*x))


def mul(x, y):
    return [[sum(a*b for a, b in zip(r, c)) for c in transpose(y)] for r in x]


def off(a, b, c, d):
    return [[0, 0, a, b], [0, 0, c, d], [a, c, 0, 0], [b, d, 0, 0]]


def graph():
    unit = [[int(i == j) for j in range(4)] for i in range(4)]
    zero = scale(0, unit)
    d = [[0, -3, 0, 0], [3, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
    x = scale(F(1, 13), off(2, 0, -1, 1))
    c = scale(F(1, 17), off(-1, 3, -4, 1))
    u = add(unit, c)
    b = add(d, mul(x, c))
    metric = add(unit, scale(-1, mul(c, c)))
    for sign in (-1, 1):
        dc = add(x, mul(d, c), scale(-1, mul(c, d)),
                 scale(sign, mul(c, mul(x, c))))
        factor = add(mul(add(d, x), u), scale(-1, dc), scale(-1, mul(u, b)))
        dm = scale(-1, add(mul(dc, c), mul(c, dc)))
        change = add(dm, mul(transpose(b), metric), mul(metric, b))
        assert (factor == zero) == (sign == -1)
        assert (change == zero) == (sign == -1)
    print("exact graph: factorization and moving metric verified, "
          "reversed cubic sign rejected")


def inverse():
    # Solve a forced line by Neumann iteration and check by centered difference.
    omega = 1.375
    shear = 0.132
    coeff = 0j
    for _ in range(16):
        coeff = (1+1j*shear*coeff)/(1j*omega)
    value = lambda t: coeff*complex(cos(omega*t), sin(omega*t))
    h = 1.e-5
    err, bad = [], []
    for k in range(32):
        t = 2*pi*k/(32*omega)
        raw = (value(t+h)-value(t-h))/(2*h)-complex(cos(omega*t), sin(omega*t))
        err.append(abs(raw-1j*shear*value(t)))
        bad.append(abs(raw+1j*shear*value(t)))
    assert max(err) < 2.e-9 and min(bad) > 0.1
    print("numerical axial inverse: residual < 2e-9, reversed shear > 0.1")


if __name__ == "__main__":
    powers()
    gap()
    graph()
    inverse()
