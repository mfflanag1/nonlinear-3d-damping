"""Tests of the obstruction and the two fiber pairings, independent of TeX."""
from fractions import Fraction as F
from math import exp, fsum, log, sqrt, sin, cos, pi


def pair(title, result, wrong):
    if not result or wrong:
        raise AssertionError((title, result, wrong))
    print("PASS", title, "| control rejected")


def exact():
    # Rational lattice with a=2. Recover p by rounding the continuous target.
    nu = (F(11, 10), F(1))
    eps = F(1, 40)
    l = 1600
    a, b = 2, 2 - 2*l
    p1 = round(-l*(nu[1]+eps**2)/(nu[0]-nu[1]))
    p2 = l - p1
    omega = p1*nu[0] + p2*nu[1]
    intercept = -omega/(l*eps**2)
    pair("compressed order two, opposite high order",
         intercept == 1 and 2*omega + (a-b)*eps**2*intercept == 0,
         2*omega + (a+b)*eps**2*intercept == 0)
    # Quadratic maximum with two coordinates u, w. The critical label power
    # makes u^{-2gamma} times the inverse Jacobian homogeneous of order -1.
    def exponent(power, turn):
        return -2*power+F(1, turn)-1
    pair("logarithmic boundary at one quarter", exponent(F(1,4), 2) == -1,
         exponent(F(1,4), 1) == -1)
    # Bare fiber primitive integral, with y dy = ds/alpha.
    # B(s)=-1 on [-2,2], +2 on (2,3). W is inside the first interval.
    for W in (F(-3,5), F(0), F(2,3)):
        moment = -(2-W)+2*(3-2)
        if moment != W or moment-2 == W:
            raise AssertionError("fiber cutoff")
    print("PASS radial primitive at three rational heights | lost tail rejected")
    # Normalized sphere moments from integrating monomials.
    # <(q_x^2-q_y^2)^2> = 2/5-2/15, <4 q_x^2 q_y^2> = 4/15.
    z = F(2,5)-F(2,15)
    pair("orthogonal quadrupoles", z == 4*F(1,15), z == 2*F(1,15))
    # Check the two time-pairings as rational polynomials with a test
    # vanishing at both endpoints, W=(1+t)Q_c+(2-t)Q_s.
    def integrate(c):
        return sum(F(n, i+1) for i, n in enumerate(c))
    def derivative(c):
        return [n*i for i, n in enumerate(c) if i]
    def product(c, d):
        return [sum(x*y for i,x in enumerate(c) for j,y in enumerate(d)
                    if i+j == k) for k in range(len(c)+len(d)-1)]
    chi = [0,1,-1]
    vectors = [[1,1], [2,-1]]
    lhs = sum(integrate(product(f,derivative(product(chi,f)))) for f in vectors)*z
    rhs = sum(integrate(product(chi,derivative(product(f,f)))) for f in vectors)*z/2
    # Symmetric test gives zero by symmetry, break symmetry with one t factor.
    if lhs or rhs:
        raise AssertionError("symmetric control")
    chi = [0]+chi
    lhs = sum(integrate(product(f,derivative(product(chi,f)))) for f in vectors)*z
    rhs = sum(integrate(product(chi,derivative(product(f,f)))) for f in vectors)*z/2
    pair("odd/even tests after time integration", lhs == -rhs != 0, lhs == rhs)
    print("Exact signed pairing", lhs)


def strips():
    # Integrate the exact strip width in logarithmic u, with positive w only.
    def ratio(n, gamma):
        rho = 2.0**(-n)
        lower, upper = log(2*rho), log(0.125)
        h = (upper-lower)/8192
        def sample(i):
            u = exp(lower+(i+0.5)*h)
            return 2*u**(1-2*gamma)/(sqrt(u+rho)+sqrt(u-rho))
        return h*fsum(sample(i) for i in range(8192))
    edge = [ratio(n, .25) for n in (16,32,48)]
    below = [ratio(n, .125) for n in (16,32,48)]
    def slope(values):
        return (values[-1]-values[-2])/(16*log(2))
    pair("strip mass divided by width gains a logarithm",
         abs(slope(edge)-1) < 1e-6, abs(slope(below)-1) < 1e-6)
    print("Normalized increments at edge %.7f and below %.7f" % (slope(edge), slope(below)))


def rotating():
    # Midpoint spherical integration against a rotated pair, then center difference.
    def mean(t):
        n = 320
        z2 = fsum((1-(-1+(j+.5)*2/n)**2)**2 for j in range(n))/n
        return z2*fsum((cos(2*(2*pi*j/48-1.7*t))+
                        0.6*cos(2*(2*pi*j/48-0.9*t)))**2 for j in range(48))/48
    t, h = .64, 1e-5
    value = (mean(t+h)-mean(t-h))/(2*h)
    predicted = -(4/15)*1.2*1.6*sin(1.6*t)
    pair("sphere quadrature and two-speed strength derivative",
         abs(value-predicted) < 1e-7, abs(value) < 1e-7)
    print("Angular strength derivative %.7f and prediction %.7f" % (value,predicted))


if __name__ == "__main__":
    exact()
    strips()
    rotating()
