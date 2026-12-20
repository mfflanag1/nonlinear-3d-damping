"""A local Cartesian experiment for (6.4), without any VP assumption.

Inside r<=1 use U=r^2/2+d Re[(x+iy)^2 exp(-2idt)]. At energy 1,
4 int_0^1 r^2 / sqrt(2-r^2) dr = pi - 2. Move the endpoint by
interpolating with a last fractional RK4 step. Use the actual endpoint
energy, independently of the Jacobi identity, to form the derivative.
"""
from cmath import exp
from math import pi, sqrt


def section(d, angle, energy, direction=1, steps=384):
    def field(t, z):
        return -z - 2*d*exp(2j*d*t)*z.conjugate()

    def step(t, z, v, h):
        a = field(t, z)
        z2, v2 = z+h*v/2, v+h*a/2
        a2 = field(t+h/2, z2)
        z3, v3 = z+h*v2/2, v+h*a2/2
        a3 = field(t+h/2, z3)
        z4, v4 = z+h*v3, v+h*a3
        a4 = field(t+h, z4)
        return z+h*(v+2*v2+2*v3+v4)/6, v+h*(a+2*a2+2*a3+a4)/6

    t, z, v = 0., 0j, sqrt(2*energy)*exp(1j*angle)
    h = direction/steps
    for _ in range(2*steps):
        zn, vn = step(t, z, v, h)
        if abs(zn) >= 1:
            l, r = 0., 1.
            for _ in range(42):
                q = (l+r)/2
                zn, vn = step(t, z, v, h*q)
                if abs(zn) >= 1:
                    r = q
                else:
                    l = q
            tn = t+h*q
            angular = (zn.conjugate()*vn).imag
            observed = ((abs(vn)**2+abs(zn)**2)/2
                        + d*(zn*zn*exp(-2j*d*tn)).real)
            return observed, angular
        z, v, t = zn, vn, t+h
    raise ArithmeticError("no section")


def check(label, error, bad, tol, control):
    if not error <= tol < bad:
        raise ArithmeticError(f"{label} failed or accepted {control}, {error}, {bad}")
    print(f"PASS {label}   REJECT {control}")


def row(d):
    h = 1/1024
    def endpoint(theta, energy, sign):
        return section(d, theta, energy, sign)[0]
    def deriv(sign):
        return ((endpoint(h, 1, sign)-endpoint(-h, 1, sign))/(2*h),
                (endpoint(0, 1+h, sign)-endpoint(0, 1-h, sign))/(2*h))
    xp, yp = deriv(1)
    xm, ym = deriv(-1)
    plus = endpoint(h, 1, 1)
    minus = endpoint(h, 1, -1)
    reflected = endpoint(-h, 1, 1)
    out, spin = section(d, .31, 1)
    jacobi = abs(out-1-d*spin)
    print(f"d={d:.6f}  derivative/d^2={xp/d**2:.5f}  "
          f"det/d^2={(xp*ym-xm*yp)/d**2:.5f}")
    check("reverse passage", abs(reflected-minus), abs(plus-minus),
          1e-10, "omit angle reflection")
    check("Jacobi balance", jacobi, abs(out-1+d*spin), 2e-10, "reverse spin sign")
    return xp/d**2, (xp*ym-xm*yp)/d**2


if __name__ == "__main__":
    for j in (5, 6, 7, 8):
        slope, det = row(2.**-j)
    check("angular derivative", abs(slope-(pi-2)), abs(slope-2*(pi-2)),
          .01, "double the half passage")
    check("two energies have full rank", abs(det-2*(pi-2)), abs(det),
          .02, "equal incoming and outgoing slopes")
