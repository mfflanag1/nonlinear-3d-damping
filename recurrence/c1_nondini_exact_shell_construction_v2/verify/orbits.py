"""Low-cost, deterministic Kepler diagnostics. Floating outputs are never proof inputs."""
from math import acos, cos, fsum, log, pi, sin, sqrt
import sys

fault = sys.argv[1:] or ['ok']
if len(fault) != 1 or fault[0] not in {'ok', 'anomaly', 'measure', 'frequency', 'radius', 'turn'}:
    raise ValueError('unknown orbit switch')
fault = fault[0]


def quadrature(f, n=512):
    return pi/(3*n)*(f(0)+f(pi)+fsum((2 if i % 2 == 0 else 4)*f(i*pi/n)
                                     for i in range(1, n)))


def crossing(a, ecc, m):
    def primitive(theta):
        r = a*(1-ecc*cos(theta))
        psi = theta if fault == 'anomaly' else theta-ecc*sin(theta)
        weight = 1 if fault == 'measure' else r/a
        return (r**3/3+r)*cos(m*psi)*weight/pi

    def indicator(theta):
        r = a*(1-ecc*cos(theta))
        psi = theta-ecc*sin(theta)
        return -(r*r+1)*sin(m*psi)*a*ecc*sin(theta)/(pi*m)
    return quadrature(primitive), quadrature(indicator)


for order in (1, 2, 4, 7):
    v, b = crossing(1.0, sqrt(0.75), order)
    if abs(v-b) > 2e-11:
        raise ValueError('crossing normalization')

# Use an integral over the secondary anomaly, without clipping either crossing.
k, momentum = 4, 0.5
rho = (k/(k-1))**(-2/3)
ecc1 = sqrt(1-momentum**2)
inner = 1-ecc1


def overlap(h):
    B = inner+h
    e = 1-B/rho

    def value(t):
        r = rho*(1-e*cos(t))
        theta = acos((1-r)/ecc1)
        phi1, phi2 = theta-ecc1*sin(theta), t-e*sin(t)
        weight = r if fault == 'radius' else r**2
        return (sin(k*phi1)*sin((k if fault == 'frequency' else k-1)*phi2)
                *rho*e*sin(t)/weight)
    return quadrature(value, 1536)


def curvature(h):
    return (overlap(3*h)-2*overlap(2*h)+overlap(h))/(h*h)


# D(0,0) from the two square-root angle expansions at the aligned turns.
factor1 = k*inner*sqrt(2/ecc1)
factor2 = (k-1)*(inner/rho)*sqrt(2/(rho-inner))
expected = (-1 if fault == 'turn' else 1)*factor1*factor2/(4*inner**2)
h = 0.00004
secant = (curvature(4*h)-curvature(h))/log(4)
if abs(secant/expected-1) > 0.05:
    raise ValueError('two turn logarithm')
print('PASS orbits: primitive vs crossing, two-turn coefficient ratio %.5f' % (secant/expected))
