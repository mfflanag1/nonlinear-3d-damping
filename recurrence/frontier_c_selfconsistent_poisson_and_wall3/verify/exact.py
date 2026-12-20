"""Exact arithmetic identities with a deliberately false companion to every test."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial

counts = Counter()


def pair(group, truth, expected, wrong):
    if truth != expected or wrong == expected:
        raise ArithmeticError((group, truth, expected, wrong))
    counts[group] += 1


def integrate(poly, left, right):
    return sum(c * (right**(i+1) - left**(i+1)) / (i+1)
               for i, c in enumerate(poly))


def evaluate(poly, x):
    return sum(c*x**i for i, c in enumerate(poly))


# A decreasing power law and an exact polynomial Casimir primitive.
for k in (2, 3):
    coeff = [Q(comb(k, j)) * (-1)**j for j in range(k+1)]
    p = [-j*coeff[j] for j in range(1, k+1)]
    for u, v in ((1, 7), (3, 8), (6, 1), (8, 2), (4, 5)):
        a, b = Q(u, 10), Q(v, 10)
        d = -integrate(coeff, b, a) + evaluate(coeff, b)*(a-b)
        moment = a*integrate(p, b, a)-integrate([0]+p, b, a)
        pair("oriented energy remainder", moment, d, -moment)
        fdelta = evaluate(coeff, b)-evaluate(coeff, a)
        pair("transfer by pressure", integrate(p, b, a), fdelta, -fdelta)
        pair("convex lower bound", d >= fdelta**2/(2*k), True, d < 0)
        y = Q(1, 21)
        base = -integrate(coeff, b, a+y) + evaluate(coeff, b)*(a+y-b)
        dual = -fdelta*y + integrate(coeff, a, a+y)-evaluate(coeff, a)*y
        pair("dual remainder", d-dual, base, d+dual)
        # E and E' have the same joint law with l. Test both orientations.
        projected = fdelta*(a**2 - b**2)
        terms = [x*x*integrate(p, z, x)-integrate([0, 0]+p, z, x)
                 for x, z in ((a, b), (b, a))]
        pair("projected rearrangement", sum(terms), projected, terms[0]-terms[1])

# B = B0 s + q s^2 + h s^3. Independent differentiation of secant coordinates.
for ia in range(1, 7):
    for ib in range(ia+1, ia+5):
        a, b = Q(ia, 9), Q(ib, 9)
        q, h = Q(7, 3), Q(-1, 5)
        # l=ab(q+h(a+b)), 2E=B0+q(a+b)+h(a*a+a*b+b*b)
        ea, eb = q+h*(2*a+b), q+h*(2*b+a)
        la, lb = b*ea, a*eb
        jac = ea*lb-eb*la
        pair("turn determinant", -jac, (b-a)*ea*eb, (b+a)*ea*eb)
        for u in (Q(1, 3), Q(1, 2), Q(4, 5)):
            s = a+u*(b-a)
            B = lambda x: -2*x+q*x*x+h*x**3
            gap = (1-u)*B(a)+u*B(b)-B(s)
            pred = (s-a)*(b-s)*(q+h*(a+b+s))
            pair("third degree chord", gap, pred, (s-a)*(b-s)*q)
        pair("sum and product Jacobian", jac/(a-b), ea*eb, jac/(b-a))

# Abel integrals A t^n = c_n t^(n+1/2), A t^(n+1/2) = pi d_n t^(n+1).
# Compute c by expanding (1-u)^n, d by central binomial. Test the inverse, not
# just the forward transform.
for n in range(1, 25):
    c = sum(Q(2*(-1)**j*comb(n, j), 2*j+1) for j in range(n+1))
    d = Q(comb(2*n+2, n+1), 4**(n+1))
    pair("Abel inverse", (n+1)*d*c, Q(1), n*d*c)
    pair("Abel polynomial moments", c, Q(4**(n+1)*factorial(n)*factorial(n+1),
                                           factorial(2*n+2)), c/2)

for n in range(1, 13):
    a, b, omega = Q(n, 32), Q(3*n+1, 7), Q(3, 2)
    s = (a+b)/2
    E = omega**2*(a+b)/2
    l = omega**2*a*b
    pair("harmonic velocity kernel", 2*s*(E-omega**2*s/2)-l,
         omega**2*(s-a)*(b-s), 2*s*(E-omega**2*s)-l)
    jac = abs(omega**2/2 * (omega**2*a-omega**2*b))
    pair("separated density factor", 2*jac/(omega*(b-a)), omega**3, jac/(omega*(b-a)))
    da = -2*a/(omega**2*(b-a))
    db = 2*b/(omega**2*(b-a))
    pair("fixed angular momentum", da*b+db*a, 0, da*b-db*a)
    pair("energy derivative", (da+db)*omega**2/2, 1, (da-db)*omega**2/2)

for m in range(1, 15):
    a, w = Q(3*m, 2), Q(1, m+2)
    sym = a/(a+w)+a/(a-w)
    pair("Poisson frequency pairing", sym, 2*a*a/(a*a-w*w), 2*a*a/(a*a+w*w))
    pair("static limit", (sym-2)/(w*w), 2/(a*a-w*w), 1/(a*a-w*w))
    x, y = Q(m+1, m+4), Q(1, m+3)
    f = lambda z: Q(3, 2)-z*z+4*z
    pair("contact chord gap", f(0)-(y*f(-x)+x*f(y))/(x+y), x*y, x*x+y*y)
    # For f(s)=s(1-s), integrate f f' using coefficients, not sampled values.
    r = Q(m+1, 4*m+5)
    left = integrate([0, 1, -3, 2], Q(0), r)
    pair("ordinary current work", left, (r*(1-r))**2/2, r*(1-r))

for i in range(1, 11):
    eps = Q(1, 100*i)
    a, h = Q(4), Q(1, 1000*i)
    e0 = -eps*5*h/(4*a*a)
    worst = eps*(1/a-1/(a+9*h/8))
    gain = eps*(1/a-1/(a+Q(7, 5)*h))
    pair("escape margin signs", (e0+worst < 0, e0+gain > 0), (True, True),
         (e0+worst < 0, e0+worst > 0))
    pair("shell stays ahead", Q(7, 8)-Q(54, 100)*Q(3, 2), Q(13, 200),
         Q(7, 8)-Q(54, 100)*2)

for mu in (Q(0), Q(1, 2), Q(2, 3), Q(3, 4), Q(1)):
    # Exponents of b and s in the optimized smoothing bound.
    d = (mu-2)/4
    pair("trace balance", (mu-1)/2-d/2, Q(1, 2)+3*d/2, (mu-1)/2+d/2)
    pair("shell cutoff", Q(1, 2)/(1-d), 2/(6-mu), 2/(4-mu))
    pair("trace exponent", (mu-1)/2-d/2, (3*mu-2)/8, (3*mu+2)/8)

for a in (Q(1, 3), Q(2, 5), Q(3, 7), Q(1, 2)):
    g = 1-a/2
    pair("projected exponent", g*Q(5, 4)-1, (2-5*a)/8, g*Q(3, 2)-1)
    pair("work exponent", Q(2, 3)*(1-a)-a, (2-5*a)/3, (2-4*a)/3)
    pair("long signal remainder", g+(1-a/2)-1-3*a/2, 1-Q(5, 2)*a, 1-2*a)
    pair("window boundary", 1-Q(5, 2)*a >= 0, a <= Q(2, 5), a > Q(2, 5))
pair("projected Holder triple", Q(3, 8)+Q(1, 4)+Q(3, 8), 1, Q(1, 4)+Q(3, 4)+Q(1, 4))
pair("energy power", Q(2)-Q(2, 5), Q(8, 5), Q(6, 5))

for key, num in counts.items():
    print("%3d  %s" % (num, key))
print("PASS  %d rational comparisons and %d false controls" % ((sum(counts.values()),)*2))
