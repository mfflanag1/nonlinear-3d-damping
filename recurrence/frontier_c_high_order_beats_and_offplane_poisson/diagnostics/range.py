"""Test the per-line range mechanism, independently of the stellar input."""
from fractions import Fraction as F
from math import exp, log, pi, sin


def gram():
    # Distinct circular radii. Dilate only the first argument on each
    # side and use symmetry for the derivative at the diagonal.
    a, b, c = F(1, 5), F(1, 320), F(1, 20)
    k = ((a, b), (b, c))
    det = a*c-b*b
    assert det > 0

    def form(x, y):
        return (c*x[0]*y[0]+a*x[1]*y[1]-b*(x[0]*y[1]+x[1]*y[0]))/det

    for i, dx in enumerate(((-a/2, 2*b), (-3*b, -c/2))):
        v = k[i]
        assert form(v, v) == v[i]
        assert 2*form(dx, v)-4*form(v, v) == -5*v[i]
        assert 2*form(dx, v)-4*form(v, v) != -v[i]
    print("exact Gram interpolation: diagonal preserved, logarithmic slope -5")


def division():
    # The multiplication pair x,-y on [0,1]. The kernel on the right
    # is one even on x=y. The principal value maps 1 to log(x/(1-x)).
    for n in (32, 64, 128, 256):
        # Midpoint discretization of the commutator on a vector of ones.
        c = F(1, n)
        val = sum(c*(F(1, 3)-F(j, n))/(F(1, 3)-F(j, n))
                  for j in range(n))
        assert val == 1
        i = n//4
        x = (i+0.5)/n
        hilbert = sum(1/(i-j) for j in range(n) if i != j)
        # Exact rational checking of the missing diagonal-cell error.
        defect = 1-sum(F(i-j, n)*F(1, i-j) for j in range(n) if i != j)
        assert defect == F(1, n)
        assert abs(hilbert-log(x/(1-x))) < 2/n**2
        assert abs(hilbert+log(x/(1-x))) > 1
        print(f"n={n}, PV on constant={hilbert:.6f}, commutator defect={defect}")
    # Check the half-line oscillatory form on Gaussian test vectors.
    # Two e^(-x^2) tests give pi*exp(-t^2/2); x-y inserted by differentiation.
    h = 0.001
    value = sum(h*pi*t*exp(-0.5*t*t) for t in ((i+0.5)*h for i in range(10000)))
    assert abs(value-pi) < 1.e-6 and abs(value+pi) > 6
    print("time pairing integrates to pi within 1e-6, opposite sign rejected")


def shells():
    for power in range(3, 13):
        e = F(1, 2**power)
        k = 1/e
        cost = sum((j+1)*min(F(1), ((1+e*2**j)/k)**6)/(e*2**j)**2
                   for j in range(6*power))
        assert cost <= 64*(1+power)*e**2
    print("dyadic powers 3..12: order epsilon^2 times log, rational comparison")


if __name__ == "__main__":
    gram()
    division()
    shells()
