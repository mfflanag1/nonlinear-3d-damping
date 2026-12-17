"""Tiny shared harness for the independent audit tests.

Every check is a (name, bool) pair.  A *claim* must evaluate True; a *negative
control* deliberately drops a hypothesis / flips a sign / perturbs an exponent
and must evaluate False (i.e. the check must be able to fail).  The script
exits non-zero if any claim fails or any negative control unexpectedly passes.
"""
import sys

_results = []


def claim(name, ok, detail=""):
    _results.append(("CLAIM", name, bool(ok), detail))


def control(name, ok, detail=""):
    """ok is the value of the SAME test under a broken hypothesis; must be False."""
    _results.append(("NEGCTRL", name, bool(ok), detail))


def finish(title):
    bad = 0
    for kind, name, ok, detail in _results:
        if kind == "CLAIM":
            status = "PASS" if ok else "FAIL"
            bad += (not ok)
        else:
            status = "PASS(control fails as required)" if not ok else "FAIL(control did not fail)"
            bad += ok
        print(f"[{kind}] {status}: {name}" + (f"  | {detail}" if detail else ""))
    n_c = sum(1 for r in _results if r[0] == "CLAIM")
    n_n = len(_results) - n_c
    print(f"SUMMARY {title}: {n_c} claims, {n_n} negative controls, {bad} problems")
    sys.exit(1 if bad else 0)
