"""Single-threaded, standard-library floating probes. Not proof input."""
from math import pi, sqrt
from sys import argv


def shoot(p, h):
    r, y, m = h, 1 - h*h/6 + p*h**4/120, h**3/3 - p*h**5/30
    circle = None
    def derivative(r, y, m):
        return -m/r**2, r**2 * max(y, 0)**p
    steps = 0
    while y > 0:
        d = h * max(1.0, r / 2)
        a, b = derivative(r, y, m)
        c, e = derivative(r+d/2, y+d*a/2, m+d*b/2)
        f, g = derivative(r+d/2, y+d*c/2, m+d*e/2)
        j, l = derivative(r+d, y+d*f, m+d*g)
        Y, M = y + d*(a+2*c+2*f+j)/6, m + d*(b+2*e+2*g+l)/6
        if circle is None and 2*Y*(r+d) <= M:
            t = (2*r*y-m)/(2*r*y-m-2*(r+d)*Y+M)
            rc, yc, mc = r+t*d, y+t*(Y-y), m+t*(M-m)
            om = sqrt(mc/rc**3)
            circle = rc, om, yc**p/(sqrt(yc**p+om**2)+om)
        if Y <= 0:
            return r + d*y/(y-Y), M, *circle
        r, y, m = r+d, Y, M
        steps += 1
        if steps > 50000:
            raise AssertionError("unexpected unbounded integration")


def require(value, expected, tol, label):
    if abs(value/expected-1) >= tol:
        raise ValueError(label)


if __name__ == '__main__':
    R, M, *_ = shoot(1, .003)
    require(R, pi, 1.e-5, 'index-one radius')
    require(M, pi, 1.e-5, 'index-one mass')
    print('  k     radius    mass    rc/R   Om_c R^1.5    prec_c R^3.5  (5-p)R')
    for k in (1, 1.001, 1.01, 1.5, 2, 3, 3.4, 3.49, 3.499, 3.4999):
        R, M, c, om, pr = shoot(k+1.5, .002)
        print(f'{k:6.4f} {R:9.3f} {M:6.4f} {c/R:7.4f} {om*R**1.5:10.5f} {pr*R**3.5:12.5f} {R*(3.5-k):9.4f}')
    require(M, sqrt(3), .005, 'mass')
    require(c/R, .5, .005, 'circle')
    power = 1.5 if '--wrong-power' in argv else 3.5
    require(pr*R**power, 3**(9/4)/2**(5/2), .01, 'dipole constant')
