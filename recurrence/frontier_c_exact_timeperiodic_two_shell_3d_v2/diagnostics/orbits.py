"""Floating checks on interior orbits of the index-3 Lane-Emden sphere.

Compare y=r^2 series and quadrature at J=0 against positive-J Cartesian
trajectories in a separately integrated star. All tests are illustrative.
The probe v(r)=r^2 on the sampled ball is prescribed, not self-consistent.
"""

from cmath import exp, phase
from math import pi, sin, sqrt


def series(n):
    # theta'' + 2 theta'/r = -theta^3, theta(0)=1, theta'(0)=0
    a = [1.0]
    for j in range(n):
        triple = sum(a[l] * a[m] * a[j-l-m]
                     for l in range(j+1) for m in range(j+1-l))
        a.append(-triple / (2 * (j + 1) * (2 * j + 3)))
    return a


def horner(a, y):
    s = 0.0
    for c in reversed(a):
        s = c + y * s
    return s


def radial(r0, n=34, nodes=192):
    # K(y)=2(theta(sqrt(y))-theta(r0))/(b-y), b=r0^2.
    # The coefficients k[1:] encode (K(y)-K(0))/y without cancellation.
    b = r0**2
    a = series(n)
    k = [-2 * horner(a[j+1:], b) for j in range(n)]
    period = advance = moment = 0.0
    z0 = sqrt(k[0])
    for i in range(nodes):
        y = b * sin((i + 0.5) * pi / (2 * nodes))**2
        z = sqrt(horner(k, y))
        period += 1 / z
        advance -= horner(k[1:], y) / (z * z0 * (z + z0))
        moment += y / z
    return -horner(a, b), period * pi / nodes, advance / period, moment / period


def lane_emden():
    # Independently integrate (theta, q=theta'/r) by RK4 in r.
    # Start with local center values through r^4. Hermite interpolation
    # uses the ODE for slopes. Only radii < 2 enter this experiment.
    h = 1 / 4096

    def rhs(r, u, q):
        return r*q, -(3*q + u**3)/r

    table = [(1.0, -1/3, 0.0, 0.0)]
    u = 1 - h**2/6 + h**4/40
    q = -1/3 + h**2/10 - 19*h**4/840
    for i in range(1, 8193):
        r = i*h
        a, b = rhs(r, u, q)
        table.append((u, q, a, b))
        c, d = rhs(r+h/2, u+h*a/2, q+h*b/2)
        e, f = rhs(r+h/2, u+h*c/2, q+h*d/2)
        g, k = rhs(r+h, u+h*e, q+h*f)
        u += h*(a+2*c+2*e+g)/6
        q += h*(b+2*d+2*f+k)/6

    def sample(r, field):
        i = int(r/h)
        if not 0 <= i < len(table)-1:
            raise ArithmeticError("orbit left integration grid")
        t = r/h - i
        left, right = table[i], table[i+1]
        return ((1+2*t)*(1-t)**2*left[field] + t*t*(3-2*t)*right[field]
                + h*t*(1-t)*((1-t)*left[field+2] - t*right[field+2]))

    return sample


def orbit(star, r0, energy, angular, w, steps=96):
    # Locate outer turning radius and integrate (x+i y, vx+i vy) until
    # the next apocenter. Also integrate the rotating quadrupole there.
    def speed(r):
        return 2*(energy + star(r, 0)) - (angular/r)**2

    lo, hi = 0.8*r0, 1.01*r0
    if not speed(lo) > 0 > speed(hi):
        raise ArithmeticError("missing turning bracket")
    for _ in range(50):
        middle = (lo + hi)/2
        if speed(middle) > 0:
            lo = middle
        else:
            hi = middle
    x = complex((lo + hi)/2)
    v = 1j*angular/x
    t, integral = 0.0, 0j

    def advance(h):
        # The four RK stages. Each stage position is also a node
        # for the time integral. No polar coordinates during the step.
        a1 = x*star(abs(x), 1)
        x2, v2 = x+h*v/2, v+h*a1/2
        a2 = x2*star(abs(x2), 1)
        x3, v3 = x+h*v2/2, v+h*a2/2
        a3 = x3*star(abs(x3), 1)
        x4, v4 = x+h*v3, v+h*a3
        a4 = x4*star(abs(x4), 1)
        quad = (x*x*exp(-1j*w*t) + 2*(x2*x2+x3*x3)*exp(-1j*w*(t+h/2))
                + x4*x4*exp(-1j*w*(t+h)))
        return (x+h*(v+2*v2+2*v3+v4)/6, v+h*(a1+2*a2+2*a3+a4)/6,
                integral+h*quad/6)

    def outward(x, v):
        return (x.conjugate()*v).real > 0

    for _ in range(12*steps):
        h = 1/steps
        xn, vn, sample = advance(h)
        if outward(x, v) and not outward(xn, vn):
            lo, hi = 0.0, h
            for _ in range(36):
                h = (lo + hi)/2
                xn, vn, sample = advance(h)
                if outward(xn, vn):
                    lo = h
                else:
                    hi = h
            period = t+h
            end_energy = abs(vn)**2/2 - star(abs(xn), 0)
            if abs(end_energy-energy) > 1e-9:
                raise ArithmeticError("energy check failed")
            # Start at positive x. phase(-xn) gives Delta-pi near J=0.
            return period, 2*phase(-xn)/period, sample/period
        x, v, integral = xn, vn, sample
        t += h
    raise ArithmeticError("no apocenter return")


def trace(star, r0, energy, delta, steps=96):
    # Secant seed uses neither the limiting gamma nor the radial period.
    w = 2*delta

    def data(j):
        return orbit(star, r0, energy, j, w, steps)

    old, resid = 0.0, -w
    j = 0.08
    for _ in range(12):
        if not 0 < j <= 0.08:
            raise ArithmeticError("secant left designated range")
        p, d, q = data(j)
        if abs(d-w) < 2e-13:
            break
        old, resid, j = j, d-w, j-(d-w)*(j-old)/(d-w-resid)
    else:
        raise ArithmeticError("secant convergence")
    h = 1e-5
    jac = (data(j+h)[1] - data(j-h)[1])/(2*h)
    # U=-theta, cutoff zero. Then 4 pi rho=theta^3 corresponds to
    # f0(E)=(-E)_+^(3/2)/(sqrt(2) pi^3). Real-wave inclination factor
    # 1/10 includes both time harmonics. Work here is per unit energy.
    weight = 3*sqrt(-energy)/(2*sqrt(2)*pi**3)
    work = 8*pi**3*weight*p*j*abs(q)**2*(delta*w)**2/(10*abs(jac))
    return j, p, jac, q, work


def pair(name, err, fault, tol, replacement):
    if not err <= tol < fault:
        raise ArithmeticError(f"{name}: error {err}, bound {tol}, control {fault}")
    print(f"PASS {name}   REJECT {replacement}")


def run(r0, star):
    energy, p0, gamma, q0 = radial(r0)
    p, _, q = orbit(star, r0, energy, 0.0, 0.0)
    print(f"r0={r0:.1f} E={energy:.7f} P0={p0:.7f} gamma={gamma:.7f} Q0={q0:.7f}")
    pair("radial period and moment", max(abs(p/p0-1), abs(q/q0-1)),
         abs(2*p/p0-1), 2e-8, "use signed-line period")
    weight = 3*sqrt(-energy)/(2*sqrt(2)*pi**3)
    limit = 8*pi**3*weight*p0*q0**2/(5*gamma**2)
    print(f"  limiting work coefficient C={limit:.6f}")
    rows = []
    for n in (9, 10, 11, 12, 13, 14):
        delta = 2.0**-n
        j, p, jac, q, work = trace(star, r0, energy, delta)
        ratio = work/(delta**5 * limit)
        rows.append(ratio)
        print(f"  delta=2^-{n:02} J={j:.7f} Jg/d={j*gamma/delta:.7f} "
              f"D'/(2g)={jac/(2*gamma):.7f} |Q/Q0|={abs(q/q0):.7f} "
              f"W/(C d^5)={ratio:.7f}")
    pair("lowest resonant root and slope",
         max(abs(j*gamma/delta-1), abs(jac/(2*gamma)-1)),
         abs(2*j*gamma/delta-1), 5e-4, "double the apsidal detuning")
    pair("complex (-1,2) radial trace", abs(q/q0-1),
         abs(q/(-q0/2)-1), 5e-4, "replace trace by plane average")
    pair("local power law and coefficient",
         max(abs(ratio-1), abs(rows[-2]/ratio-1)),
         abs(ratio/j-1), 5e-4, "drop angular momentum in volume")
    refined = trace(star, r0, energy, delta, steps=192)
    pair("time step refinement",
         max(abs(a/b-1) for a, b in zip(refined, (j, p, jac, q, work), strict=True)),
         abs(refined[-1]/(2*work)-1), 2e-7, "drop conjugate harmonic")


if __name__ == "__main__":
    galaxy = lane_emden()
    for radius in (0.8, 1.0, 1.2):
        run(radius, galaxy)
