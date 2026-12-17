"""Test near-circle ambiguity with ordered assignments solved by linear programming.
For full occupancy, optimizing the signed inversion integral over permutations
is a rearrangement of one score function. Compare exact assignment costs for
three scales of a nonmonotone kernel. Removing the cubic allowance must fail.
"""
import numpy as np
from scipy.optimize import linear_sum_assignment

def extremal(n,d):
    x = (np.arange(n)+.5)/n
    # Twist 1-d/(x+d/8) violates globally positive twist on a small band.
    sig = x-d*np.log(x+d/8)
    mat = x[:,None]*sig[None,:]
    rows,order = linear_sum_assignment(mat,maximize=True)
    assert np.array_equal(rows,np.arange(n))
    ranks = np.zeros(n)
    ranks[order] = x
    F = np.arange(1,n)/n
    bx = np.cumsum(ranks)[:-1]/n-.5*F**2
    signed = bx@np.diff(sig)
    uns = bx.sum()/n
    alternative = np.dot(sig,x-ranks)/n
    assert abs(alternative-signed)<2e-14 and uns>0 and signed<0
    # Dropping the negative layer falsely charges the optimizer.
    control = bx@np.maximum(np.diff(sig),0)
    assert control>=0 and signed<-.01*d**3
    print(f"d={d:.5f} optimizer_cost={signed:.7g} unsigned={uns:.7g} clipped={control:.6g} cost/d^3={signed/d**3:.5f}")
    return signed/d**3
r = [extremal(384,d) for d in (.16,.08,.04)]
assert np.ptp(r)<.03
print("PASS small circular reversal. Enforcing a positive cost without a remainder fails.")
