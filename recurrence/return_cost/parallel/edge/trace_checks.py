"""Falsification controls for the harmonic edge trace theorem.

No floating point claim is used in the manuscript.
"""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre

pi = math.pi
nodes, weights = roots_legendre(160)


def integrate(f, a, b):
    return .5*(b-a)*(f(.5*((b-a)*nodes+b+a)) @ weights)


def detuning_test():
    def acceleration(t, v):
        x, y, vx, vy = v[:4]
        r = math.hypot(x, y)
        w = r-1
        extra = math.exp(-1/w)/w**2/r if w > 0 else 0.
        return (vx, vy, -(1-extra)*x, -(1-extra)*y,
                extra*(x*math.cos(t)+y*math.sin(t)),
                extra*(x*math.cos(t)-y*math.sin(t)))

    def event(t, v):
        return v[0]*v[2]+v[1]*v[3]

    event.direction = -1
    signs = np.array([1., -1.])
    for B in (.3, .7):
        limits = math.sqrt(2)/pi/math.sqrt(1-B*B)/(1+signs*B)
        errors = []
        for w in (.075, .06, .045, .035):
            D = 1+w
            s = solve_ivp(acceleration, (0.,4.), (D,0.,0.,B,0.,0.),
                          events=event, method="DOP853", max_step=.017,
                          rtol=1.e-12, atol=3.e-16)
            P = s.t_events[0][1]
            x, y, _, _, I, J = s.y_events[0][1]
            Psi = pi+math.atan2(-y,-x)
            det = np.arcsin(np.array([I,J])/(D+signs*B))/P
            direct = 1-np.array([Psi, 2*pi-Psi])/P
            assert np.max(abs(det-direct)) < 5.e-13
            assert det[1] > det[0] > 0.
            # s=w-u^2 removes the endpoint singularity of l(w).
            length = 2*integrate(
                lambda u: np.exp(-1/(w-u*u))/(w-u*u)**2, 0., math.sqrt(w))
            observed = det/length
            kappa = D-B*B/D-math.exp(-1/w)/w**2
            corrected = observed*(D+signs*B)*math.sqrt(kappa)
            errors.append(np.max(abs(observed-limits)/limits))
        # Retain D-B in the prefactor when checking the turning integral:
        # the relative finite-width correction is large near B=1.
        assert errors[-1] < .65*errors[0] and all(np.diff(errors)<0.)
        assert np.max(abs(corrected*pi/math.sqrt(2)-1)) < .03, corrected
        print(f"B={B:.1f} near-edge detuning ratios to limit {observed[0]/limits[0]:.4f} {observed[1]/limits[1]:.4f}")


def cutoff_test():
    # Construct the two prescribed moments by symmetric bumps.
    # Evaluate the unmodified step moments by integration in reverse order.
    def base(s):
        return np.exp(-1/(s-1)-1/(4-s)-100*(s-3.5)**2)

    z = integrate(base, 1., 4.)
    first = 2*integrate(lambda u: base(u)*(4-u), 1., 4.)/z
    second = integrate(lambda u: base(u)*(16-u*u), 1., 4.)/z
    masses = np.linalg.solve(np.array([[1., 1.], [1.5, 1.9]]),
                             np.array([8.-first, 16.-second]))
    assert min(masses) > 0.

    def bump(s):
        return np.exp(-1/(1-s*s))

    width = .06
    norm = integrate(bump, -1., 1.)
    for s in np.linspace(1.34, 3.77, 39):
        gp = 2*integrate(lambda u: base(u)*(s-u), 1., s)/z
        g = integrate(lambda u: base(u)*(s-u)**2, 1., s)/z
        for c, mass in zip([1.5, 1.9], masses):
            v = min(1., (s-c)/width)
            if v > -1.:
                gp += mass*integrate(bump, -1., v)/norm
                g += mass*integrate(lambda u: bump(u)*(s-c-width*u), -1., v)/norm
        assert s*gp > 2*g > 0.
    print(f"Monotone spherical cutoff with compensating masses {masses[0]:.5f} {masses[1]:.5f}.")


def two_resolution_test():
    # A nontrivial null pair for the interior equation alone.
    def law(B, sign):
        return .5*(-2+9*B**2-7*B**4+sign*B*(1-B**2))

    for r in (.15, .4, .8, .95):
        def inner(t):
            B = r*np.sin(t)
            return B*((1-B)*(r*r+B)*law(B,1) + (1+B)*(r*r-B)*law(B,-1))
        assert abs(integrate(inner, 0., pi/2)) < 1.e-12

    def c(v):
        return 1/(1+v)/math.sqrt(1-v*v)

    def density(v):
        return abs(v)*(1-v*v)**1.5/abs(2*v-1)

    B = .3
    F = brentq(lambda v: c(v)-c(-B), .5, 1-1.e-13)
    residual = density(-B)*law(B, -1)+density(F)*law(F, 1)
    assert abs(residual) > .01
    print("A pair invisible to every interior reading fails the outer pairing.")


def orbital_test():
    def beta(x):
        # C^3 compact bump for this radial quadrature.
        return np.maximum(0., 1-4*(x-7.5)**2)**4

    def beta_prime(x):
        return -32*(x-7.5)*np.maximum(0.,1-4*(x-7.5)**2)**3

    def reading(A, B, d):
        # Evaluate inverse Abel on the orbit. The two limits in each
        # integral split the endpoints of the target shell exactly.
        rin, rout = 1-8*d, 1-7*d
        if A <= rin:
            return np.zeros(2)

        def bound(r):
            if A <= r:
                return 0.
            return math.asin(math.sqrt((A*A-r*r)/(A*A-B*B)))

        def integrand(t):
            r = np.sqrt((A*np.cos(t))**2+(B*np.sin(t))**2)
            low = np.sqrt(np.maximum(r*r-rout*rout, 0.))
            high = np.sqrt(np.maximum(r*r-rin*rin, 0.))
            u = .5*((high-low)[:,None]*nodes+(high+low)[:,None])
            a = np.sqrt(r[:,None]**2-u**2)
            arg = (1-a)/d
            jprime = beta(arg)/(2*a)-beta_prime(arg)/(2*d)
            b = (high-low)*(jprime @ weights)
            return 2/pi*np.array([A*np.cos(t)**2,B*np.sin(t)**2])*b/r

        return integrate(integrand, 0., bound(rout))+integrate(integrand, bound(rout), bound(rin))

    for d in (1.e-2, 5.e-3, 2.5e-3):
        A = 1-7.5*d
        main = reading(A, 0., d)
        assert abs(main[0]-1) < 1.e-10
        for h in (.5*d, d, .08):
            trial = reading(A, h, d)
            edge = reading(1., h, d)
            expected = A/math.sqrt(A*A-h*h)
            assert np.max(abs(trial-[expected, 0.])) < 3*d*h
            assert np.max(abs(edge)) < 3*d*h
    print("Abel shell recovers the elliptic coefficient and suppresses the edge up to h/d=32.")


def apsidal_test():
    def profile(s):
        return np.exp(-1/np.maximum(1-s, 1.e-16))

    b = .6
    derivative = -2*b*integrate(
        lambda u: profile(u*u+b*b)/np.maximum(1-u*u-b*b, 1.e-16)**2,
        -1., 1.)
    limit = derivative/pi
    errors = []
    for h in (.04,.02,.01):
        def mean(E, L):
            A = math.sqrt(E+math.sqrt(E*E-L*L))
            return h/(pi*A)*integrate(
                lambda u: profile(u*u+(L/(h*A))**2*(1-(h*u/A)**2))
                /np.sqrt(1-(h*u/A)**2), -1., 1.)

        e, L = (1+(h*b)**2)/2, h*b
        s = h*1.e-5
        angular = (mean(e, L+s)-mean(e, L-s))/(2*s)
        energy = (mean(e+s, L)-mean(e-s, L))/(2*s)
        assert abs(energy) < h
        errors.append(abs(angular-limit))
    assert errors[-1] < .1*errors[0]
    print(f"Angular derivative {angular:.5f}, line-integral limit {limit:.5f}.")


if __name__ == "__main__":
    detuning_test()
    cutoff_test()
    two_resolution_test()
    orbital_test()
    apsidal_test()
