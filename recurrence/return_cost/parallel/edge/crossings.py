"""Independent tests on elementary prescribed fields, not VP solutions."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def crossing_geometry(p, a, d, theta):
    # Uniform static ball of mass and radius one. The interior squared radii
    # are a^2 cos^2(t-theta)+d^2 sin^2(t-theta) for the stellar orbit and
    # p^2 cos^2(t)+(3-p^2) sin^2(t) on the parabolic arc.
    delta = (a*a-d*d)/2
    gap = (3-a*a-d*d)/2
    x = delta*np.cos(2*theta)+1.5-p*p
    y = delta*np.sin(2*theta)
    return np.hypot(x, y) - gap, np.arctan2(y, x)/2


def free_impulse(p, a, d, theta):
    level, t0 = crossing_geometry(p, a, d, theta)
    if level <= 0:
        return 0.
    dt = .5*np.arccos(1/(1+2*level/(3-a*a-d*d)))
    def inverse(t):
        return 1 / np.hypot(p*np.cos(t), np.sqrt(3-p*p)*np.sin(t))
    return .5*(inverse(t0-dt)-inverse(t0+dt))


def impulse_checks():
    p, a, d = .23, .24, .04
    theta = brentq(lambda t: crossing_geometry(p, a, d, t)[0], 0., .8)
    offsets = np.array([1.e-4, 1.e-6, 1.e-8])
    tangent = np.array([free_impulse(p, a, d, theta-x) for x in offsets])
    assert np.allclose(tangent / np.sqrt(offsets), tangent[-1] / 1.e-4, rtol=.002)
    assert free_impulse(p, a, d, theta+1.e-4) == 0
    print("tangent work / sqrt(distance)", tangent / np.sqrt(offsets))
    turns = np.array([1.e-2, 1.e-3, 1.e-4])
    center = np.array([free_impulse(0., .65, x, np.pi/2-x) for x in turns])
    assert np.allclose(turns*center, turns[-1]*center[-1], rtol=.002)
    assert abs(free_impulse(0., .65, .01, np.pi/2)) < 1.e-10
    print("diameter work x pericenter", turns*center)


def section_map(s, h):
    # The exterior is Kepler. An oscillating uniform core and compensating
    # positive surface mass at radius one give this interior oscillator.
    def rhs(t, y):
        return [y[1], -(.55+.31*np.cos(2*t))*y[0]]
    def exit_at_opposite_side(t, y):
        return y[0]+1
    exit_at_opposite_side.terminal = True
    sol = solve_ivp(rhs, (s, s+3), (1., -np.sqrt(2*(1+h))), method="DOP853",
                    events=exit_at_opposite_side, rtol=2.e-11, atol=1.e-13)
    assert sol.status == 1
    return np.array([sol.t[-1], .5*sol.y[1, -1]**2-1])


def flux_checks():
    times = np.arange(80) * (np.pi/80)
    roots = []
    determinants = []
    for t in times:
        e = brentq(lambda h: section_map(t, h)[1], -.27, .27)
        roots.append(e)
        u = 1.e-5
        ds = section_map(t+u, e)-section_map(t-u, e)
        dh = section_map(t, e+u)-section_map(t, e-u)
        determinants.append(np.linalg.det(np.array([ds, dh])/(2*u)))
    roots = np.array(roots)
    jac_error = max(abs(np.array(determinants)-1))
    defect = np.mean(abs(roots))
    signed = abs(np.mean(roots))
    wrong_signed = abs(np.mean(np.sqrt(2*(1+roots))-np.sqrt(2)))
    print(f"section jacobian error {jac_error:.3g}, mean mismatch {defect:.6f}")
    print(f"signed energy area {signed:.3g}, wrong speed area {wrong_signed:.6f}")
    assert jac_error < 1.e-6
    assert signed < 1.e-7 < 1.e-4 < wrong_signed < defect


if __name__ == "__main__":
    impulse_checks()
    flux_checks()
