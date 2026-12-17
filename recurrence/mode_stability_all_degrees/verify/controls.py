"""Exact Friedrichs test and deliberately faulty alternatives."""

from fractions import Fraction as Q


def require(ok, why):
    if not ok:
        raise AssertionError(why)


def fails(fn, name):
    try:
        fn()
    except AssertionError as e:
        print("EXPECTED FAILURE", name, "-", e)
        return
    raise RuntimeError("mutant survived: " + name)


def check_embedded(shift=Q(0), force_exclusion=False):
    # H = M_x - |f><f| on (0,2), f=x-a. g=1. a=1/2.
    a = Q(1, 2)
    trace = lambda x: x - a + shift
    require(trace(a) == 0, "resonance numerator nonzero")
    if force_exclusion:
        require(False, "rule discarded every frequency in the band")
    # The quotient is exactly one and the integral of f*g is one.
    integral = Q(2) - 2 * a + 2 * shift
    require(integral == 1, "closure")
    for x in (Q(0), a, Q(2)):
        require(x - trace(x) * integral == a, "affine eigenidentity")
    return True


def trace_test(fn):
    # A nonzero constant trace makes the quotient non-square-integrable.
    require(not fn(Q(1, 7)), "accepted a pole with nonzero trace")


if __name__ == "__main__":
    require(check_embedded(), "missed eigenvalue")
    print("PASS exact embedded eigenvector g=1 at a=1/2 with norm squared 2")
    fails(lambda: check_embedded(Q(1, 7)), "perturbed numerator")
    fails(lambda: check_embedded(force_exclusion=True), "discard entire continuum")
    trace_test(lambda t: t == 0)
    fails(lambda: trace_test(lambda t: True), "disabled trace guard")
