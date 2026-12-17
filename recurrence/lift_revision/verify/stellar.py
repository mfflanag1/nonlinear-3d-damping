"""Check the two periods on Lane-Emden orbits with one fixed angular momentum.
Compare radial quadrature to timed Cartesian integration at two energies.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from orbits import Star

nodes, weights = roots_legendre(256)
tau = 2*np.pi


def read_oval(star, inner2, outer2, half_l):
    # The turning-point singularities in p(r) are removed by a cosine.
    a, b = np.sqrt(inner2), np.sqrt(outer2)
    V = lambda r: star.U(r)+half_l/r**2
    energy = V(a)
    assert abs(energy-V(b)) < 2.e-11 and energy < 1
    phi = (nodes+1)*np.pi/2
    r = (a+b-(b-a)*np.cos(phi))/2
    speed = np.sqrt(2*(energy-V(r)))
    area = np.pi*(b-a)/2*(weights @ (speed*np.sin(phi)))
    period = np.pi*(b-a)/2*(weights @ (np.sin(phi)/speed))
    # The endpoint is the next Cartesian pericenter event, independent
    # of the time quadrature. Integrate w dr = w^2 dt over that interval.
    T, path = star.fly(inner2, half_l, 1.25*period)
    z = path((1+nodes)*T/2)
    w = (z[0]*z[2]+z[1]*z[3])/np.hypot(z[0], z[1])
    physical = T/2*(weights @ w**2)
    return area/tau, physical, tau*T/period


for index in (1.02, 1.5, 2.35, 3.47):
    star = Star(index)
    _, _, half_l, _ = star.orbit(1.64, .90)
    first = read_oval(star, .74, 2.54, half_l)
    a2 = .60
    e2 = star.U(np.sqrt(a2))+half_l/a2
    b2 = brentq(lambda x: star.U(np.sqrt(x))+half_l/x-e2, 2.54, 10.)
    second = read_oval(star, a2, b2, half_l)
    J = first[0]
    assert second[0] > J*1.35
    for i, physical, theta in (first, second):
        exact = physical-i*theta
        tilted = physical-(i-J)*theta
        assert abs(theta-tau) < 3.e-7
        assert abs(exact) < 1.e-8 and abs(tilted-tau*J) < 1.e-8
        assert abs(tilted) > .08
        # Doubling the period passes the tilted test on the J oval only.
        if i != J:
            assert abs(physical-(i-J)*theta/2-tau*J) > .1
        print(f"k={index:.2f} i/J={i/J:.4f} tilted={tilted:.7f}"
              f" 2piJ={tau*J:.7f} untilted={exact:.2e}")
print("PASS two energy levels per star, zero tilted period rejected")
