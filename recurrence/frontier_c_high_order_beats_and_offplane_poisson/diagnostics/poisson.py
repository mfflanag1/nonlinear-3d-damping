"""Independent coefficient and Newton checks. No quadrature enters the proofs."""
from cmath import exp, sqrt
from fractions import Fraction as F
from itertools import product
from math import cos, exp as real_exp, pi

A = (1, -1, 0)
frame = [tuple(F(x, 3) for x in row)
         for row in ((1, -2, 2), (2, 2, 1), (-2, 1, 2))]


def pair(q, n, weights=(1, 1, 1)):
    return sum(x*y*w for x, y, w in zip(q, n, weights))


def cross(q, n):
    return tuple(q[i-2]*n[i-1] - q[i-1]*n[i-2] for i in range(3))


def lau(q, n):
    # Square the bivariate series in u=1/z, v=z/R^2. The diagonal
    # coefficients of the square root are those of the contour integral.
    a, b, d = pair(q, q, A), pair(n, n, A), pair(q, q, (1, 1, 0))
    numerator = {(0, 0): 1, (1, 0): -b, (0, 1): 1,
                 (1, 1): a, (2, 1): d-1}
    root = {(0, 0): F(1)}
    for i, j in product(range(3), repeat=2):
        if (i, j) == (0, 0):
            continue
        rhs = numerator.get((i, j), 0) + numerator.get((i-2, j), 0)
        known = sum(root.get((p, k), 0)*root.get((i-p, j-k), 0)
                    for p in range(i+1) for k in range(j+1))
        root[i, j] = F(rhs-known, 2)
    assert 2*root[1, 1] == a+b/2
    result = -(root[1, 1]**2+2*root[2, 2])/2
    assert result == (16*a*b+13*b*b+16*d-12)/64
    return result


def circle(q, s, t):
    # E cos^4 = E sin^4 = 3/8, E cos^2 sin^2 = 1/8.
    a, d = pair(q, q, A), pair(q, q, (1, 1, 0))
    c, e, f = pair(s, s, A), pair(t, t, A), pair(s, t, A)
    b1 = (c+e)/2
    b2 = (3*c*c+3*e*e+2*c*e+4*f*f)/8
    value = (16*a*b1+13*b2+16*d-12)/64
    assert value == (-25*a*a+76*d-44)/512
    assert (16*a*b1+16*d-12)/64 != value  # omitted beta^2 fails
    return value


def projection():
    # Integrate the longitude mean in z=q_3. L = sum c[j] z^(2j).
    c = [F(-25, 2)+76-44, F(25-76), F(-25, 2)]
    moment = lambda j: F(1, 2*j+1)
    assert sum(v*moment(j) for j, v in enumerate(c)) == 0
    num = sum(v*(moment(j)/3-moment(j+1)) for j, v in enumerate(c))
    den = F(1, 9)-F(2, 3)*moment(1)+moment(2)
    assert num/(512*den) == F(27, 224)
    return num/(512*den)


def contour(q, n, radius):
    # Direct resolvent using the physical tangent vector, no adjugate series.
    y = tuple(radius*e for e in cross(n, q))
    action = 0j
    for j in range(128):
        z = 8*exp(2j*pi*j/128)
        resolvent = tuple(1/(z-c) for c in A)
        u, t, s = (pair(q, q, resolvent), pair(q, y, resolvent),
                   pair(y, y, resolvent))
        action += sqrt(z*z*(u*(1+s)-t*t))/128
    assert abs(action.imag) < 1e-11
    raw = (radius**2+float(pair(q, q, A))-action.real**2)/2
    return radius**2*(raw+float(pair(n, n, A))/4)


def simpson(f, a, b, count):
    step = (b-a)/count
    val = f(a)+f(b)
    val += sum((4 if j % 2 else 2)*f(a+j*step) for j in range(1, count))
    return step*val/3


def newton(r):
    # Density s^-2 P2(cos theta) in the unit ball, evaluated on the axis.
    # Change the angle variable to distance from r e3 on each shell.
    def shell(s):
        if s == 0:
            return 0.
        def integrand(dist):
            mu = (r*r+s*s-dist*dist)/(2*r*s)
            return (3*mu*mu-1)/(2*r*s)
        return simpson(integrand, abs(r-s), r+s, 64)
    return -2*pi*(simpson(shell, 0., r, 512) + simpson(shell, r, 1., 2048))


def overlap():
    # A model excess with the actual R^-2 tail at q=e3, t2=alpha=1.
    # Integrate lambda d(lambda), lambda=h*exp(t), out to 1 or sqrt(h).
    # Changing the overlap leaves the compact inner limit unchanged.
    ell = 24.
    ang = 0.
    for i in range(64):
        beta = cos(4*pi*(i+0.5)/64)
        ang += (13*beta**2-12)/(64*64)
    target = -11/128
    def integral(stop):
        return ang*simpson(lambda t: 1/(1+real_exp(-2*t)), -20., stop, 4096)/ell
    full = integral(ell)
    part = integral(ell/2)
    assert abs(full-target) < 1e-12 and abs(part-target/2) < 1e-12
    assert abs(part-target) > 0.04
    print(f"model overlap after log scaling: full={full:.8f}, truncated={part:.8f}")


def run():
    for i, q in enumerate(frame):
        s, t = frame[i-2], frame[i-1]
        assert cross(q, s) == t and pair(q, q) == 1
        lau(q, s)
        lau(q, t)
        circle(q, s, t)
    value = lau(frame[0], frame[2])
    print(f"exact: D2={value}, circle={circle(*frame)}, axial={projection()}")
    print("exact: zero monopole, three frames, omitted beta^2 rejected")
    vals = [contour(frame[0], frame[2], r) for r in (8, 16, 32)]
    err = [abs(x-float(value)) for x in vals]
    assert err[2] < err[1]/3 < err[0]/9
    assert abs((4*vals[2]-vals[1])/3-float(value)) < 2e-7
    print("resolvent at R=8,16,32:", " ".join(f"{x:.6f}" for x in vals))
    overlap()
    # The regular radial Green solution at zero has multiplier 1/6.
    assert (F(1, 3)+F(1, 2))/5 == F(1, 6)
    for r in (0.25, 0.125):
        observed = newton(r)
        exact = -4*pi*(1/6-r*r/10)
        assert abs(observed-exact) < 2e-6
        assert abs(observed+exact) > 1  # reversed Poisson sign fails
        print(f"Newton at r={r:.3f}: quadrature={observed:.5f}, formula={exact:.5f}")


if __name__ == "__main__":
    run()
