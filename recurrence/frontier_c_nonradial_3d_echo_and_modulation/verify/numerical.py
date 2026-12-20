"""Floating-point checks for projections, phase geometry and rotations."""
from itertools import product
from math import cos, sin, sqrt, pi, fsum


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def dot(x, y):
    return fsum(a*b for a, b in zip(x, y))


def cross(x, y):
    return (x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0])


def add(x, y, t=1):
    return tuple(a+t*b for a, b in zip(x, y))


def err(x, y):
    v = add(x, y, -1)
    return sqrt(dot(v, v))


def rotate(axis, t, x):
    angle = sqrt(dot(axis, axis))*t
    if angle == 0:
        return x
    # Rodrigues formula using the two entire coefficients at zero.
    a = t*sin(angle)/angle
    b = 2*(t*sin(angle/2)/angle)**2
    w = cross(axis, x)
    return add(add(x, w, a), cross(axis, w), b)


def rotation_tests():
    # Compare the right logarithmic derivative to an independent
    # central difference in Cartesian coordinates, including J=0.
    v = (0.3, 0.4, -0.5)
    h = (0.7, 0.2, -0.6)
    n, step = 2048, 2e-6
    count = lost = 0
    for J, t in product((0., 1e-10, 1e-5, .08, .42), (1., 3., 7.)):
        L = (0., 0., J)
        f = rotate(add(L, h, step), t, v)
        g = rotate(add(L, h, -step), t, v)
        fd = tuple((a-b)/(2*step) for a, b in zip(f, g))
        rv = rotate(L, t, v)
        vals = [rotate(L, t*(i+.5)/n, h) for i in range(n)]
        integrated = tuple(fsum(col)*t/n for col in zip(*vals))
        require(err(fd, cross(integrated, rv)) < 7e-7, "rotation derivative")
        parallel = cross((0., 0., t*h[2]), rv)
        if err(fd, parallel) > .05:
            lost += 1
        count += 1
    require(lost == count, "axis frozen control")
    print("Cartesian rotation derivative", count, "  tolerance 7e-7   frozen-axis controls rejected", lost)


def frequency_tests():
    count = 0
    for r, xi, j in product((.64, .75, .88, .98), (-1.3, .5, 2.1), (-2, 1, 3)):
        U = 1-sqrt(1+.4*r*r)**(-1)
        E, J = 1.03, .31
        de, dj = -.61, .48
        w = sqrt(2*(E-U)-J**2/r**2)
        def phase(a):
            ea = E+de*sin(a)
            ja = J+dj*sin(a)
            return (xi-j*ja/r**2)/sqrt(2*(ea-U)-ja**2/r**2)
        h = 1e-5
        numerical = (phase(h)-phase(-h))/(2*h)
        prediction = ((j*J-xi*r*r)*de+(xi*J-2*j*(E-U))*dj)/(w**3*r*r)
        require(abs(numerical-prediction) < 2e-9, "line derivative")
        omitted = prediction+2*j*(E-U)*dj/(w**3*r*r)
        require(abs(numerical-omitted) > .1, "omitted angular twist control")
        count += 1
    print("frequency lines", count, "  tolerance 2e-9   omitted angular twist rejected")


def torque_tests():
    # Differentiate the pushforward pairing for the sphere flow
    # dn/dt=grad Q cross n. Use exact pointwise velocities but no
    # differentiated observable in the quadrature.
    def test(z):
        return -4*z[0]*z[1]

    def product_rule(nz, nphi):
        h = 2e-5
        even, odd = [], []
        for i in range(nz):
            z = (2*i+1)/nz-1
            r = sqrt(1-z*z)
            for j in range(nphi):
                x, y = r*cos(2*pi*j/nphi), r*sin(2*pi*j/nphi)
                n = (x, y, z)
                speed = cross((2*x, -2*y, 0.), n)
                slope = (test(add(n, speed, h))-test(add(n, speed, -h)))/(2*h)
                even.append(slope*(x*x-y*y))
                odd.append(slope*z)
        return (fsum(even)/(nphi*nz), fsum(odd)/(nphi*nz))
    a, b = product_rule(512, 32)
    c, d = product_rule(1024, 32)
    spin = (4*d-b)/3
    require(abs(spin-16/15) < 2e-10, "sphere derivative")
    require(abs(a)+abs(c) < 1e-10 and abs(spin-c) > 1, "deleted spin control")
    print(f"transported sphere observable {spin:.9f}   deleted spin rejected")


def second_variation():
    # Axial shear from Q1. Sample the transported quadrupole at positive
    # and negative times, then remove its degree-two spatial component.
    def pairing(t, shear):
        rows = []
        for i in range(256):
            z = (i + .5)/128-1
            for j in range(16):
                phi = 2*pi*(j+.5)/16
                arg = phi + 2*t*(z if shear else 1.)
                q = (1-z*z)*cos(2*phi)
                y = (z*z-1/7)*q
                rows.append((y*(1-z*z)*cos(2*arg), y*y))
        return fsum(x for x, _ in rows)/fsum(y for _, y in rows)
    def difference(h, shear):
        return (pairing(h, shear)+pairing(-h, shear)-2*pairing(0., shear))/h**2
    def slope(shear):
        return (4*difference(.003, shear)-difference(.006, shear))/3
    value, rigid = slope(True), slope(False)
    require(abs(value+16) < 1e-5 and abs(rigid) < 1e-5, "degree-four transport")
    require(abs(value-rigid) > 15, "constant speed control")
    print(f"second angular response {value:.5f}   rigid control below 1e-5")


if __name__ == "__main__":
    rotation_tests()
    frequency_tests()
    torque_tests()
    second_variation()
