"""Independent smooth clock test and radial force fit, no stellar quadrature."""
from math import cos, exp, pi, sqrt, fsum


def packet(m, center, t, sign=1):
    # Future integral of s exp(−(s−center)^2/2) times Gaussian clock
    # average of cos((ms−(m+sign)t)x). Integrate both variables.
    step = 1/16
    normalizer = step/sqrt(2*pi)
    def clock(q):
        return normalizer*fsum(exp(-0.5*(i*step)**2)*cos(q*i*step)
                               for i in range(-144, 145))
    return step*fsum((center+i*step)*exp(-0.5*(i*step)**2)
                     *clock(m*(center+i*step)-(m+sign)*t)
                     for i in range(-144, 145) if center+i*step > t)


for m, center in ((2, 96.), (3, 64.)):
    t = m*center/(m+1)
    actual = packet(m, center, t)
    expected = center*sqrt(2*pi/(1+m*m))
    # At the altered center use the exact Gaussian characteristic
    # function to avoid aliasing high clock frequencies on the grid.
    bad = fsum((center+i/16)*exp(-0.5*((i/16)**2+
                      (m*(center+i/16)-(m-1)*t)**2))/16 for i in range(-144, 145))
    if abs(actual/expected-1) >= 1e-10 or bad >= 0.01*expected:
        raise ArithmeticError("clock center")
    print(f"PASS m={m} age={center:.0f} center={t:.0f} pairing={actual:.7f} | REJECT wrong sign")


def field(r):
    # Spherical potential integral of unit mass uniformly filling radius 1.
    return 1/r if r > 1 else (3-r*r)/2


def cross(a, count):
    # Match a ball to itself, convolving density against translated potential.
    # Replacing the spatial volume factor by a shell is the failing control.
    total = 0.
    for i in range(count):
        r = (i+.5)/count
        angular = fsum(field(sqrt(r*r+a*a-2*r*a*(2*(j+.5)/count-1)))
                       for j in range(count))/count
        total += 3*r*r*angular/count
    return total


for grid in (64, 160):
    center, shift, far = (cross(d, grid) for d in (0., .75, 3.))
    if abs(center-1.2) > 1/grid**2 or not 1.2 > shift > far or abs(far-1/3) > 1/grid**2:
        raise ArithmeticError("centered fit")
    if abs(center-1.) < 0.01:
        raise ArithmeticError("wrong shell normalization")
    print(f"PASS radial fit N={grid} cross={center:.6f},{shift:.6f},{far:.6f} | REJECT unit-shell value")
