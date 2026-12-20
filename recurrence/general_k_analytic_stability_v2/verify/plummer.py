"""Independent Plummer orbit integration in inverse radius, no third-party code."""
from math import sqrt, pi
from sys import argv


def angle(j, binding):
    # U = J^2/r, y=1/sqrt(1+r^2/3), U'' + U = M(r).
    mass = sqrt(3)
    factor = 3/j**4

    def rhs(u):
        return mass * (1 + factor*u*u)**(-1.5) - u

    def potential(u):
        return mass*u / sqrt(1 + factor*u*u) - u*u/2 - binding*j*j

    # Start at the larger root and integrate to the next zero of U'.
    lo, hi = mass, 2*mass
    if not (potential(lo) > 0 and potential(hi) < 0):
        raise AssertionError("bad inverse radius bracket")
    for _ in range(64):
        mid = (lo+hi)/2
        if potential(mid) > 0:
            lo = mid
        else:
            hi = mid
    u, vel, step = (lo+hi)/2, 0., pi/1024
    for i in range(2048):
        a, b = vel, rhs(u)
        c, d = vel+step*b/2, rhs(u+step*a/2)
        e, f = vel+step*d/2, rhs(u+step*c/2)
        g, h = vel+step*f, rhs(u+step*e)
        vn = vel + step*(b+2*d+2*f+h)/6
        un = u + step*(a+2*c+2*e+g)/6
        if vn >= 0 and vel < 0:
            return 2*step*(i - vel/(vn-vel))
        u, vel = un, vn
    raise AssertionError("no return")


if __name__ == '__main__':
    # At p=5 the angular coefficient d_0(t) is 3^(5/2) t.
    # Thus the sin^2-weighted average is independent of eccentricity.
    F = 27/2
    print("  J     lambda    J^4 (1-kappa)     J^5 Delta_J/(2pi)")
    for J in (12., 24., 48.):
        for lam in (.08, .36, .78):
            h, dj = lam/J**2, J*.001
            tau = angle(J, h)
            derivative = (angle(J+dj, h) - angle(J-dj, h))/(2*dj)
            f = J**4 * (1-tau/(2*pi))
            g = J**5 * derivative/(2*pi)
            print(f"{J:4.0f} {lam:10.3f} {f:15.7f} {g:20.7f}")
            if abs(f/F-1) > .02:
                raise ValueError("first variation")
            expected = -4*F if "--reverse-twist" in argv else 4*F
            if abs(g/expected-1) > .02:
                raise ValueError("fixed energy derivative")
