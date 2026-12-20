"""Finite diagnostics of two-leg recovery, free angular motion and excursion size."""
from fractions import Fraction as F
from cmath import exp
from math import comb, cos, factorial, fsum, pi, sqrt


def check(title, result, wrong):
    if not result or wrong:
        raise AssertionError((title, result, wrong))
    print("PASS", title, "| control rejected")


def differences():
    # The i^4 factor is one. Tests the degree four term after differentiating
    # the original time trace once, at a general nonzero rational base point.
    p, q = F(-2,7), F(3,8)
    def difference(power, sign, wrong=False):
        return sum((-1)**(4-j-k)*comb(3,j)*comb(1,k)*
                   (F(3,5)+sign*(j*p+(-k if wrong else k)*q))**power
                   for j in range(4) for k in range(2))
    reference = factorial(4)*p**3*q
    for sign in (-1,1):
        if any(difference(j,sign) != 0 for j in range(4)):
            raise AssertionError("low orders")
        check(f"mixed time difference on leg {sign}", difference(4,sign)==reference,
              difference(4,sign,True)==reference)
    print("Exact order-four result", reference)

    # Take a possible interval at k=2 with R=1, V'(R)=1. These are
    # strict inequalities for the limiting thresholds, not a stellar model.
    L, Lp = F(3), F(6)
    kappa = (L+2+Lp)/2
    def margins(j):
        return (j-2-L, Lp-j)
    check("band gap leaves room for a common section", min(margins(kappa))>0,
          min(margins(L+2))>0)

    # At a circular orbit P(s)=s^2-c*s^3. Differentiate the two root
    # equations symbolically in a=(u+z)/2 and b=(z-u)^2/4.
    c, a = F(1,9), F(1,2)
    ea, eb = 1-3*c*a, -c/2
    la, lb = 2*a-6*c*a*a, -(1-2*c*a)
    target = -(2-6*c*a)**2/4
    check("circular coordinate determinant", ea*lb-eb*la == target,
          ea*lb+eb*la == target)


def frames():
    # A zero observed combination can have a nonzero outgoing contribution.
    phis = [.1, .5, .9, 1.3]
    outward = {1: 1+2j, -1: 1-2j, 2: .3-.7j, -2: .3+.7j}
    inward = {m: -outward[-m] for m in outward}
    def total(angle, reverse):
        return sum(exp(1j*m*angle)*amplitude for m,amplitude in outward.items())+sum(
            exp((-1 if reverse else 1)*1j*m*angle)*amplitude for m,amplitude in inward.items())
    check("opposite frame turns under the frozen radial force",
          max(abs(total(x,True)) for x in phis) < 1e-12,
          max(abs(total(x,False)) for x in phis) < 1e-12)

    # The same zero-frequency polynomial for different |j| leaves distinct
    # outer roots in the test potential Y=1-r^2.
    def outer(u, ell):
        return sqrt(((1-u)+sqrt((1-u)**2-4*ell))/2)
    u, ell = 1/64, 1/64
    r1, r2 = outer(u,ell), outer(u/4,ell/4)
    check("scaled-label collision resolves at a simple turn",
          r2-r1>0.01, outer(u,ell)-r1>0.01)
    print("Distinct toy outer radii %.8f %.8f" % (r1,r2))


def shear():
    # P[u,s,z] = 1 - c*(u+s+z). Direct apsidal quadrature
    # against the subtracted divided difference form.
    c, z = 1/9, .8
    for u in (.01, .2):
        n = 8192
        d0 = 1/sqrt(1-c*(u+z))
        J = sqrt(u*z)/d0
        nodes = [(u+z)/2-(z-u)/2*cos(pi*(j+.5)/n) for j in range(n)]
        data = [(s, 1/sqrt(1-c*(u+z+s))) for s in nodes]
        raw = J*pi*fsum(d/s for s,d in data)/n
        smooth = J*pi*fsum((d-d0)/s for s,d in data)/n
        check("apsidal subtraction at u=%.2f" % u, abs(raw-pi-smooth)<1e-11,
              abs(raw-2*pi-smooth)<1e-11)
        print("Apsidal angle %.9f | excess %.9f" % (raw,smooth))


def excursion():
    # On a slab the cumulative discrepancy of a uniform tag translated
    # by a*d is a trapezoid. Compute its L2 norm in physical radius.
    a = 1/8
    def ratio(d):
        n = 32768
        def cdf(s):
            return min(max(s,0.),1.)
        dy = d*1.5/n
        def square(j):
            x = ((j+.5)*dy)/d
            return (d**2.5*(cdf(x)-cdf(x-a)))**2
        return sqrt(dy*fsum(square(j) for j in range(n)))/(a*sqrt(d))
    values = [ratio(2**(-n)) for n in (4,6,8)]
    exact = sqrt(1-a/3)
    check("single-flight scaling at three widths",
          abs(values[0]/values[1]-4**2.5)<1e-8 and
          all(abs(y/d**2.5-exact)<1e-7 for d,y in zip([1/16,1/64,1/256], values)),
          abs(values[0]/values[1]-4**3)<1e-7)
    print("Normalized slab coefficient %.8f | trapezoid %.8f" % (values[0]*16**2.5,exact))


if __name__ == "__main__":
    differences()
    frames()
    shear()
    excursion()
