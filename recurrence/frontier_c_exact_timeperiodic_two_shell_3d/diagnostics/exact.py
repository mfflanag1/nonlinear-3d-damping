"""Exact algebra checks for a real rotating wave. No proof inputs.

Fractions only. The coarea example uses a local toy frequency map. The
spherical cubature is exact through degree four by sign symmetry and the
moments E[x^4]=1/5 and E[x^2 y^2]=1/15.
"""

from fractions import Fraction as F


def pair(name, actual, expected, failure, fault):
    if actual != expected:
        raise ArithmeticError(f"{name}: {actual} != {expected}")
    if failure == expected:
        raise ArithmeticError(f"{name}: control escaped ({fault})")
    print(f"PASS {name}   REJECT {fault}")


def plus(mu):
    # Recover A in (mu cos u + i sin u)^2 = A e^(2iu) + B e^(-2iu) + C
    # from two axial samples and one Pythagorean sample.
    ax, ay = mu**2, F(-1)
    c, s = F(3, 5), F(4, 5)
    im = 2 * mu * c * s
    return ((ax - ay) / 2 + im / (2 * c * s)) / 2


def orientation():
    # Boole's rule on [-1,1] with probability normalization.
    nodes = [F(i, 2) for i in range(-2, 3)]
    mean_square = sum(w * plus(mu)**2 for w, mu in
                      zip((7, 32, 12, 32, 7), nodes, strict=True)) / 90
    positive_and_negative = 2 * mean_square / 4
    pair("inclination 1/5 and real pair 1/10",
         (mean_square, positive_and_negative), (F(1, 5), F(1, 10)),
         (mean_square, 2 * mean_square), "complex wave as real amplitude")
    return positive_and_negative


def sphere_variance(a, b, c, s, *, marker_axis=0):
    # Each entry is weight, (x^2, y^2, z^2), xy. On cube vertices
    # group the four signs giving each value of xy. Group axis pairs too.
    sphere = [(F(2, 15), tuple(F(i == j) for j in range(3)), F(0))
              for i in range(3)]
    sphere += [(F(3, 10), (F(1, 3),) * 3, F(sign, 3)) for sign in (-1, 1)]
    mean = derivative = mixed = F(0)
    for w, squared, xy in sphere:
        x2, y2, _ = squared
        u = a * ((x2 - y2) * c + 2 * xy * s) + b * (squared[marker_axis] - F(1, 3))
        du = 2 * a * (-(x2 - y2) * s + 2 * xy * c)
        mean += w * u
        derivative += w * du
        mixed += w * u * du
    return 2 * (mixed - mean * derivative)


def variance():
    vals = [(F(4, 7), F(-2, 3), F(3, 5), F(4, 5)),
            (F(-3, 2), F(-7, 6), F(-5, 13), F(-12, 13))]
    expected = [-8 * a * b * s / 15 for a, b, c, s in vals]
    pair("mixed radial variance derivative -8ab sin(2tau)/15",
         [sphere_variance(*row) for row in vals], expected,
         [sphere_variance(*row, marker_axis=2) for row in vals],
         "put marker on rotation axis")


def strip(delta, g, weight, *, volume=True):
    # H=2I+J+gJ^2/2. Replace the Dirac mass at D=2gJ=w by
    # 1/(2h) on |D-w|<h and integrate J*D, or just D for the control.
    # Units suppress pi times phase measure, -f' and squared radial trace.
    w = 2 * delta

    def average(h):
        lo, hi = (w - h) / (2 * g), (w + h) / (2 * g)
        degree = 3 if volume else 2
        return 2 * g * (hi**degree - lo**degree) / (2 * h * degree)

    # Exactly cancel the h^2 correction of this quadratic integrand.
    rate = weight * delta**2 * (4 * average(w / 4) - average(w / 2)) / 3
    return w * rate, 2 * rate


def coarea(weight):
    g = F(7, 4)
    ds = (F(1, 32), F(1, 64))
    expected = [(d**5 / (5 * g**2), d**4 / (5 * g**2)) for d in ds]
    pair("stripped work delta^5/(5g^2) and torque work/delta",
         [strip(d, g, weight) for d in ds], expected,
         [strip(d, g, weight, volume=False) for d in ds],
         "omit J in volume")


def grad(fn, point):
    # Centered differences are exact on quadratics. Extrapolate once
    # to handle a quartic composition.
    def centered(i, h):
        def shifted(t):
            return fn(*(a + (t if j == i else 0) for j, a in enumerate(point)))
        return (shifted(h) - shifted(-h)) / (2 * h)

    h = F(1, 4096)
    return [(4 * centered(i, h / 2) - centered(i, h)) / 3 for i in range(len(point))]


def action_derivatives(sign):
    d, g = F(1, 32), F(7, 4)
    k = (-1, 2, 2)
    rows, targets = [], []
    for j in (d / g, 2 * d / g):
        at = (F(1, 4), j, F(0))

        def energy(i, angular, node):
            return 2 * i + angular + g * angular**2 / 2

        def slope(speed):
            return grad(lambda i, angular, node:
                        (1 - energy(i, angular, node) + speed * node)**2, at)

        p = 2 * (1 - energy(*at))
        raw, shifted = slope(0), slope(sign * d)
        km = lambda x: sum(a * b for a, b in zip(k, x, strict=True))
        rows.append((km(raw), km(shifted),
                     sum((a - b)**2 for a, b in zip(raw, shifted, strict=True))))
        targets.append((-2 * p * g * j, -2 * p * (g * j - d), (p * d)**2))
    return rows, targets


def jacobi():
    rows, targets = action_derivatives(1)
    pair("resonant cancellation and gradient cost p delta at L3=0",
         rows, targets, action_derivatives(-1)[0], "opposite Jacobi shift")


def cartesian_residual(inner, *, ignore_marker=False):
    # Polynomial jets at two separate points. K=H-d L3, tau=d t.
    d, c, s = F(1, 16), F(5, 13), F(12, 13)
    at = (F(4, 5), F(-3, 7), F(2, 9), F(3, 8), F(1, 7), F(-2, 5))

    def h(x, y, z, u, v, w):
        r2 = x**2 + y**2 + z**2
        rotor = (x**2 - y**2) * c + 2 * x * y * s
        marker = F(0) if ignore_marker else x**2 - r2 / 3
        return (r2 + u**2 + v**2 + w**2) / 2 + d * (rotor if inner else marker)

    def k(x, y, z, u, v, w):
        return h(x, y, z, u, v, w) - d * (x * v - y * u)

    a, b = grad(k, at), grad(h, at)
    bracket = sum(a[i] * b[i + 3] - b[i] * a[i + 3] for i in range(3))
    x, y = at[:2]
    dt = 2 * d**2 * (-(x**2 - y**2) * s + 2 * x * y * c) if inner else F(0)
    return dt + bracket, F(0) if inner else -2 * d**2 * x * y


def transport():
    both = (True, False)
    pair("Jacobi derivative in rotor and tilted marker patches",
         [cartesian_residual(i)[0] for i in both],
         [cartesian_residual(i)[1] for i in both],
         [cartesian_residual(i, ignore_marker=True)[0] for i in both],
         "ignore static marker torque")


if __name__ == "__main__":
    coarea(orientation())
    variance()
    jacobi()
    transport()
