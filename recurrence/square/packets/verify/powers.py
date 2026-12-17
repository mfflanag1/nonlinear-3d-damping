"""Exact comparisons at the cutoffs. Optimize the block size by
intersecting all linear constraints, independently of the prescribed size."""
from fractions import Fraction as F
from itertools import combinations
def optimize(c,t,duplicate=False):
    # Work through the three exponents before selecting a block.
    lines=[(F(1,2)+t,F(5,2)),(F(5,6),F(-1,2)),((1+c)/3,-c)]
    if duplicate:
        # A separate absolute sum on the second time would require
        # eps*N/H**2 small and one extra inverse H on the linear terms.
        lines=[lines[0],(F(5,6),-F(3,2)),((1+c)/3,-2*c-1)]
    candidates=[F(0),F(1,3)]
    for (a,b),(d,e) in combinations(lines,2):
        candidates.append((a-d)/(e-b))
    return max((min(a+b*x for a,b in lines)+t-F(1,2),x)
               for x in candidates if 0<=x<=F(1,3))
for c,expected in [(F(3,2),(F(1,11),F(7,33),F(51,22))),
                   (F(2),(F(1,21),F(4,21),F(42,19)))]:
    for n in range(1001):
        t=F(n,3000)
        beta,a=optimize(c,t)
        assert a==(F(1,3)-t)/(7-2*c)
        assert beta==2*t+F(5,2)*a
        assert a<=F(1,9) and 0<=beta<=F(2,3)
        if n<1000:
            assert optimize(c,t,True)[0]<beta
    b0=optimize(c,F(0))[0]
    r,p,k=expected
    for target,threshold in [(F(1,3),r),(F(1,2),p)]:
        for h in [-1,0,1]:
            v=optimize(c,threshold+F(h,100000))[0]
            assert (v>target)-(v<target)==h
    for h in [-1,0,1]:
        u=k+F(h,100000)
        lower=1/(2*u-3)
        upper=2*b0/(3-u)
        assert (upper>lower)-(upper<lower)==h
    print("tail %s regular %s peak %s index %s at square beta %s, double count %s"%
          (c,r,p,k,b0,optimize(c,F(0),True)[0]))
print("PASS 2002 exact block optimizations, strict boundary signs and duplicate-loss control")
