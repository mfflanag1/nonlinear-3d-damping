"""Count signed inclusion-exclusion masks by graph components.
Use rational enclosures for the fifth-norm and repeated-index losses.
"""
from itertools import combinations,product
from fractions import Fraction as F
from collections import defaultdict
edges=list(combinations(range(5),2))
coefs=defaultdict(int)
for factors in product([0,1],repeat=len(edges)):
    if not any(factors): continue
    p=list(range(5))
    for (i,j),used in zip(edges,factors):
        if used:
            a,b=p[i],p[j]
            p=[a if x==b else x for x in p]
    coefs[tuple(p.index(y) for y in p)]+=(-1)**sum(factors)
C=[sum(abs(value) for p,value in coefs.items() if len(set(p))==5-r) for r in range(1,5)]
assert C==[10,35,50,24] and len(coefs)==51
print("equality partitions",len(coefs),"absolute coefficients",C)
def lower(logm,gaplog,exp,s,u):
    s,u=F(s),F(u)
    for upper,exactpow in ((s,-logm*(1-exp/4)),(u,-gaplog+(gaplog+logm)*exp/5)):
        assert upper**exactpow.denominator>F(2)**exactpow.numerator
    r=(1-u)**5-sum(c*s**k for k,c in enumerate(C,1))
    print("m=2^%d gap=P/2^%d exponent=%s lower %.8f"%(logm,logm+gaplog,exp,float(r)))
    return r
assert lower(4,5,F(1,32),'.0639','.0325')>F(5,100)
assert lower(24,72,F(27,8),'.07433','.00681')>F(8,1000)
def raw(m,h,b):
    s,u=2**(-m*(1-b/4)),2**(-h+(h+m)*b/5)
    return (1-u)**5-sum(c*s**k for k,c in enumerate(C,1))
assert raw(3,5,1/32)<0 and raw(23,69,27/8)<0
assert raw(37,148,3.5)>.5>raw(36,144,3.5)
assert (F(27,8)-3)/5>F(27,8)/50 and (F(1,32)-3)/5<F(1,32)/50
print("smaller subdivisions",round(raw(3,5,1/32),5),round(raw(23,69,27/8),5))
# Compute scaling at the matched core and at the new core separately.
for i in range(1,41):
    d=F(1,2**(6*i))
    H=F(1,2**i)
    a=H*F(1,2**(3*i))
    N=d**-2
    s=d/F(2**i)
    assert N**2*s**3>=1 and N*s*s<=1
    assert (H*s**3)**2*N==(a/N)**2
    assert (N*s*s*H)**3==a*a*H
print("PASS exact combinatorics, scale margins, wrong scale and rescaled work")
