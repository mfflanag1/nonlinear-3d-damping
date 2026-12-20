"""Floating-point diagnostics on explicit test models. No proof inputs."""

import cmath
import math

from math import cos, exp, fsum, pi, sin, sqrt


def require(good, message):
    if not good:
        raise ArithmeticError(message)


def gauss(n):
    """Gauss-Legendre integration on [-1,1], n even."""
    def value(x):
        a, b = 1., x
        for k in range(2, n+1):
            a, b = b, ((2*k-1)*x*b - (k-1)*a) / k
        return b, n * (a-x*b) / (1-x*x)
    result = []
    for i in range(n//2):
        x = cos(pi * (i+0.75) / (n+0.5))
        for _ in range(12):
            p, dp = value(x)
            x -= p / dp
        p, dp = value(x)
        w = 2 / ((1-x*x)*dp*dp)
        result.extend([(-x, w), (x, w)])
    require(abs(fsum(w for _, w in result)-2) < 1e-13, "quadrature weights")
    return sorted(result)


def bump(n):
    samples = [(x, w*exp(-1/(1-x*x))) for x, w in gauss(n)]
    mass = fsum(w for _, w in samples)
    return [(x, w/mass) for x, w in samples]


def phases(n):
    return [2*pi*i/n for i in range(n)]


# Uniform orbital derivative check. The central model has
# U(r) = const + (r^2 + c r^4)/2 on the whole tested range.
C = -1/12


def vector_field(state):
    x, y, vx, vy, dx, dy, dvx, dvy = state
    k = 1 + 2*C*(x*x+y*y)
    dk = 4*C*(x*dx+y*dy)
    return (vx, vy, -k*x, -k*y, dvx, dvy, -k*dx-dk*x, -k*dy-dk*y)


def rk4(state, time, steps):
    h = time / steps
    def step(k, a):
        return tuple(y + h*a*z for y, z in zip(state, k))
    for _ in range(steps):
        k1 = vector_field(state)
        k2 = vector_field(step(k1, .5))
        k3 = vector_field(step(k2, .5))
        k4 = vector_field(step(k3, 1))
        state = tuple(y + (h/6)*(a+2*b+2*c+d)
                      for y, a, b, c, d in zip(state, k1, k2, k3, k4))
    return state


def period_return(u, v, periods, s):
    # Scale both squared turns by (1+s). Propagate the return map
    # with the same number of radial periods, before fixing flight time.
    u, v = u*(1+s), v*(1+s)
    c0 = sqrt(1+C*(u+v))
    radius, speed = sqrt(v), sqrt(u)*c0
    radial_time = advance = 0.
    for j in range(128):
        y = u+(v-u)*sin(pi*(j+.5)/256)**2
        cy = sqrt(1+C*(u+v+y))
        radial_time += pi/(128*cy)
        advance -= pi*C/(128*cy*c0*(cy+c0))
    turn = periods*(pi + radius*speed*advance)
    point = (radius*cos(turn), radius*sin(turn),
             -speed*sin(turn), speed*cos(turn))
    return periods*radial_time, point


def return_test():
    errs, tangent_errors, wrong_clock, wrong_sign = [], [], [], []
    for u, v in ((.21, .95), (1e-12, .91), (.72-1e-8, .72), (3e-8, 1e-7)):
        x = sqrt(v)
        vy = sqrt(u*(1+C*(u+v)))
        dvy = .5*vy*(1+C*(u+v)/(1+C*(u+v)))
        launch = (x, 0., 0., vy, .5*x, 0., 0., dvy)
        for n in (1, 3, 7):
            time, base = period_return(u, v, n, 0.)
            dh = 2e-5
            t1, p1 = period_return(u, v, n, dh)
            t0, p0 = period_return(u, v, n, -dh)
            naive = [(a-b)/(2*dh) for a, b in zip(p1, p0)]
            derivative = vector_field((*base, 0., 0., 0., 0.))[:4]
            tangent = [y-z*(t1-t0)/(2*dh) for y, z in zip(naive, derivative)]
            actual = rk4(launch, time, 512*n)
            def error(first, second):
                return max(abs(a-b) for a, b in zip(first, second)) / x
            errs.append(error(actual[:4], base))
            tangent_errors.append(error(actual[4:], tangent))
            wrong_clock.append(error(actual[4:], naive))
            wrong_sign.append(error(actual[:4], [-a for a in base]))
    require(max(errs) < 5e-9 and max(tangent_errors) < 5e-7,
            "central return or fixed-time tangent map")
    require(max(wrong_clock) > .5 and min(wrong_sign) > 1.3,
            "dropped period derivative or radial half-turn")
    print(f"Central model 12 Cartesian RK4 returns, point {max(errs):.2e},"
          f" tangent {max(tangent_errors):.2e}"
          " | dropping period derivative or half-turn rejected")


def anomalous_moment(e):
    # Two independent integrations of <r cos(mean anomaly)> at a=1.
    values = []
    for mean in phases(144):
        ecc = mean
        for _ in range(8):
            ecc -= (ecc-e*sin(ecc)-mean) / (1-e*cos(ecc))
        values.append((1-e*cos(ecc))*cmath.exp(-1j*mean))
    mean_result = sum(values)/len(values)
    ecc_result = fsum((1-e*cos(z))**2*cos(z-e*sin(z))
                      for z in phases(160))/160
    require(abs(mean_result-ecc_result) < 2e-14, "eccentric Jacobian")
    require(-e*(1+e)/2 < ecc_result < -e*(1-e)/2, "radial sign")
    wrong = fsum((1-e*cos(z))*cos(z-e*sin(z)) for z in phases(160))/160
    require(abs(wrong-ecc_result) > .05, "missing mean-anomaly Jacobian")
    return mean_result


def sectoral_pair(d):
    # Integrate over all orbital planes and all directions in each plane.
    # The two traces distinguish a rotating wave from a standing pattern.
    good, mixed = 0j, 0j
    angles = phases(2*d+3)
    for z, w in gauss(20):
        for phi in angles:
            az = cmath.exp(1j*phi)
            normal = (sqrt(1-z*z)*az)**d
            for alpha in angles:
                point = (az*(z*cos(alpha) + 1j*sin(alpha)))**d
                weight = w/(2*len(angles)**2)
                good += weight*normal*point.conjugate()
                mixed += weight*normal*point
    pd = (-1)**(d//2) * math.comb(d, d//2) / (2**d)
    mean_square = 4**d / ((2*d+1)*math.comb(2*d, d))
    require(abs(good-pd*mean_square) < 3e-14 and abs(mixed) < 3e-14,
            "tilted orbital-plane average")
    require(abs(good-mean_square) > .05, "missing angular projection")
    return good, mixed


def beats():
    radial = sum(w*anomalous_moment(.25 + .09*x) for x, w in bump(24))
    split = 1/32
    period = 2*pi/split
    time = 5*period
    nodes = bump(60)
    def mode(omega, t, h):
        return radial * sum(w * (omega+h*x)**(-2/3)
                            * cmath.exp(1j*(omega+h*x)*t) for x, w in nodes)
    def signal(t, h):
        return mode(1., t, h) + mode(1.+split, t, h)
    h = time**-2
    peaks = [j*period for j in range(6)]
    troughs = [(j+.5)*period for j in range(5)]
    for d in (2, 6, 12):
        good, mixed = sectoral_pair(d)
        def size(amplitude):
            return abs(good*amplitude + (mixed*amplitude).conjugate())/2
        first = size(signal(0., h))
        high = min(size(signal(t, h))/first for t in peaks)
        low = max(size(signal(t, h))/first for t in troughs)
        require(high > .999 and low < .02, "narrow packet separation")
        single = [size(mode(1., t, h)) / first for t in peaks+troughs]
        wide = size(signal(time, split/2))/first
        require(max(single)-min(single) < .001, "single rotor passed beat test")
        require(wide < .05, "broad frequency packet stayed coherent")
    print(f"Kepler moments {radial.real:.6f}, 3 sectoral pairs over 5 periods,"
          f" min peak {high:.6f}, max trough {low:.6f}"
          f" | wide final peak {wide:.6f}, single rotor and missing Jacobians rejected")


def screen_test():
    # Direct Newton integration at x=(r,0,0), using x as the polar axis
    # of the source directions and a smooth annular source in radius.
    annulus = [(1.1+.1*x, w) for x, w in bump(20)]
    mu = gauss(48)
    radii = [.56*cos(t) for t in phases(40)]
    samples = []
    for d in (2, 6, 10, 14):
        angles = phases(2*d+3)
        trace = [(x, w*fsum(((x+1j*sqrt(1-x*x)*cos(t))**d).real
                            for t in angles)/(2*len(angles))) for x, w in mu]
        val = fsum(w*weight/sqrt(r*r+b*b-2*r*b*x)
                   for r in radii for b, w in annulus for x, weight in trace)
        val /= len(radii)
        expect = (fsum(w*b**(-d-1) for b, w in annulus)
                  * .56**d * math.comb(d, d//2) / (2**d * (2*d+1)))
        require(abs(val-expect) < 3e-14 and val > 0,
                "Newton potential on radial test orbit")
        samples.append(val)
    ratio = samples[-1]/samples[0]
    require(ratio < 1e-4, "degree-independent radial lower bound")
    print(f"Smooth exterior shell 4 Newton radial means, d14/d2={ratio:.3e}"
          " | uniform interior size rejected")


def radial_test():
    # At fixed radial direction e=(3,0,4)/5 let
    # n=(4 cos(a)/5,sin(a),-3 cos(a)/5) and W(e)=e_1^2-e_2^2.
    # Integrate the actual weak Y-derivative on a smooth annulus,
    # and compare with the circle derivative of the averaged response.
    # With k=|Y| the test is bump(k-2) * sin(a)*cos(a)^2.
    values, predicted, constant, wrong = [], [], [], []
    for u, weight in gauss(128):
        k = 2+u
        beta = exp(-1/(1-u*u))
        dbeta = -2*u*beta/(1-u*u)**2
        for a in phases(40):
            s, c = sin(a), cos(a)
            h = -.5*((.8*c)**2-s*s)
            dh = 1.64*c*s
            test = s*c*c
            test_prime = c**3-2*c*s*s
            # e x grad W(e)=(0,.96,0).
            w = .96*weight/40
            radial = w*k*dbeta*s*test
            tangent = w*beta*c*test_prime
            values.append((h-.36)*(radial+tangent))
            predicted.append(-w*dh*c*test*beta)
            constant.append(radial+tangent)
            wrong.append((h-.36)*tangent)
    weak = fsum(values)
    require(abs(weak-fsum(predicted)) < 1e-11 and abs(weak) > .02,
            "weak torque and angular derivative disagree")
    require(abs(fsum(constant)) < 1e-11 and abs(fsum(wrong)-weak) > 1e-3,
            "constant response or omitted radial component undetected")
    print(f"Interior quadrupole weak plane torque {weak:.6f}"
          " | constant response vanishes, missing radial derivative rejected")


def polar_row(length, u, r):
    # Only the central row of the commutator is tested. This experiment
    # cannot replace the variational lower bound or the cutoff argument.
    def q(j):
        return sqrt(((j+1)**2-u*u)/((2*j+1)*(2*j+3)))
    def b(j):
        return (j/length)**r
    def z(f, j):
        return q(j)*f(j+1) + q(j-1)*f(j-1)
    def a(f, j):
        return q(j)*b(j)*f(j+1) - q(j-1)*b(j-1)*f(j-1)
    numerator = denominator = 0.
    for s, w in gauss(24):
        def g(j):
            return exp(-1/(1-s*s))*(j/length)**(1-r/2)
        row = a(lambda j: z(g, j), length) - z(lambda j: a(g, j), length)
        numerator += w*g(length)*row
        denominator += w*g(length)**2
    return length**3*numerator/denominator


def jacobi_test():
    values = []
    for r in (4, 5, 6):
        a, b, c = [polar_row(n, 2, r) for n in (240, 480, 960)]
        value = (8*c-6*b+a)/3
        require(abs(value-(4-(r-1)**2/4)) < 1e-4, "polar row coefficient")
        values.append(value)
    require(values[0] > 0 and abs(values[1]) < 1e-4 and values[2] < 0,
            "fixed longitude remained strictly positive")
    print("Smooth-label Jacobi row u=2, r=4,5,6 "
          + " ".join(f"{x:+.4e}" for x in values)
          + " | strict positivity across the threshold rejected")


if __name__ == "__main__":
    return_test()
    beats()
    screen_test()
    radial_test()
    jacobi_test()
