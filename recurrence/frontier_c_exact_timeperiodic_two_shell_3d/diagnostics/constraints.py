"""Rational tests of the moment and sheet arguments on toy data."""
from fractions import Fraction as F


def pair(label, ok, fault, control):
    if not ok or fault:
        raise ArithmeticError(label + " failed or missed " + control)
    print(f"PASS {label}   REJECT {control}")


def cross(a, b):
    return tuple(a[i-2]*b[i-1]-b[i-2]*a[i-1] for i in range(3))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def torque(n):
    return tuple(2*c for c in cross(n, (n[0], -n[1], 0)))


def rank(a, b):
    rows = [torque(n) for n in [a, b, tuple(x+y for x, y in zip(a, b, strict=True))]]
    return dot(rows[0], cross(*rows[1:]))


def sheet():
    # The two planes have normals (2,3,1) and (0,0,1).
    pair("torque spans three dimensions", rank((1, 0, -2), (0, 1, -3)) != 0,
         rank((1, 0, 0), (0, 1, 0)) != 0, "use an eigenplane")
    # Weights dual to (1,r^-2,v) for v=r^2, r=1,2,3.
    rs = (F(1), F(2), F(3))
    vals = [r*r for r in rs]
    weights = cross((1, 1, 1), [r**-2 for r in rs])
    normalized = [w/dot(weights, vals) for w in weights]

    def moment(v):
        return dot(normalized, [3-7*r**-2+v(r) for r in rs])

    pair("sheet projection isolates torque", moment(lambda r: r*r) == 1,
         moment(lambda r: 3+r**-2) == 1, "radial dependence lost")


def layer():
    # A compactly cut polynomial in the kinetic coordinate
    # h=A+gamma*|Y|^2/2. The normalized pushforward is dh.
    a, upper = F(-2, 3), F(7, 2)
    k = F(3, 5)
    f = lambda h: (h-k)*(upper-h)**2
    df = lambda h: (upper-h)*(upper+2*k-3*h)
    integral = -(upper-a)*(df(a)+4*df((a+upper)/2)+df(upper))/6
    pair("fiber integral of negative derivative", integral == f(a),
         -integral == f(a), "wrong primitive sign")

    def signal(eps, curvature):
        # b0, b1 can vary with the scale. An even difference removes both.
        value = lambda j: 3/eps+7*j+curvature*j*j
        return (value(eps)+value(-eps)-2*value(0))/(eps**2)

    scales = [F(1, 2**j) for j in (2, 12, 24, 44)]
    pair("scaled even second difference", all(signal(e, 2) == 4 for e in scales),
         all(signal(e, 0) == 4 for e in scales), "affine streaming term alone")
    # The first-order generator rotates the line and changes angular momentum.
    n = (F(3, 5), F(4, 5), F(0))
    y = (F(4), F(-3), F(2))
    grad = (2*n[0], -2*n[1], 0)
    y_work = dot(y, torque(n))
    line_work = dot(cross(y, n), grad)
    pair("first-order layer energy cancellation",
         dot(y, n) == 0 and line_work-y_work == 0,
         line_work+y_work == 0, "reverse torque")


if __name__ == "__main__":
    sheet()
    layer()
