"""Independent finite tests of the secular identities. No proof inputs.

The log records classifications, not machine-specific last digits. Each row
requires a matching computation and rejection of a specified wrong one.
"""
from math import cos, exp, fsum, hypot, isfinite, pi, sin, sqrt

PASSED = []


def pair(name, observed, expected, altered, mutation, tol=2e-8):
    """Errors are absolute, scaled upward for values of magnitude above one."""
    scale = max(1., abs(expected))
    if not all(map(isfinite, (observed, expected, altered))):
        raise ArithmeticError((name, observed, expected, altered))
    if abs(observed - expected) > tol * scale:
        raise ArithmeticError(("mismatch", name, observed, expected))
    if abs(altered - expected) < 1000 * tol * scale:
        raise ArithmeticError(("insensitive", name, altered, expected))
    PASSED.append(name)
    print("PASS  " + name + "  |  REJECT  " + mutation)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return (b * f - c * e, c * d - a * f, a * e - b * d)


def lin(s, x, t, y):
    return tuple(s * a + t * b for a, b in zip(x, y))


def unit(x):
    r = hypot(*x)
    return tuple(a / r for a in x)


def form(x, y):
    # Fixed real symmetric trace-free Q.
    a, b, c = y
    return dot(x, (2*a - b + 3*c, -a - 3*b + c, 3*a + b + c))


def derivative(f, x, step=2**-14):
    return (f(x - 2*step) - 8*f(x - step) + 8*f(x + step)
            - f(x + 2*step)) / (12*step)


def gauss(order):
    """Gauss-Legendre rule on [-1,1] generated independently of any table."""
    nodes = []
    for i in range(order):
        x = cos(pi * (i + .75) / (order + .5))
        for _ in range(15):
            p, q = 1., x
            for j in range(2, order + 1):
                p, q = q, ((2*j - 1)*x*q - (j - 1)*p) / j
            dq = order * (x*q - p) / (x*x - 1)
            if abs(q / dq) < 5e-16:
                break
            x -= q / dq
        else:
            raise ArithmeticError("quadrature node")
        nodes.append((x, 2 / ((1 - x*x) * dq*dq)))
    return nodes


NODES = gauss(64)
ARCS = tuple(cos(pi * (i + .5) / 160) for i in range(160))
M, A, D = 1.7, 2.5, 1.4       # mass, semimajor axis, focal distance
J = sqrt(M * A * (1 - (D/A)**2))
U = unit((1., 2., -3.))
N = unit(cross(U, (3., -.2, 1.)))
W = cross(N, U)


def mean(f, d, semicircle=False):
    # S and T by a Chebyshev grid independent of the orbit grid.
    return fsum(f(A + d*s) * (1 - s*s if semicircle else 1.)
                for s in ARCS) / len(ARCS)


def monopole(r):
    return -2.3 / sqrt(r*r + .9**2)


def qrad(r):
    return 3 * 2.3 * .9**2 * r / (r*r + .9**2)**2.5


def dipole(r):
    return r * exp(-.35*r)


def grad_dipole(r):
    return (3 - .35*r) * dipole(r)


def wire(d):
    """Time quadrature by Cartesian points parametrized by eccentric anomaly."""
    b = sqrt(A*A - d*d)
    for k in range(256):
        e = (k + .17) * 2*pi / 256
        point = lin(A*cos(e) - d, U, b*sin(e), W)
        r = hypot(*point)
        yield r, unit(point), r / (256*A)


def check_wire():
    grid = tuple(wire(D))
    accel = fsum(weight * dot(ray, U) / r**2 for r, ray, weight in grid)
    bad = fsum(dot(ray, U) / r**2 for r, ray, _ in grid) / len(grid)
    pair("central dipole screening", accel, 0., bad, "uniform eccentric anomaly")

    for power in (2, 3):
        val = fsum(weight * form(ray, ray) / r**power for r, ray, weight in grid)
        amp = (sqrt(M) / J)**(2*power - 3) / A**1.5
        exact = -.5 * amp * form(N, N)
        pair("wire quadrupole r^-" + str(power), val, exact,
             -.5 * amp * form(U, U), "use periapse axis instead of normal")

    angular = fsum(weight * dot(ray, U) * dipole(r) for r, ray, weight in grid)
    target = -D / A * mean(grad_dipole, D, True)
    pair("orbit dipole transform", angular, target, -D / A * mean(dipole, D, True),
         "drop radial derivative and change coefficient")

    def averaged(j):
        d = A * sqrt(1 - j*j / (M*A))
        return fsum(weight * monopole(r) for r, _, weight in wire(d))

    pair("apsidal derivative at fixed a", derivative(averaged, J),
         -J / M * mean(qrad, D, True), -J / M * mean(qrad, D),
         "arcsine in place of semicircle")


def check_poisson():
    # Integrate the l=1 source of one wire outward from an interior probe.
    # The eccentric anomaly eliminates both radial square-root endpoints.
    for angle in (.54, 1.71, 2.35):
        radius = A - D*cos(angle)
        span = (pi - angle) / 2
        terms = []
        for x, weight in NODES:
            e = angle + span * (x + 1)
            r = A - D*cos(e)
            cos_true = (A*cos(e) - D) / r
            terms.append(weight * span * r / (pi*A) * cos_true / r**2)
        g = -radius * fsum(terms)
        kernel = sqrt(D*D - (radius - A)**2) / (pi*A*D)
        pair("dipole Poisson transfer E=" + str(angle), g, kernel, -g,
             "reverse the Volterra sign")


def check_variance():
    def ratio(d):
        return mean(grad_dipole, d, True) / mean(qrad, d, True)

    def primitive(d):
        return d*d * mean(grad_dipole, d, True) * ratio(d)

    z = ratio(D)
    slope = D * (2*z*mean(grad_dipole, D) - z*z*mean(qrad, D))
    pair("derivative of d^2 (Tg)^2/Tq", derivative(primitive, D), slope,
         2*D*z*mean(grad_dipole, D), "freeze the denominator")

    limit = 1.9
    defect, total, cost = [], [], []
    for x, w in NODES:
        d = (1 + x) * limit / 2
        weight = w * limit / 2
        density = (1 - (d/limit)**2)**2
        neg_derivative = 4*d / limit**2 * (1 - (d/limit)**2)
        z = ratio(d)
        direct = mean(lambda r: (grad_dipole(r) - z*qrad(r))**2 / qrad(r), d)
        raw = mean(lambda r: grad_dipole(r)**2 / qrad(r), d)
        defect.append(weight * d * density * direct)
        total.append(weight * d * density * raw)
        cost.append(weight * neg_derivative * primitive(d))
    variance = fsum(defect)
    if variance < .01:
        raise ArithmeticError("missing strict variance")
    pair("integrated strict Jensen defect", variance, fsum(total) - fsum(cost),
         fsum(total) + fsum(cost), "reverse the action integration by parts")


def check_leakage():
    # Average over all orbital frames. First tilt the physical vector J*n
    # by the Hamiltonian torque h cross u. Differentiate its direction
    # and length numerically, without using either scalar evolution law.
    h = (1.4, -.1, 2.1)
    flow = (.3, 1., -.8)
    for p in (1, 3):
        samples, altered = [], []
        for z, weight in gauss(10):
            s = sqrt(1 - z*z)
            for j in range(12):
                phi = 2*pi*j/12
                n = (s*cos(phi), s*sin(phi), z)
                e = (-sin(phi), cos(phi), 0.)
                other = cross(n, e)
                for k in range(12):
                    phase = 2*pi*k/12
                    u = lin(cos(phase), e, sin(phase), other)
                    w = cross(n, u)
                    torque = cross(h, u)
                    factor = weight * dot(flow, w) / (2 * 12 * 12)

                    def observable(t, frozen=False):
                        momentum = lin(J, n, t, torque)
                        direction = n if frozen else unit(momentum)
                        return form(direction, direction) / hypot(*momentum)**p

                    samples.append(factor * derivative(observable, 0.))
                    altered.append(factor * derivative(lambda t: observable(t, True), 0.))
        theory = (3 - p) * form(flow, h) / (15 * J**(p + 1))
        pair("angular leakage p=" + str(p), fsum(samples), theory, fsum(altered),
             "freeze the orbital normal under torque")


if __name__ == "__main__":
    check_wire()
    check_poisson()
    check_variance()
    check_leakage()
    print("Numerical pairs:", len(PASSED), "matched and", len(PASSED), "controls rejected.")
