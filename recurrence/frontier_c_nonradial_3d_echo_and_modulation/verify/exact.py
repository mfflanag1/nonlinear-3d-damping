"""Rational spot checks of the analytic identities. No proof inputs."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def shell():
    # U(r)=r^2/2-r^4/20, s^2=2(E-U). Differentiate g=r^3 s^3
    # twice with s stored as a positive rational at the tested point.
    count = 0
    for r, s in product((Q(i, 8) for i in range(1, 9)), (Q(1, 5), Q(3, 4), Q(5, 4))):
        u1 = r - r**3 / 5
        u2 = 1 - 3*r**2 / 5
        rho4pi = u2 + 2*u1/r
        ds = -u1/s
        dds = -(u2+ds**2)/s
        a, da = r**2*s, 2*r*s+r**2*ds
        g = r**3*s**3
        dg = 3*r**2*s**3+3*r**3*s**2*ds
        ddg = 6*r*s**3 + 18*r**2*s**2*ds + r**3*(6*s*ds**2+3*s**2*dds)
        coefficient = (dg*da-ddg*a)/(a*a*g)
        require(coefficient == 3*(u1/r+rho4pi)/(r**2*s**3), "shell identity")
        require(coefficient != 3*rho4pi/(r**2*s**3), "missing curvature control")
        require(0 < rho4pi/(rho4pi+u1/r) < 1, "strict radial factor")
        count += 1
    print("shell quotient", count, "identities   missing curvature rejected")


def moment(i, j, k):
    # E[x^(2i)y^(2j)z^(2k)] for probability area on S^2.
    def odd_prod(n):
        t = 1
        for l in range(1, n + 1):
            t *= 2*l-1
        return t
    return Q(odd_prod(i)*odd_prod(j)*odd_prod(k), odd_prod(i+j+k+1))


def plane():
    # D_z(x^2-y^2)=-4xy. Obtain the same moment by independent
    # longitude and latitude integration. A zonal matrix nn^T-I/3
    # has norm^2=2/3, whereas Q has norm^2=2.
    integral = 16 * moment(1, 1, 0)
    latitude = sum(Q((-1)**j*comb(2, j), 2*j+1) for j in range(3))
    require(integral == 2*latitude == Q(16, 15), "spin pairing")
    require(integral != 0 and integral != 4*latitude, "no spin and lost longitude average")
    maximum = Q(0)
    count = 0
    for i, j in product(range(-4, 5), repeat=2):
        r = i*i+j*j
        x, y, z = Q(2*i, 1+r), Q(2*j, 1+r), Q(1-r, 1+r)
        require(x*x+y*y+z*z == 1, "tilt")
        q = (x*x-y*y)**2/(2*Q(2, 3))
        require(0 <= q <= Q(3, 4), "tilted quadrupole")
        maximum = max(maximum, q)
        count += 1
    require(maximum == Q(3, 4) and maximum < 1, "zonal fit control")
    print("plane torque", integral, "  no spin and lost longitude rejected")
    print("zonal fits", count, "  maximum squared correlation", maximum, "  perfect fit rejected")


def quadrupole():
    # Project z^2 (x^2-y^2) off the degree-two constituent.
    a, b, c = [2*(moment(2, 0, k)-moment(1, 1, k)) for k in range(3)]
    slope = b/a
    gram = c-b*b/a
    require(slope == Q(1, 7) and gram > 0, "degree-four remainder")
    require(b-slope*a == 0 and c-slope*b == gram, "mode test")
    require(b-Q(1, 3)*a != 0, "wrong trace subtraction")
    require(-16*(b-slope*a) == 0 and -16*gram != 0, "rigid rotation control")
    print("second variation   trace subtraction", slope, "  residual norm squared", gram)
    print("wrong trace rejected   uniform spin has zero fourth-degree pairing")
    # Tail force, product and summed block powers of delta.
    interpolation = Q(7, 12)
    require(interpolation + (1-interpolation)*Q(3, 5) == Q(5, 6), "density interpolation")
    field = 2*interpolation+Q(6, 5)*(1-interpolation)
    require(field-1 == Q(2, 3), "exterior force")
    block = lambda a: 2*(field-1)-4*a
    require(block(Q(1, 5)) == Q(8, 15) and block(Q(1, 3)) == 0, "excess block length")
    print("tail force exponent", field, "  accumulated error exponent", block(Q(1, 5)),
          "  block length power 1/3 loses strict saving")


def mixed():
    tests = failed = 0
    for r, j, xi, de, dj in product((Q(1, 2), Q(4, 5), Q(1)),
                                    (-3, 0, 2), (-2, 0, 3), (-1, 0, 1), (-2, 0, 1)):
        if not (j or xi) or not (de or dj):
            continue
        J, E = Q(2, 7), Q(3, 2)
        U = r**2/2-r**4/20
        w2 = 2*(E-U)-J**2/r**2
        require(w2 > 0, "interior sample")
        a = xi-j*J/r**2
        da = -j*dj/r**2
        direct = r**2*(da*w2-a*(de-J*dj/r**2))
        reference = (j*J-xi*r**2)*de + (xi*J-2*j*(E-U))*dj
        require(direct == reference, "mixed derivative")
        if j*dj:
            require(direct != -r**2*a*(de-J*dj/r**2), "frozen numerator control")
            failed += 1
        tests += 1
    print("mixed derivative", tests, "  frozen numerator rejected", failed)


def budgets():
    # Each exponent is affine on a piece. Evaluate both endpoints.
    u = Q(1, 200)
    sigma = 3*u/2
    def powers(e, extra, cut, top):
        low = [u/2-sigma+v/4+extra+t for v in (0, cut)
               for t in (0, sigma+e-u-v/2, sigma+e-2*u)]
        high = [t for v in (cut, top) for t in
                (u-v/2, sigma+e-u-v/2, u/2-sigma-v/4+extra,
                 -Q(1, 2)+u/2+sigma+e+v/4, -Q(7, 2)+u/2+v/4)]
        return max(low+high)
    for e, extra in ((u/10, 0), (0, u/10), (u/10, u/10)):
        require(powers(e, extra, 3*u, Q(5, 4)) < 0, "phase exponent")
        require(powers(e, extra, 2*u, Q(5, 4)) >= 0, "early split control")
        require(powers(e, extra, 3*u, 2) >= 0, "late cutoff control")
    # Worst margins at the upper endpoint u=1/200.
    def unprepared(t, alpha):
        return (u/10-Q(5,2)+2/t, 1-t*(alpha+Q(5,6)+sigma))
    periods = [(Q(4,5)+u/64, Q(2,5)), (Q(2,3), Q(3,5))]
    margin = min(min(unprepared(*row)) for row in periods)
    require(margin > 0, "unprepared margins")
    require(min(unprepared(Q(5,6), Q(2,5))) < 0, "unprepared horizon control")
    require(min(unprepared(Q(4,5), Q(3,5))) < 0, "unprepared rate control")
    require(Q(1,3)+sigma+Q(3,5) < 1 and Q(5,6)+sigma+2 < 3, "long rates")
    require(Q(5,6)+sigma+Q(9,4) > 3, "cubic rate control")
    print("three phase budgets   early split and late cutoff rejected")
    print("unprepared margins   minimum", margin, "  horizon and rate controls rejected")
    print("long rates 3/5 and 2   cubic rate 9/4 rejected by this budget")


if __name__ == "__main__":
    shell()
    plane()
    quadrupole()
    mixed()
    budgets()
