"""Independent finite tests of the secular identities. No proof inputs.

The log records classifications, not machine-specific last digits. Each row
requires a matching computation and rejection of a specified wrong one.
"""
from math import cos, exp, fsum, gamma, hypot, isfinite, log2, pi, sin, sqrt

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


def check_true_anomaly():
    # New cases use M = 1. Compute velocities by the eccentric hodograph
    # and positions by the polar conic, with the physical time element.
    a, e = 3.7, .46
    j = sqrt(a * (1 - e*e))
    speeds, unweighted, tensors = [], [], []
    for k in range(256):
        angle = 2*pi*(k + .28) / 256
        c, s = cos(angle), sin(angle)
        r = j*j / (1 + e*c)
        x = lin(r*c, U, r*s, W)
        v = lin(-s/j, U, (e+c)/j, W)
        dt = r*r / (256*j*a**1.5)
        speeds.append(dt * dot(v, v))
        unweighted.append(dot(v, v) / 256)
        tensors.append(dt * form(x, x))
    pair("Kepler virial", fsum(speeds), 1/a, fsum(unweighted),
         "uniform true anomaly")
    # Independent Cartesian eccentric-anomaly second moments.
    transverse = a*a*(1-e*e)*form(W, W)/2
    along = a*a*form(U, U)
    pair("smooth quadrupole r^2", fsum(tensors),
         transverse + (.5+2*e*e)*along, transverse + (.5+e*e)*along,
         "omit eccentric time weighting")


def check_annulus():
    # The outer turning point is q, the inner is p. Smooth tapers in
    # p and Q-q multiply (Q-q)^(-1/4). The control removes that power.
    Q, width, alpha = 5.2, .8, .31
    p_nodes = [(2.4 + .4*x, .4*w*exp(1-1/(1-x*x))) for x, w in NODES]
    theta_nodes = [(pi*(x+1)/4, pi*w/4) for x, w in gauss(24)]

    def phase(p, q):
        a = (p + q)/2
        period = 2*pi*a**1.5
        # Include the Jacobian of (p,q) -> (a,d).
        return 8*pi*pi*period / (2*a**3) / 2

    def taper(u, flat):
        return exp(-u/(width-u)) * (1 if flat else u**(-.25))

    def mass(flat):
        total = []
        for x, w in NODES:
            y = (1+x)/2
            u = width*y**4
            q = Q-u
            total.append(w*2*width*y**3 * taper(u, flat) *
                         fsum(wp * phase(p, q) * (q-p)/2 for p, wp in p_nodes))
        return fsum(total)

    norms = [mass(False), mass(True)]

    def radial(s, flat):
        # Integrate at r=Q-s. Use Q-q=s sin^4(theta) for both endpoint
        # singularities. Retain q-r separately to avoid near cancellation.
        radial_values, dipole_values = [], []
        for theta, weight in theta_nodes:
            y = sin(theta)
            u = s*y**4
            q = Q-u
            gap = s*cos(theta)**2*(1+y*y)
            dq = 4*s*y**3*cos(theta)
            scale = weight*dq*taper(u, flat) / (pi*norms[flat])
            v0 = v1 = 0.
            for p, wp in p_nodes:
                root = sqrt(gap*(Q-s-p))
                wire_mass = wp*phase(p, q)
                v0 += wire_mass * (q-p) / ((q+p)*root)
                v1 += wire_mass * 2*alpha*root / (q+p)
            radial_values.append(scale*v0)
            dipole_values.append(scale*v1)
        return fsum(radial_values), fsum(dipole_values)

    def sample(s, flat):
        # The third row uses a *test* ellipse of apocenter Q, d=s.
        # For T use the angle variable, independent of the q quadrature.
        h = -s/(Q-s) * fsum(w/2 * sin(pi*(x+1)/2)**2 *
                            radial(s*(1-cos(pi*(x+1)/2)), flat)[1]
                            for x, w in gauss(32))
        return (*radial(s, flat), h)

    def slopes(flat):
        # Cancel a first-order edge correction by extrapolation.
        outer, middle, inner = [sample(2.**(-k), flat) for k in (16, 17, 18)]
        result = [2*log2(y/z)-log2(x/y) for x, y, z in zip(outer, middle, inner)]
        return result, middle, inner

    good, mid, small = slopes(False)
    control, _, _ = slopes(True)
    for name, measured, altered, exponent in zip(
            ("qrad", "b_g", "eta"), good, control, (.25, 1.25, 2.25)):
        pair("turning edge power " + name, measured, exponent, altered,
             "remove the singular apocenter weight")

    # Check normalizations as well as slopes. Ratios of the edge
    # constants eliminate the taper mass and the entire p integral.
    def ratios(row, s):
        qradial, bg, eta = row
        return bg / (s*qradial), -Q*eta / (s*bg)

    ratio1, ratio2 = [2*y-x for x, y in zip(ratios(mid, 2.**-17),
                                           ratios(small, 2.**-18))]
    pair("edge dipole normalization", ratio1, 4*alpha/5, ratio1/2,
         "replace d with the full diameter")
    semimean = 2**3.25 * gamma(2.75)*gamma(1.5) / (pi*gamma(4.25))
    pair("edge secular normalization", ratio2, semimean, 2*ratio2,
         "normalize the semicircle to probability")


def xyz(x):
    return x[0]*x[1]*x[2]


def cubic_slot(n):
    # Polarization of xyz, giving T(n,n,.).
    x, y, z = n
    return (y*z/3, x*z/3, x*y/3)


def check_cubic_wires():
    # Direct orbital integrals. The signed parameter continues the
    # eccentricity through zero along the chosen periapse direction.
    a = 1.83
    for s in (3, -4):
        def moment(e, weighted):
            terms = []
            for j in range(128):
                angle = (j + .23)*2*pi/128
                x = lin(a*(cos(angle)-e), U, a*sqrt(1-e*e)*sin(angle), W)
                radius = hypot(*x)
                dt = radius/a if weighted else 1.
                terms.append(dt*radius**s*xyz(unit(x)))
            return fsum(terms)/128

        pair("cubic wire derivative s=" + str(s),
             derivative(lambda e: moment(e, True), 0.),
             a**s * 3*(s+2)/8 * dot(cubic_slot(N), U),
             derivative(lambda e: moment(e, False), 0.),
             "omit orbital time weighting")


def check_critical_normals():
    # Differentiate the restriction of xyz in local coordinates on the
    # unit sphere. Test every signed axis and every signed diagonal.
    signs = (-1., 1.)
    axes = [tuple(sign*float(j == i) for j in range(3))
            for i in range(3) for sign in signs]
    diagonals = [unit((a, b, c)) for a in signs for b in signs for c in signs]

    def data(n):
        u = unit(cross(n, (2., -1., .3)))
        w = cross(n, u)

        def value(x, y, normalize):
            vec = lin(1., lin(1., n, x, u), y, w)
            return xyz(unit(vec) if normalize else vec)

        def grad(x):
            return hypot(derivative(lambda t: value(t, 0., True), x),
                         derivative(lambda t: value(x, t, True), 0.))

        def det(normalize):
            def curvature(i, j):
                # Centered second derivative along a tangent line.
                def second(h):
                    return (value(i*h, j*h, normalize) - 2*xyz(n)
                            + value(-i*h, -j*h, normalize)) / (h*h)
                return (4*second(.001)-second(.002))/3

            xx, yy = curvature(1, 0), curvature(0, 1)
            xy = (curvature(1, 1)-curvature(1, -1))/4
            return xx*yy-xy*xy

        return grad(0.), grad(.13), det(True), det(False)

    for name, normals, target in (("axes", axes, -1.), ("diagonals", diagonals, 4/3)):
        rows = [data(n) for n in normals]
        pair("cubic critical normals " + name, max(row[0] for row in rows),
             0., min(row[1] for row in rows), "move off critical direction")
        # On an axis the ambient gradient is zero, so omitting sphere
        # curvature affects the Hessian only at the diagonals.
        if name == "diagonals":
            pair("cubic spherical Hessian",
                 max(abs(row[2]-target) for row in rows), 0.,
                 min(abs(row[3]-target) for row in rows),
                 "replace the sphere by its tangent plane")
        else:
            pair("cubic axial saddle",
                 max(abs(row[2]-target) for row in rows), 0.,
                 min(abs(abs(row[2])-target) for row in rows),
                 "discard the Hessian determinant sign")


def check_circle_forcing():
    # M=1. Differentiate the Runge-Lenz vector directly under a force
    # obtained by finite differences of the Cartesian potential.
    a = 2.36

    def potential(x):
        r = hypot(*x)
        return r*r*exp(-.3*r)*xyz(unit(x))

    def force_component(x, i):
        return -derivative(lambda t: potential(x[:i] + (t,) + x[i+1:]), x[i])

    observed, altered = [], []
    for j in range(96):
        phase = (j+.4)*2*pi/96
        x = lin(a*cos(phase), U, a*sin(phase), W)
        v = lin(-sin(phase)/sqrt(a), U, cos(phase)/sqrt(a), W)
        force = tuple(force_component(x, i) for i in range(3))
        first = cross(force, cross(x, v))
        second = cross(v, cross(x, force))
        observed.append(lin(1., first, 1., second))
        altered.append(first)
    coefficient = 3*(4-.3*a)*a*a*exp(-.3*a)/(8*sqrt(a))
    prediction = tuple(coefficient*t for t in cross(cubic_slot(N), N))

    def error(values):
        return hypot(*(fsum(row[i] for row in values)/len(values)-prediction[i]
                       for i in range(3)))

    pair("cubic eccentricity forcing on a circle", error(observed), 0.,
         error(altered), "omit the torque term in the Runge-Lenz derivative")


if __name__ == "__main__":
    check_wire()
    check_poisson()
    check_variance()
    check_leakage()
    check_true_anomaly()
    check_annulus()
    check_cubic_wires()
    check_critical_normals()
    check_circle_forcing()
    print("Numerical pairs:", len(PASSED), "matched and", len(PASSED), "controls rejected.")
