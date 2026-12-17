"""Endpoint lift, integer ambiguity, minimizer tie and terminal degree.

The planar Hamiltonian examples isolate the geometry. The translation
loop is deliberately large and has no small-step minimization hypothesis.
"""
import numpy as np
from scipy.fft import fft, fftfreq, ifft
from scipy.optimize import brentq
from scipy.special import roots_legendre

tau, J, amp, twist, omega = 2*np.pi, .5, .125, 20., 9.
N = 1024
u = tau*np.arange(N)/N
nodes, weights = roots_legendre(64)


def integrate(f, a, b):
    return (b-a)/2 * (f((b+a)/2 + (b-a)/2*nodes) @ weights)


def derivative(f):
    return ifft(1j*fftfreq(len(f), d=1/len(f))*fft(f)).real


def terminal_primitive(q, p, sigma):
    # Parameter is the launch angle. This uses only points of the
    # final folded curve, without a time increment or generating cost.
    rr = q*q + p*p
    angular_speed = (p*derivative(q)-q*derivative(p))/rr
    density = sigma*(rr/2-J)*angular_speed
    assert abs(density.mean()) < 1.e-10 and angular_speed.min() < -1
    k = fftfreq(N, d=1/N)
    k[0] = 1
    return ifft(fft(density)/(1j*k)).real


def chart(q, p):
    return q-1j*p  # clockwise angle


def loop_and_twist(sigma, radius):
    i = J + sigma*amp*np.sin(u)
    q, p = np.sqrt(2*i)*np.cos(u), -np.sqrt(2*i)*np.sin(u)
    start = chart(q, p)
    # H=a' p-b' q translates by a=R(1-cos s), b=R sin s.
    # The signed cost uses the physical action computed by quadrature.
    physical = integrate(lambda s: radius*np.cos(s) * (
        q[:, None] + radius*(1-np.cos(s))), 0., tau)
    # Distance to the origin during the entire translation, analytically.
    center = start + radius
    nearest, farthest = abs(abs(center)-radius), abs(center)+radius
    stay = (nearest > .33) & (farthest < 3.)
    components = np.count_nonzero(stay & ~np.roll(stay, 1))
    assert np.any(~stay)
    crossing = nearest < 1.e-12
    if radius == .5:
        assert crossing[N//2]  # x=pi passes through the center at s=pi.
    # Next flow is H=omega*i+sigma*twist*(i-J)^2/2.
    speed = omega + sigma*twist*(i-J)
    end = start*np.exp(1j*speed)
    Q, P = end.real, -end.imag
    physical += integrate(lambda t: speed[:, None]*(
        np.sqrt(2*i[:, None])*np.sin(u[:, None]+speed[:, None]*t))**2
        - (omega*i+sigma*twist*(i-J)**2/2)[:, None], 0., 1.)
    # Spatial lift around the launch parameter circle. It remains defined
    # for the label that crossed the center at an intermediate time.
    ratio = end/start
    D = np.unwrap(np.angle(np.r_[ratio, ratio[0]]))
    assert abs(D[-1]-D[0]) < 1.e-12
    D = D[:-1]
    base = -amp*np.cos(u) + sigma*(physical + (q*p-Q*P)/2)
    lifted = base - sigma*J*D
    Pi = terminal_primitive(Q, P, sigma)
    err = np.ptp(lifted-Pi)
    assert err < 2.e-11
    # Principal-value endpoint angles and removal of B both fail.
    wrap = np.ptp(base-sigma*J*np.angle(ratio)-Pi)/(tau*J)
    omit = np.ptp(lifted-sigma*(q*p-Q*P)/2-Pi)
    assert wrap > .99 and omit > .2
    # Time increments only for staying starts. Reconstruct via segments
    # of the physical path, independently of the endpoint lift.
    ix = np.flatnonzero(stay)
    s = np.linspace(0., tau, 500)
    trail = start[ix, None] + radius*(1-np.exp(1j*s))
    spin = start[ix, None]*np.exp(1j*speed[ix, None]*s/tau)
    trail = np.column_stack([trail, spin[:, 1:]])
    increments = np.angle(trail[:, 1:]/trail[:, :-1])
    assert abs(increments).max() < .1
    real = base[ix] - sigma*J*increments.sum(axis=1)
    scale = tau*J
    lattice = (real-Pi[ix]-(lifted[0]-Pi[0]))/scale
    ks = np.rint(lattice).astype(int)
    assert np.max(abs(lattice-ks)) < 1.e-11
    assert np.all((np.diff(ix) > 1) | (np.diff(ks) == 0))
    if radius == .85:
        assert components == 2 and np.ptp(ks) == 1
        assert abs(np.ptp(real-Pi[ix])-scale) < 1.e-10
    print(f"sigma={sigma:+d} R={radius:.2f} center={int(crossing.any())}"
          f" components={components} lattice span={np.ptp(ks)}"
          f" endpoint error <2e-11, wrapped span={wrap:.0f} periods, omitted B={omit:.3f}")


def tie(sigma):
    # Pure twist, no translation. A free-start tilted cost at final angle
    # omega+pi reduces (up to a constant) to -amp*cos x+(pi-x)^2/(2*twist).
    # Periodicity of the first term restricts the global minimum to [0,2pi].
    # Enumerate stationary roots on the three monotonicity intervals.
    s = twist*amp
    a = np.arccos(-1/s)
    cuts = [0., a, tau-a, tau]
    roots = np.array([brentq(lambda x: x+s*np.sin(x)-np.pi, left, right)
                      for left, right in zip(cuts[:-1], cuts[1:])])
    values = -amp*np.cos(roots)+(np.pi-roots)**2/(2*twist)
    assert abs(values[0]-values[2]) < 1.e-12
    assert values[1] > values[0]+.05 and values[0] < -amp+np.pi**2/(2*twist)
    # Terminal line integral evaluated independently with the actual
    # launch graph subtracted. Both arcs between minimizers must vanish.
    def density(x):
        y = x+omega+s*np.sin(x)
        i = J+sigma*amp*np.sin(x)
        return sigma*(i-J-sigma*amp*np.sin(y))*(1+s*np.cos(x))
    for j in (1, 2):
        arc = integrate(density, roots[0], roots[j])
        assert abs(arc-(values[j]-values[0])) < 2.e-12
    assert abs(integrate(density, roots[2], roots[0]+tau)) < 2.e-12
    # A spurious lift shift changes the real tied cost by a full period.
    assert abs(values[2]+sigma*tau*J-values[0]) > np.pi*J
    assert 2*amp+twist*amp**2/2 < np.pi*J
    print(f"sigma={sigma:+d} common angle, two minima, middle excess={values[1]-values[0]:.6f}"
          " arc error <2e-12, one-period slip rejected")


def degree():
    # Translate a whole circle clear of the origin. Its area is unchanged
    # while its degree in the terminal annulus drops from one to zero.
    for offset in (0., 1.65):
        q, p = np.cos(u)+offset, -np.sin(u)
        angle = np.angle(chart(q, p))
        d = round(np.diff(np.unwrap(np.r_[angle, angle[0]])).sum()/tau)
        assert d == int(offset == 0.)
        v = (p*derivative(q)-q*derivative(p))/(q*q+p*p)
        beta = tau*np.mean(((q*q+p*p)/2-J)*v)
        assert abs(beta-tau*J*(1-d)) < 1.e-11
        assert abs(tau*np.mean(p*derivative(q))-tau*J) < 1.e-11
        if not d:
            assert abs(beta) > np.pi*J
        print(f"degree={d} area={tau*J:.6f} integral={abs(beta):.6f}")


for sign in (-1, 1):
    loop_and_twist(sign, .5)
    loop_and_twist(sign, .85)
    tie(sign)
degree()
print("PASS endpoint versus time lifts, ties, and degree")
