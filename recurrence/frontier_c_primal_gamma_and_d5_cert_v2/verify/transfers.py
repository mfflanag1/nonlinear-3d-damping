"""Check the scalar arithmetic of the repaired analytic estimates over Q.

The operator, projection and slice estimates themselves are proved in the paper.
"""
from fractions import Fraction as Q
import sys


def require(test, label):
    if not test:
        print("Rejected transfer", label, file=sys.stderr)
        sys.exit(2)


def exp_upper(x):
    # Positive Taylor terms through degree 24, then the first omitted term
    # times a geometric tail with ratio x/26.
    require(0 <= x < 26, "exponential domain")
    term = total = Q(1)
    for j in range(1, 25):
        term *= x / j
        total += term
    return total + (term * x / 25) / (1 - x / 26)


def frozen():
    eps, error = Q("1.65e-9"), Q("1.38e-9")
    require(Q("1.46")*Q("1.12e-9")**2 + 19*Q("6e-11")**2 < error**2, "mode error")
    require(102*eps + Q("3.6e-10") < Q("1.687e-7"), "normalization")
    require(eps**2*(107**2 + (Q(".296")*102)**2) < Q("1.835e-7")**2, "gap projection")
    ds = Q("6.11e-7")
    require(2*Q("1.687e-7") + Q("1.835e-7") + Q("19.19")*error/Q(".295") < ds, "DS")
    factor = 488
    require(18*(exp_upper(Q("20.01")/6)-1) < factor, "frozen period")
    require(18*(exp_upper(Q(11, 6))-1) < 95, "strip period")
    # Square against positive headroom to compare a + b sqrt(c) to the cap.
    gap = Q(".00033283") - 330*ds
    require(gap > 0 and (factor*Q("1.70e-7"))**2*Q("2.501") < gap**2, "frozen numerator")
    require(Q(".00033283") < min(Q(".000979")*Q(".34"), Q(".000333")), "frozen derivative")
    for variation, s, c, e, eu, cap in (
            (factor, 29, ".34", "1.12e-9", "8e-8", ".00014"),
            (factor, 17, "1", "1e-11", "3e-11", "8e-8"),
            (95, 12, "1.98", "1e-11", "3e-11", "1.5e-8")):
        require(Q("1.415")**2 > 2, "root two")
        gap = Q(cap)*Q(c) - 330*s*Q(e)/Q(c) - Q("1.415")*s*Q(eu)/Q(".295")
        require(gap > 0 and (variation*Q(e))**2*s < gap**2, f"phase derivative S={s}")
    print("PASS frozen-period factors 488 and 95, DS < 6.11e-7, global < .000979, row 4 < .000333")


def residue():
    lam, pi = Q(".59029"), Q("3.1416")  # lower bound on lambda and classical upper bound on pi
    require(lam**2 < 4*(Q(".087112877324") - Q("1e-11")), "frequency")
    require(3*lam**2*Q(".957") > 1, "higher inverse")
    first, higher = Q("3.872e-5"), Q("2.36e-7")
    require((pi*Q("2.1e-6")/lam)**2*12 < first**2, "first residue")
    a = pi*Q("1.252")*Q(".957")*Q("1.7")*Q("8e-10")/(2*lam**2)
    require(a**2*12*86 < higher**2, "higher residue")
    require(first + higher < Q("3.896e-5") < Q(".00004"), "total residue")
    primal = sum(map(Q, (".0191", ".0030", ".0030", ".0037", ".0211", ".00034")))
    require(primal == Q(".05024") < Q(".060"), "primal residual")
    print("PASS first and higher residues, total < 3.896e-5, primal subtotal .05024 < .060")


if __name__ == "__main__":
    frozen()
    residue()
