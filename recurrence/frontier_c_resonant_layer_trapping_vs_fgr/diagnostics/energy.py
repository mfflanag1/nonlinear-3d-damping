"""Relative energy, time powers, moving cutoff and Fourier checks. No proof input."""
from fractions import Fraction as F
from math import cos, exp, pi, sin, sqrt


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def scale(a, x):
    return tuple(a*v for v in x)


def exact_work():
    # D commutes with w, K is symmetric, D is skew. No diagonal K assumption.
    def D(x):
        return (x[1], -x[0], 3*x[3], -3*x[2])

    def w(x):
        return tuple(a*b for a, b in zip(x, (1, 1, 2, 2)))

    def K(x):
        a = ((4, -1, 1, 0), (-1, 5, 2, 0), (1, 2, 7, 1), (0, 0, 1, 4))
        return scale(F(-1, 40), tuple(dot(row, x) for row in a))

    def L(x):
        return add(x, K(w(x)))

    y = scale(F(1, 9), (2, -3, 4, 1))
    b = scale(F(1, 7), (-3, -5, 1, 2))
    d = scale(F(1, 13), (4, -1, 2, -8))
    error = scale(F(1, 17), (1, -3, 0, 1))
    dy = scale(-1, D(add(L(y), d)))
    db = add(scale(-1, D(add(L(b), d))), error)
    answer = -dot(w(add(y, scale(-1, b))), L(error))
    raw = dot(w(dy), L(y)) + dot(w(db), L(b))
    mixed = dot(w(dy), L(b)) + dot(w(y), L(db))
    assert raw - mixed == answer != 0
    wrong = raw - dot(w(dy), b) - dot(w(y), db)
    assert wrong != answer
    print("rational modulated work:", answer, "/ omission of the mixed field rejected")


def powers():
    # Finite wave: cost per unit time epsilon^2 T^(3/2).
    p = F(4, 5)
    assert 2-F(5, 2)*p == 0 and 2-F(5, 2)*F(81, 100) < 0
    h = F(2, 3)
    assert 2-F(3, 2)*h == 1 and 2+h/2-1 == F(4, 3)
    assert F(4, 3)-F(1, 12) == F(5, 4)
    for m in (1, 2, 3, 12, 211):
        for d, k in ((1, 0), (2, 1), (3, 5)):
            gamma = F(1, m+2)
            D = 2+2*k
            b = 2+2*D
            rho = gamma/(5*(b+d+1+D))
            B = 2-gamma-rho*b
            assert B*F(m+2, m+1)-rho*(d+1) > 2
            assert min(F(1), B/(m+1)) > rho*D
            assert (2-2*gamma)*F(m+2, m+1) == 2
    print("rational powers: finite 4/5, Abel 2/3, persistence 5/4, overtone margins positive")


def simpson(f, lo, hi, n):
    h = (hi-lo)/n
    return (h/3)*(f(lo)+f(hi)+sum((2+2*(i % 2))*f(lo+i*h) for i in range(1, n)))


def fourier():
    # Exact Gaussian test by transforming the triangular time convolution.
    for t in (2., 6., 16.):
        transform = 2*sqrt(pi)*simpson(lambda u: (t-u)*exp(-u*u/4), 0., t, 4096)
        def f(y):
            return exp(-y*y)*(2*sin(t*y/2)/y)**2 if y else t*t
        direct = simpson(f, -10., 10., 8192)
        assert abs(transform-direct) < 1.e-9
        assert abs(2*transform-direct) > 1
        print(f"Gaussian pole norm at t={t:g}: {direct:.7f} / time integral agrees")
    # Imposed monochromatic wave in action-angle coordinates.
    # Compare the corrected particle energy with a nonresonant test alone.
    q, j, amp = 1.25, 2, 0.45
    for eps in (0.2, 0.1):
        dt = 1.e-3
        action, theta = 1.32, 0.2
        def state():
            return (action-q)**2/2 + eps**2*amp*cos(j*(theta-t*q))
        t = 0.
        start = state()
        d0 = (action-q)**2/2
        a, c = 0., 0.
        for _ in range(12000):
            action += dt*eps**2*j*amp*sin(j*(theta-t*q))/2
            theta += dt*action
            t += dt
            action += dt*eps**2*j*amp*sin(j*(theta-t*q))/2
            a = max(a, abs(state()-start))
            c = max(c, abs((action-q)**2/2-d0))
        assert a < 2.e-9 and c > 1.e-3
        print(f"rotating energy eps={eps:g}: drift < 2e-9 / uncorrected drift > 1e-3")


if __name__ == "__main__":
    exact_work()
    powers()
    fourier()
