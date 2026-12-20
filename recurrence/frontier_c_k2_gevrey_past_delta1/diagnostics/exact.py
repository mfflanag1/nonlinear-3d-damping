"""Rational checks of selected balances, identities and normalization factors."""
from fractions import Fraction as F
from math import factorial
import sys


def check(test, name):
    if not test:
        raise SystemExit("FAIL "+name)


def old(beta):
    return min(1 / (beta-1), 3/(beta+F(3, 2)))


def horizon(beta):
    return min(F(1), 2/beta)


def margins(beta, b):
    return 1-b*(beta-F(5, 4)), 2-b*beta


def exponents():
    # Test rational inputs across both switches as well as their exact values.
    for j in range(1201):
        beta = 1 + F(j, 800)
        b = horizon(beta)
        u, v = margins(beta, b)
        check(min(u, v) >= 0 and b <= 1, "horizon")
        check((u == 0) == (beta == F(5, 2)), "quadratic equality")
        check((v == 0) == (beta >= 2), "cubic equality")
        if beta > F(3, 2):
            check(b > old(beta), "strict improvement")
        if b == 1:
            check(60-20 > 0, "feedback logs")
        if u == 0:
            check(60*(beta-F(5, 4)) > 20, "tail logs")
        if v == 0:
            check(60*beta > 20, "cubic logs")
    for beta, before, after in [(F(3, 2), 1, 1), (F(2), F(6, 7), 1),
                                (F(9, 4), F(4, 5), F(8, 9)), (F(5, 2), F(2, 3), F(4, 5))]:
        check((old(beta), horizon(beta)) == (before, after), "table")
        print(f"beta={beta} old={before} new={after} gap={1-after}")
    # t^alpha splits the two estimates at 2-3alpha/2 = 1+alpha/2.
    def tail(alpha):
        return min(2-F(3, 2)*alpha, 1+alpha/2, F(3, 2))
    check(tail(F(1, 2)) == F(5, 4) > max(tail(F(2, 5)), tail(F(3, 5))), "split")
    check(1-F(4, 5)*(F(5, 2)-1) < 0, "old free decay fails")
    check(min(margins(F(5, 2), F(81, 100))) < 0, "false extension")
    check(3-60 < 0 and 8+20-60 < 0 and 16-60 < 0 and 14-2*60 < 0,
          "powers of log in dyadic, frequency and height estimates")
    # m=delta^-b. Divide by delta m^-2 and test the four remaining dyadic costs.
    for j in range(501):
        b = F(j, 500)
        check(min(1-b, 2-2*b, 2-F(3, 2)*b, 3-F(5, 2)*b) >= 0, "dyadic rate")
    check(2-F(5, 2) < 0, "projection without time decay")
    print("PASS dyadic rate two at 501 powers, undamped cubic projection rejected")
    print("PASS 1201 rates, split and false horizon controls")


def product():
    from collections import Counter
    # Formal commutative polynomial in independent jet variables.
    def expand(half, sign):
        p = Counter()
        def term(c, factors):
            p[tuple(sorted(factors.split()))] += c
        # T_A(B q + half * B^2 F), T_A B = tB + DB, T_A q = - F DB + H
        term(1, "tB q")
        term(1, "DB q")
        term(-1, "B F DB")
        term(1, "B H")
        term(2*half, "B F tB")
        term(2*half, "B F DB")
        term(half, "B B tF")
        # subtract corrections and the desired q DB
        term(sign, "q tB")
        term(sign, "F B tB")
        term(-1, "B H")
        term(-F(1, 2), "B B tF")
        term(-1, "q DB")
        return {k: v for k, v in p.items() if v}
    check(not expand(F(1, 2), -1), "double product")
    check(expand(0, -1) and expand(F(1, 2), 1), "wrong primitive or sign")
    # Gradient identity including the discontinuous coefficient in the collar.
    def phi(x):
        return max(-x, 0)**2
    def p(x):
        return 2*max(-x, 0)
    hits = set()
    for e in map(F, [-2, -1, 1, 2]):
        for u in map(F, [-3, -1, 1, 3]):
            b = F(1, 5)
            de, du, db = F(1, 2), F(3, 7), F(2, 3)
            def q(t):
                w = e+t*de
                return phi(w-u-t*du-b-t*db)-phi(w)-p(w)*(u+t*du)
            h = F(1, 100)
            obs = (q(h)-q(-h))/(2*h)
            p1 = p(e-u-b)
            last = p(e)-p1+2*(e < 0)*u
            check(obs == p1*db+(p1-p(e))*du+last*de, "collar derivative")
            if (e < 0) != (e-u-b < 0) and last:
                hits.add(e < 0)
    check(len(hits) == 2, "both crossings with missing collar")
    print("PASS formal product, wrong half and sign, 16 two-sided collar jets")


def echoes():
    for M in range(4, 32):
        # Apply the transposed windows in reverse and compare their total moment.
        for r in range(1, M):
            direct = F(1)
            for j in range(1, r+1):
                direct *= F(M-j, M-j+1)**(j-3)
            coeff = scale = F(1)
            for j in range(r, 0, -1):
                b = F(M-j, M-j+1)
                coeff /= b**(r-j+1)
                scale *= b
            check(direct == coeff*scale**(r-2), "nested test moment")
            check(direct != coeff*scale**(r-1), "missing Jacobian")
    for theta in [F(1, 1000), F(1, 30), F(1, 2), F(9, 10)]:
        for height in [1, 7, 30]:
            r = int(2*(1+theta)*(height+3)/theta)+1
            degree = theta/(2*(1+theta))
            check(-3+r*theta/(1+theta)-r*degree > height, "interior coefficient")
            check(-3+r*theta/(1+theta)-2*r*degree < height, "endpoint loss")
            check(1-(1+theta)/2 > 0, "complex feedback")
    print("PASS reverse time windows, missing Jacobian, 12 real-coupling balances")


def coeff_test():
    # Independent monomial recurrence for cos(N arccos x) at x=0.
    a, b = [1], [0, 1]
    for n in range(2, 81):
        c = [0]+[2*x for x in b]
        for j, x in enumerate(a):
            c[j] -= x
        for j, x in enumerate(c):
            if (n-j) % 2:
                check(x == 0, "parity")
            else:
                expect = F((-1)**((n-j)//2)*n*2**j*factorial((n+j)//2-1),
                           2*factorial((n-j)//2)*factorial(j))
                check(x == expect and abs(x) <= n**j, "Chebyshev coefficient")
        a, b = b, c
    check(abs(b[2]) > 80, "loss of a degree factor")
    print("PASS Chebyshev recurrence through degree 80 and wrong degree control")


if __name__ == "__main__":
    if sys.argv[1:] == ["--corrupt"]:
        if margins(F(5, 2), F(81, 100))[1] < 0:
            print("REJECT deliberate defect")
            sys.exit(7)
        sys.exit(0)
    check(len(sys.argv) == 1, "arguments")
    exponents()
    product()
    echoes()
    coeff_test()
