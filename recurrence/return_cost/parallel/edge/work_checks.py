"""Numerical controls for the work and diameter identities. No proof input."""
import math
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import roots_legendre

pi = math.pi
q = .33
impact = .46
d = .03

def profile(r2):
    if r2 >= 1.:
        return 0., 0.
    e = math.exp(-1/(1-r2))
    # Smooth sign-changing profile in squared distance.
    return (r2-.2)*e, e*(1-(r2-.2)/(1-r2)**2)


def passage(h, amplitude, xi):
    # Relative pericenter at pi/2. Integrate the short encounter in units h.
    span = math.asin(h*math.sqrt((1-impact**2)/(q*q-(h*impact)**2)))
    z = np.array([impact*math.cos(span), -q*math.sin(span)/h,
                  h*impact*math.sin(span), q*math.cos(span), 0.])

    def rates(s, z):
        x, y, vx, vy, _ = z
        _, der = profile(x*x+y*y)
        factor = h*h+2*amplitude*der
        t = .5*pi+h*s
        work = 2*der*(math.sin(t)*x-xi*math.cos(t)*y)
        return vx, vy, -factor*x, -factor*y, work

    def exit_ball(s, z):
        return z[0]**2+z[1]**2-1

    exit_ball.direction = 1
    exit_ball.terminal = True
    flow = solve_ivp(rates, (-span/h, 10.), z, events=exit_ball,
                     method="DOP853", rtol=3.e-13, atol=3.e-15)
    assert flow.success and len(flow.t_events[0]) == 1
    out = flow.y[:, -1]
    delay = flow.t[-1]-span/h
    free = np.array([z[0],-z[1]])
    rotation = math.atan2(free[0]*out[1]-free[1]*out[0], free @ out[:2])
    return out[4], delay, rotation


def encounter_check():
    # The first variation of work divided by amplitude and displacement
    # tends to the transverse derivative of the line integral divided by q.
    coeff = quad(lambda s: 2*impact*profile(impact**2+s*s)[1],
                 -1., 1., epsabs=1.e-13)[0] / q
    assert coeff > 0
    for xi in (0., .47, 1.):
        errors = []
        for h in (.012, .006, .003):
            control, delay, angle = passage(h, 0., xi)
            assert abs(delay)+abs(angle) < 1.e-10
            errors.append(abs(control-coeff))
        # The line case has quadratic error. On a genuine ellipse
        # the second component of the velocity produces linear error.
        assert errors[-1] < (.12 if xi == 0 else .35)*errors[0]
        plus = np.array(passage(.006, 1.e-5, xi))
        minus = np.array(passage(.006, -1.e-5, xi))
        # The physical duration error is h times the second output.
        assert plus[0] > 0 and minus[0] > 0
        assert abs(plus[1])+abs(plus[2]) < .01
        assert np.linalg.norm(plus[1:]+minus[1:]) < 1.e-6
        print(f"xi={xi:.2f} work/(epsilon*d)={plus[0]:.5f}, limit={coeff:.5f}")
    print("Changing the amplitude sign reverses work, delay and extra rotation.")


def free_oscillator_check():
    # Integrate the complex invisible law on a velocity fiber using
    # angular moments and then on diameters at fixed q.
    directions = np.vstack([np.eye(3), -np.eye(3)])
    nodes, weights = roots_legendre(96)
    a = np.array([1.,-.5j,0.])

    def hidden(x, v, drop=False):
        value, der = profile(2*(x @ x + v @ v))
        Z = x+1j*v
        # argument of profile is 4E
        correction = -.5j*(Z @ np.cross(np.cross(x,v),a))*4*der
        return (Z @ a)*value + (0 if drop else correction)

    x = np.array([.3,.1,.15])
    density, raw = 0., 0.
    rmax = math.sqrt(.5 - x @ x)
    for w, u in zip(weights, nodes):
        r = rmax*(u+1)/2
        density += w*r*r*np.mean([hidden(x,r*n) for n in directions])
        raw += w*r*r*np.mean([hidden(x,r*n,True) for n in directions])
    assert abs(density) < 1.e-10 and abs(raw) > 1.e-5, (density, raw)
    values = []
    for n in directions:
        for t in np.arange(24)*pi/12:
            values.append((n[0]+.5j*n[1])*np.exp(-1j*t)*
                          hidden(q*math.cos(t)*n,q*math.sin(t)*n).real)
    predicted = 1.25*q*profile(2*q*q)[0]/6
    assert abs(np.mean(values)-predicted) < 1.e-12 and abs(predicted) > 1.e-5
    print("The free dipole has nonzero phase projection and zero density only with the angular correction.")


if __name__ == "__main__":
    encounter_check()
    free_oscillator_check()
