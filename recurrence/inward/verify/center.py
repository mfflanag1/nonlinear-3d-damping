"""Inverse isotropic compensation, mass neutrality, and moving-frame transport.

This uses a polynomial anisotropic invariant b in the interior, a C^12
compact test potential, and an elementary primitive for the uncorrected
density. Differentiate the density residual in potential coordinates,
then recover the density separately by direct integration in speed.
"""
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.special import roots_legendre, beta
from scipy.optimize import brentq

pi = np.pi
g, weights = roots_legendre(54)
nodes, weights = (g+1)/2, weights/2
# Polynomial in s, extended by zero at s=1. On the test domain the
# compact radial law b=(4-H)^4_+ (1+0.03*ell) is evaluated below cutoff.
u = 2.e-4 * Poly([0., 0., 1.]) * Poly([1., -1.])**13
up, upp = u.deriv(), u.deriv(2)
D = (6*up+4*Poly([0,1])*upp)/(4*pi)


def B(s, y):
    # angular average of 1+.03 ell equals 1+.02*s*|v|^2
    h = 4.-y
    return 4*pi*np.sqrt(2)*h**5.5*(beta(1.5, 5.)+.04*s*h*beta(2.5, 5.))


# Use Chebyshev interpolation to differentiate J in y. Its values are
# built from a separate scalar solve of the nonlinear coordinate change.
def residual(y):
    def one(a):
        s = brentq(lambda z: .5*z+u(z)-a, 0., 1., xtol=1.e-15)
        return B(s, s/2) + D(s) - B(s, .5*s + u(s))
    return np.array([one(a) for a in y])


def correction(q, Jpp):
    upper = .5-q
    return (2*np.sqrt(upper)/(np.sqrt(8)*pi**2)
            * (Jpp(q[:, None]+upper[:, None]*nodes**2) @ weights))


def direct(s, Jpp):
    y = .5*s+u(s)
    vmax = np.sqrt(1.-2*y)
    v = vmax*nodes
    return 4*pi*vmax*np.sum(weights*v*v*correction(y+v*v/2, Jpp))


def phase(x, v):
    r = x@x
    a = 4.-.5*(r+v@v)-u(r)
    L = np.cross(x, v)
    return a**4 * (1.+.03*(L@L))


def frame(t):
    return np.array([.108*np.cos(t),.077*np.sin(t),0.]), np.array(
        [-.108*np.sin(t),.077*np.cos(t),0.])


def transported(t, x, v, speedfactor):
    c, w = frame(t)
    return phase(x-c, v-speedfactor*w)


def main():
    Jpp = np.polynomial.Chebyshev.interpolate(
        residual, 34, domain=(0., .5)).deriv(2)
    s = np.array([0.,.014,.045,.075,.097,.14,.19,.25,.36,.43,.66])
    change = B(s, .5*s+u(s))-B(s,.5*s)
    c = np.array([direct(z, Jpp) for z in s])
    error = max(abs(change+c-D(s)))
    wrong = max(abs(change+.5*c-D(s)))
    mass = 4*pi*np.dot(weights, nodes**2*D(nodes**2))
    print(f"max compensated density error {error:.2e}, halve inverse {wrong:.2e}")
    print(f"net perturbing mass {mass:.2e}, peak sampled D {max(abs(D(s))):.2e}")
    assert error < 2.e-9 and wrong > 5.e-5 and abs(mass) < 1.e-11
    # material derivative uses simultaneous advances of x,v and t
    worst = [0.,0.]
    for t in np.linspace(0.,2*pi,21):
        x = np.array([.15,-.12,.16])
        v = np.array([.18,.22,-.13])
        shift = x-frame(t)[0]
        F = -x-2*up(shift@shift)*shift
        for i, fac in enumerate([1.,0.]):
            def advance(dt):
                return transported(t+dt,x+dt*v,v+dt*F,fac)
            h = 2.e-4
            drift = (advance(-2*h)-8*advance(-h)+8*advance(h)-advance(2*h))/(12*h)
            worst[i] = max(worst[i],abs(drift))
    print(f"material derivative {worst[0]:.2e}, omit velocity shift {worst[1]:.2e}")
    assert worst[0] < 5.e-8 and worst[1] > .5
    print("PASS compensated potential and moving-frame tests")


if __name__ == "__main__":
    main()
