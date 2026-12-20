"""Exact algebra in small models, never a proof input. Run with standard Python."""
from fractions import Fraction as F
from math import comb
from collections import defaultdict


def check(test, what):
    if not test:
        raise AssertionError(what)


def poly(*args):
    return [F(x) for x in args]


def add(*terms):
    out = [F(0)] * max(map(len, terms))
    for p in terms:
        for j, v in enumerate(p):
            out[j] += v
    return out


def mul(*terms):
    a = [F(1)]
    for b in terms:
        c = [F(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i + j] += x * y
        a = c
    return a


def der(a):
    return [j * a[j] for j in range(1, len(a))]


def barrier(n):
    t = poly(0, 1)
    d = poly(137, -99, 38)
    p = add(mul(poly(3, -3), d), poly(0, 0, n))
    num = add(mul(t, add(p, mul(poly(-1, 2), d)),
                  add(mul(der(p), d), mul(poly(-1), p, der(d)))),
              mul(p, d, add(p, mul(poly(-3, 5), d))))
    check(num[:2] == [0, 0], "double zero")
    # Pull the power basis back by t=x/(1+x) after division by t^2.
    return [sum(c * comb(6-i, j-i) for i, c in enumerate(num[2:]) if i <= j)
            for j in range(7)]


def sphere(p):
    return sum(x / (j + 1) for j, x in enumerate(p) if j % 2 == 0)


expected = [37538, 701577, 637097, 43630, 14102, 108865, 719]
check(barrier(59) == expected, "circle polynomial")
check(min(barrier(58)) < 0 and F(60, 76) > F(7, 9), "nearby barriers")
check(F(59, 76) < F(7, 9) and 1 + F(5, 9) + F(25, 162) > F(5, 3), "ends")
print("circle residual", *expected)
print("reject numerator 58 at coefficient", min(barrier(58)), "and 60 at endpoint")
shape = poly(1, 0, -1)
p2 = sphere(mul(shape, shape))
coef = sphere(mul(shape, shape, poly(1, 0, -3))) / p2
check(coef == F(4, 7), "projection")
for l in range(4, 86, 2):
    p = F(comb(l, l // 2), 2**l)
    check(10*l*p*p/(2*l+1) <= F(5, 8), "central block")
print("angular projection", coef, "and 41 even-degree checks")

# A two-label model with two different angular blocks. The Fourier exponents
# are 2i(m phi - p theta1 - q theta2), with an extra z^k. Strip a common
# imaginary unit from all derivative equations. Keys start with label index.
J = (F(2), F(3))
lam = (F(1), F(9, 10))
u = ((F(4, 5), F(3, 5)), (F(-3, 5), F(4, 5)))
g4 = (F(1, 8), F(1, 5))


def combine(*terms):
    out = defaultdict(F)
    for factor, series in terms:
        for key, v in series.items():
            out[key] += factor * v
    return {k: v for k, v in out.items() if v}


def derivative(a, rates):
    return combine((1, {k: -2 * (k[2]*rates[0] + k[3]*rates[1])*x
                        for k, x in a.items()}))


def bracket(a, b):
    out = defaultdict(F)
    for (s, m, p, q, k), x in a.items():
        for (t, n, r, v, j), y in b.items():
            if t == s and m*j != n*k:
                out[s, m+n, p+r, q+v, k+j-1] += 2*(m*j-n*k)*x*y/J[s]
    return combine((1, out))


def channels(a, solve=False):
    # Decompose each azimuthal order into the two polar shapes and then
    # diagonalize in label space. Denominators are checked before use.
    out = defaultdict(F)
    for m, p, q in sorted({k[1:4] for k in a}):
        check(abs(m) == 1, "azimuthal order")
        polar = []
        for s in range(2):
            c0, c2, c4 = (a.get((s, m, p, q, j), F(0)) for j in (0, 2, 4))
            check(c0+c2+c4 == 0, "vanish at poles")
            polar.append((c0-c4/7, -c4/7))
        for h, spec in enumerate((lam, g4)):
            sh = (shape, mul(shape, poly(-1, 0, 7)))[h]
            for i in range(2):
                coeff = sum(u[i][s]*polar[s][h] for s in range(2))
                if solve:
                    den = 2*(m*spec[i]-p*lam[0]-q*lam[1])
                    if not den:
                        check(not coeff, "failed cubic solvability")
                        continue
                    coeff /= den
                else:
                    coeff *= spec[i]
                for s in range(2):
                    for j, x in enumerate(sh):
                        out[s, m, p, q, j] += coeff * u[i][s] * x
    return combine((1, out))


def build():
    d, a, b = {}, {}, {}
    for s in range(2):
        d[s, 0, 0, 0, 1] = J[s]
        for m in (1, -1):
            for j, x in ((0, 1), (2, -1)):
                a[s, m, m, 0, j] = x * u[0][s] / 2
                a[s, m, 0, m, j] = x * u[1][s] / 2
                b[s, 0, -m, m, j+1] = -x * u[0][s]*u[1][s]/J[s]
    return d, a, b


def primitive(a):
    out = {}
    for k, x in a.items():
        den = -2*(k[2]*lam[0] + k[3]*lam[1])
        check(den != 0, "quartic secular term")
        out[k] = x/den
    return out


d, b1, b2 = build()
gb1 = channels(b1)
kap = coef*sum((u[0][s]*u[1][s]/J[s])**2 for s in range(2))
eta = (-kap*lam[1], -kap*lam[0])
check(eta[0]-eta[1] == kap*(lam[0]-lam[1]) > 0, "beat direction")
forcing = bracket(b2, gb1)
b3 = channels(combine((1, forcing), (-1, derivative(b1, eta))), True)
gb3 = channels(b3)
b4 = primitive(combine((1, bracket(b1, gb3)), (1, bracket(b3, gb1)),
                       (-1, derivative(b2, eta))))
check(all((k[1] == 0 or abs(k[1]) == 2) and k[-1] % 2 for k in b4), "parity")
check(any(abs(k[1]) == 2 for k in b4), "nonzonal quartic term")
B = [d, b1, b2, b3, b4]
GB = [{}, gb1, {}, gb3, {}]


def residual(order, src, fields, speed):
    terms = [(-1, bracket(x, fields[order-i])) for i, x in enumerate(src)
             if 0 <= order-i < len(fields)]
    for index, rates in ((order, lam), (order-2, speed)):
        if 0 <= index < len(src):
            terms.append((1, derivative(src[index], rates)))
    return combine(*terms)


sizes = [len(residual(j, B, GB, eta)) for j in range(1, 8)]
check(sizes[:4] == [0]*4 and sizes[4] > 0, "order of the residual")
print("two-label kappa", kap, "speed shifts", *eta)
print("nonzero Fourier monomials in residual, orders 1..7", *sizes)
for name, order, changed, fields, speed in [
    ("omitted torque", 2, [d, b1, {}, b3, b4], GB, eta),
    ("linear clock", 3, B, GB, (0, 0)),
    ("reversed shift", 3, B, GB, (-eta[0], -eta[1])),
    ("omitted induced field", 3, B, GB[:3], eta),
    ("omitted primitive", 4, B[:4], GB, eta),
]:
    size = len(residual(order, changed, fields, speed))
    check(size > 0, name)
    print("reject", name, "at order", order, "nonzero terms", size)

# Check the multiplier identity and a matched-frequency exclusion.
for omega in (2*lam[0], -2*lam[1]):
    for m in range(-4, 5):
        for eig in (F(0), F(1, 9), F(1, 4)):
            den = -m*eig-omega
            check(den and -omega/den-m*eig/den == 1, "homological sign")
def divisor(m, eig, omega):
    return 1/(-m*eig-omega)


try:
    divisor(-2, lam[0], 2*lam[0])
except ZeroDivisionError:
    pass
else:
    raise AssertionError("matched root must be removed")
wrong = divisor(2, F(1, 9), -2*lam[0])
check((-2*lam[0]-2*F(1, 9))*wrong != 1, "wrong denominator")
# Equal areas alone do not imply that disjoint disks touch. A finite
# grid of tested circles limits how far a disk can move unobserved.
grid = [F(i, 4) for i in range(1, 17)]
check(F(1) in grid and all(y-x < 1 for x, y in zip([0]+grid, grid)), "annulus widths")
check(not any(x < 1 < y for x, y in zip(grid, grid[1:])), "no strict nesting")
broken = [x for x in grid if x != 1]
check(any(x < 1 < y for x, y in zip(broken, broken[1:])), "missing equal-area probe")
print("Grid of 16 circles. Deleting the equal-area probe permits strict nesting.")
check(F(11, 4)-2 == F(3, 4) and F(2)-2 == 0, "work budget")
print("54 off-resonant sign identities. Matched denominator is zero.")
print("time-integrated error has exponent 3/4. Dropping the odd layer leaves 0.")
print("Exact diagnostics only. No continuum proof inputs.")
