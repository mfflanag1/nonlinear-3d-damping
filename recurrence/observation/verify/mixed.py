"""Global extrema of affine timing phases, computed with rational numbers."""
from fractions import Fraction as F

counts = {1: 0, -1: 0}
swapped = {1: 0, -1: 0}
margins = {1: 1000, -1: 1000}
beyond = 0
for m in range(1, 7):
    for n in list(range(m+1, m+7))+[100*m]:
        d0 = 1+F(m, n)
        d = (d0+2)/2
        d2 = (d+d0)/2
        step = (d2-d0)/(10*(n+1))
        d1 = d0+step
        low, high = d0-step/2, d0+step/2
        assert n*(d1-low)<min(1, d2-d1)/2
        assert n*low-(n-m)*d1 > 0
        for sign in (1, -1):
            for q in range(1, 513):
                p = q+n+sign*m
                sp, uq = d1*(1-F(m,p)), d2*(1-F(m,q))
                if sign < 0 and uq > d1:
                    # Entire range has to be tested in this case.
                    beyond += 1
                    continue
                if sign > 0:
                    extremum = -(n*high - p*max(1,sp) + q*d1)
                    s, u = (n*d0 + q*d0)/p, d0
                    wrong = u >= uq and s < sp
                else:
                    extremum = n*low - p*d1 + q*max(1,uq)
                    s, u = d0, (p*d0-n*d0)/q
                    wrong = s >= sp and (u < uq or q <= m)
                counts[sign] += 1
                margins[sign] = min(margins[sign], extremum/step)
                assert extremum > 0
                if min(s,u)>1 and max(s,u)<=d0 and wrong:
                    assert n*d0-p*s+q*u == 0
                    swapped[sign] += 1
for sign in (1,-1):
    print("sign", sign, "nonempty", counts[sign], "min gap/step", margins[sign],
          "wrong-input exact resonances", swapped[sign])
    assert swapped[sign] > 50
assert beyond > 50
print("upper cutoff needed on entire range", beyond)
print("PASS mixed timing with distinct margins and exact resonances if the wrong input is constrained")
