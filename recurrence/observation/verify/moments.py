"""Recurrence in the surface moment argument. Use direct convolution,
including a parameter where the second coefficient is zero."""
from fractions import Fraction as F
from math import comb
import numpy as np

a = [F(comb(2*i, i),4**i) for i in range(85)]
for v in (F(4,5), F(7,5), F(19,10), F(13,10)):
    old = 0
    zeros = []
    rejects = 0
    for j in range(1,len(a)):
        h = sum(a[u]*a[j-u]/(u-v) for u in range(1,j+1))
        assert (j-v)*h==(j-v-F(1,2))*old+a[j]/(2*j-1)
        rejects += (j-v)*h!=(j-v-F(1,2))*old-a[j]/(2*j-1)
        if h==0:
            zeros.append(j)
        old = h
    print("nu", v, "zeros", zeros, "last", f"{float(h):.8f}", "wrong-sign failures", rejects)
    assert rejects==84 and len(zeros)<=1
    if v==F(7,5):
        assert zeros==[2]

# Extract simultaneous Q and angular momentum moments for an atomic
# signed test with repeated values of Q. Dropping angular moments
# hides the first pair. Dropping Q dependence hides a different pair.
Q = np.array([1.,1.,1.45,1.45])
L = np.array([.3,.7,.3,.7])
weights = np.array([1.,-1.,-.75,.75])
H = np.array([L**i * Q**(-j-1-i) for i in (0,1) for j in (3,4)])
data = H @ weights
assert max(abs(data[:2])) < 1.e-14 and abs(data[2])>.15
assert np.linalg.matrix_rank(H)==4
assert np.linalg.matrix_rank(H[:2])==2
assert np.linalg.matrix_rank(H[[0,2]])==2
print(f"full rank 4, Q alone rank 2, joint recovery error {max(abs(np.linalg.solve(H,data)-weights)):.2g}")
print("PASS exact binomial recurrence including a vanished coefficient, two lost-rank controls")
