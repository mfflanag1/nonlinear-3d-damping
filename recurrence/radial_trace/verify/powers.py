"""Exact checks of the three balances and log losses used in the proof."""
from fractions import Fraction as F
import math
# R=dL, P=sqrt(R)/d. Each tuple is (d, L, X), X=d^(5/2+2b)/mass.
for b in (0,1):
    def cost(d,L):
        R=d+L
        P=(R-d*2)/2
        return (-L/4+R*F(3,8),-L/4-P*F(3,8),
                -L/4+((2*b+2)*R-P-(F(5,2)+2*b)*d)/8)
    # Work in additive exponents.
    assert cost(F(1),F(0))==(F(3,8),F(3,16),0)
    assert cost(F(0),F(1))==(F(1,8),-F(7,16),F(b,4)-F(1,16))
    a=F(1,13)
    assert cost(F(1),a)[1]==2*a
    j=[F(2,33),-F(2,7)][b]
    out=F(1,8)+cost(F(0),j)[2]
    assert out==[2*j,-j/4][b]
    print(f"phase dimension {2+4*b} floor d^{2*a} tail X^{out} volume N^-{(F(5,2)+2*b)/2}")
# Outer annulus sum, block replacement, powers of u and nonlinear controls.
assert F(3,4)-2*F(1,8)==F(1,2)
assert 2-F(2,10)-F(2,30)==F(26,15)
u=[4,F(11,3),F(10,3),F(7,3),F(4,3)]
assert all(u[i]<u[k]+u[i-k]-F(4,3) for i in range(2,5) for k in range(1,i))
assert F(4,3)+F(1,3)+F(4,3)==3
# Scaling comparison for suprema of dyadic envelopes. The K^-1 control
# should fail to be summable even when the annular signal vanishes identically.
for n in (100,1000,10000):
    def total(beta):
        return sum((math.log(2+j)/(1+j))**beta for j in range(n,2*n))
    good,bad=total(1.5),total(1.)
    print(f"j={n:5d} to {2*n-1:5d} signed sum {good:.5f} first-order control {bad:.5f}")
    if n>100:
        assert good<last[0] and bad>last[1]
    last=good,bad
# Omitting P in the pair count breaks the d exponent.
without_P=((2+2*b)-(F(5,2)+2*b))/8
assert without_P==-F(1,16) and cost(F(1),F(0))[2]==0
print("PASS rational balances, annulus, block, nonlinear controls and first-order log loss")
