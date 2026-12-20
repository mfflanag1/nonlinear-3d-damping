"""Independent floating checks for 20B, with deliberately altered controls.
The polynomial spin interactions and test angles here are finite examples.
No step supplies a stellar constant or an analytical hypothesis.
"""

from math import cos, fsum, pi, sin, sqrt, tau


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w - z*v, z*u - x*w, x*v - y*u


def shift(a, factor, b):
    return tuple(x + factor*y for x, y in zip(a, b, strict=True))


def unit(v):
    norm = sqrt(dot(v, v))
    return tuple(x / norm for x in v)


# Three different smooth pair energies. No fitted stellar coefficients.
quadratic, quartic = (1.1, 1.8, 2.4), (0.6, -0.7, 1.0)
pairs = ((0, 1), (1, 2), (2, 0))


def level(x):
    return sum(a*u**2/2 + b*u**4/24 for u, a, b in zip(x, quadratic, quartic, strict=True))


def polar_period(h, count=2048):
    """Period, origin derivative and control freezing the Gram determinant."""
    values, slopes, altered = [], [], []
    for i in range(count):
        phi = tau * (i + 0.5) / count
        e = tuple(sqrt(2/3)*cos(phi + k*tau/3) for k in range(3))
        A = dot(quadratic, [u**2 for u in e])
        B = dot(quartic, [u**4 for u in e])
        r2 = 4*h/(A + sqrt(A*A + (2/3)*B*h))
        D = sqrt(1 - r2 + 2*r2**1.5 * e[0]*e[1]*e[2])
        speed = sqrt(3)*(A + B*r2/6)
        values.append(1/(speed*D))
        slopes.append((1/A**2 - B/(3*A**3))/sqrt(3))
        altered.append(1/speed)
    return tuple(fsum(s)*tau/count for s in (values, slopes, altered))


def unpack(state):
    return state[:3], state[3:6], state[6:]


def invariants(state):
    normals = unpack(state)
    return tuple(dot(normals[i], normals[j]) for i, j in pairs)


def vector_field(state):
    """Nine independent spin coordinates. No projection or constraint reset."""
    v = [0.0]*9
    n = unpack(state)
    for k, (i, j) in enumerate(pairs):
        x = dot(n[i], n[j])
        weight = quadratic[k]*x + quartic[k]*x**3/6
        for l, area in enumerate(cross(n[i], n[j])):
            v[3*i+l] += weight*area
            v[3*j+l] -= weight*area
    return v


def rk4(state, dt):
    a = vector_field(state)
    b = vector_field(shift(state, dt/2, a))
    c = vector_field(shift(state, dt/2, b))
    d = vector_field(shift(state, dt, c))
    return tuple(state[i] + dt*(a[i]+2*b[i]+2*c[i]+d[i])/6 for i in range(9))


def orbit(start, duration, steps):
    state = start
    samples = [invariants(state)]
    drift = 0.0
    for _ in range(steps):
        state = rk4(state, duration/steps)
        samples.append(invariants(state))
        drift = max(drift, abs(level(samples[-1]) - level(samples[0])),
                    abs(sum(samples[-1])), *(abs(dot(u, u)-1) for u in unpack(state)))
    error = max(abs(a-b) for a, b in zip(samples[0], samples[-1], strict=True))
    changes = [max(x[k]**2 for x in samples) - min(x[k]**2 for x in samples)
               for k in range(3)]
    return error, min(changes), drift


y = 0.22
initial = (1., 0., 0., 0., 1., 0., -y, y, sqrt(1-2*y*y))
h = level(invariants(initial))
period, _, wrong_period = polar_period(h)
t0, twist, _ = polar_period(0)
step = 1e-4
richardson = (4*polar_period(step)[0] - polar_period(2*step)[0] - 3*t0)/(2*step)
assert twist > 0 and abs(twist-richardson) < 1e-6
error, change, drift = orbit(initial, period, 1024)
wrong_error, _, _ = orbit(initial, wrong_period, 1024)
assert error < 1e-9 and drift < 1e-10 and change > 0.02
assert wrong_error > 0.02
print(f"PASS spin   T={period:.8f}  T'(0)={twist:.8f}  min swing={change:.6f}")
print(f"PASS return RK4 error < 1e-9  frozen Gram error={wrong_error:.6f}")

# Differentiate the bare Newton kernel by averaging in physical azimuths.
# Compare to a Legendre expansion, using its differential equation at zero.
ratio = 0.1
grid = [(cos(tau*i/48), sin(tau*i/48)) for i in range(48)]
second, fourth = [], []
for c, s in grid:
    for u, v in grid:
        base = 1 + ratio**2 - 2*ratio*c*u
        second.append(3*(ratio*s*v)**2/base**2.5)
        fourth.append(105*(ratio*s*v)**4/base**4.5)
d2, d4 = fsum(second)/len(second), fsum(fourth)/len(fourth)
l2 = l4 = 0.0
P0 = 1.0
for degree in range(2, 26, 2):
    P0 *= -(degree-1)/degree
    eigen = degree*(degree+1)
    coefficient = ratio**degree * P0**3
    l2 -= eigen*coefficient
    l4 += eigen*(eigen-6)*coefficient
assert max(abs(l2-d2), abs(l4-d4)) < 1e-13 and 0 < d4 < d2
assert abs(d2 - 0.75*ratio**2) > 1e-6  # degree two alone misses the full response
print(f"PASS kernel d4/d2={d4/d2:.7f}  degree-two-only d2 error={abs(d2 - 0.75*ratio**2):.7f}")

# Quadrature of the great-circle mean on tilted planes. No use of its
# closed formula inside funk(). Projected axes are reconstructed each time.
def funk(Y):
    n = unit(Y)
    base = (0., 0., 1.) if abs(n[2]) < 0.8 else (1., 0., 0.)
    p = unit(cross(n, base))
    q = cross(n, p)
    return fsum((p[2]*c + q[2]*s)**2 - 1/3 for c, s in grid)/len(grid)


def gauss_nodes(count):
    """Roots by Newton iteration and weights normalized to mass one."""
    for j in range(count):
        x = cos(pi*(j+0.75)/(count+0.5))
        for _ in range(12):
            a, b = 1., x
            for k in range(2, count+1):
                a, b = b, ((2*k-1)*x*b - (k-1)*a)/k
            slope = count*(a-x*b)/(1-x*x)
            if abs(b) < 2e-15:
                break
            x -= b/slope
        assert abs(b) < 2e-14
        yield x, 1/((1-x*x)*slope**2)


eps = 2e-5
terms, errors, wrong_sign = [], [], []
for mu, weight in gauss_nodes(8):
    radial = sqrt(1-mu*mu)
    n = (radial, 0., mu)
    for c, s in grid:
        e = (mu*c, s, -radial*c)
        torque = cross(e, (0., 0., 2*e[2]))
        test = (funk(shift(n, eps, torque))-funk(shift(n, -eps, torque)))/(2*eps)
        theory = -2*e[2]*mu**2*cross(e, n)[2]
        terms.append(weight*test**2/len(grid))
        errors.append(abs(test-theory))
        wrong_sign.append(abs(test+theory))
assert max(errors) < 2e-9 and max(wrong_sign) > 0.2
mean_square = fsum(terms)
assert abs(mean_square-4/315) < 1e-10
print(f"PASS layer  mean square={mean_square:.9f}  reversed sign error={max(wrong_sign):.6f}")

# Skew integration in a single periodic fast variable with invariant p, Psi.
def V(x):
    return sin(2*x)+0.3*cos(3*x)


def Vd(x):
    return 0.4*cos(2*x) - 0.1*sin(x)


def derivative(f, x):
    return (f(x + eps) - f(x - eps))/(2*eps)


left, right, missing = [], [], []
for i in range(256):
    t = tau*i/256
    p, psi = 1.4, -0.7
    d = cos(t) + sin(2*t)
    g = d + p*(psi - V(t))
    left.append(g*derivative(lambda s: V(s)+Vd(s), t))
    right.append((g + p*(V(t)+Vd(t)))*derivative(V, t) + d*derivative(Vd, t))
    missing.append(g*derivative(V, t) + d*derivative(Vd, t))
lhs, rhs, bad = (fsum(row)/256 for row in (left, right, missing))
assert abs(lhs - rhs) < 1e-9 and abs(lhs-bad) > 0.1
print(f"PASS skew   pairing={lhs:.6f}  omitted polarization error={abs(lhs-bad):.6f}")
# Frozen first-shell precession. Symmetric differencing in time probes the
# second variation of the squared projected quadrupole, including both legs.
def projected_norm_squared(t, rigid):
    z = 0j
    total = 0.0
    for mu, weight in gauss_nodes(12):
        angle = 4*t*(1 if rigid else mu)
        mass = weight * (1-mu*mu)**2
        total += mass
        z += mass*complex(cos(angle), sin(angle))
    return abs(z / total)**2


def curvature(step, rigid):
    return (projected_norm_squared(step, rigid) + projected_norm_squared(-step, rigid)
            - 2 * projected_norm_squared(0., rigid))/step**2


bend = curvature(0.0002, False)
spin = curvature(0.0002, True)
assert abs(bend + 32/7) < 1e-6 and abs(spin) < 1e-6
print(f"PASS shape  curvature={bend:.5f}  rigid control has zero curvature")

# Integrate the double-visit envelope in physical time at several scales.
from math import fsum as add_terms
for bits in (2, 6, 9):
    r = 2.**(-bits)
    size = 65536
    area = add_terms(min(1., (r*size/(index + .5))**3) for index in range(size))/(size*r)
    faulty = add_terms(min(1., r*size/(index + .5)) for index in range(size))/(size*r)
    assert abs(area - (3-r*r)/2) < 1.e-5 and faulty > 2
print("PASS visits  quadrature error < 1e-5  one velocity dimension fails")
