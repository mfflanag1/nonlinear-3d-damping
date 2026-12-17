"""Exact exponent audit, including adversarial changes to the proof losses."""
from fractions import Fraction as F

alpha=F(19,20)
assert 1-3*alpha/2>-1
for k in (F(1),F(3,2),F(7,2)):
    edge=alpha*(k+2)
    far=min(2+alpha/2,2+alpha-F(2,k+2))
    assert min(edge,3,3*alpha)==F(57,20)
    assert far>F(9,4)
    print(f"k={k} edge={edge} far lower exponent={far}")
assert 2+F(4,5)-F(2,3)<F(9,4)
# Set u >= Q^-v, delta=Q^-z. Check near and low-angle tolerances.
v=F(1,10000)
z=F(1,30)
assert F(1,6)>2*z+v and z-3*v>F(1,50)>3*alpha*v
assert 1-F(1,20)>F(3,6)
assert min(F(3,2)-F(4,20),F(3,2)-F(5,40))>=1
assert 3*alpha/2>1 and alpha/2<1
print("Improvement exponent",3*alpha/2,"without the low rank estimate",alpha/2)
# A block satisfies integral h^2 <= S^-m, a radial strip is S^-n.
def max_error(m,n,source):
    h1=(1-m)/2
    trace=1-n*source
    average=h1+3*n/2
    path=1+(1-F(2,3)*(m+1)/2)
    # The path displacement is S times the integrated uniform error.
    derivative=1+path/2
    return max(trace,average,derivative)
assert max_error(F(23),F(6),F(1,2))==-2
assert max_error(F(22),F(6),F(1,2))>-2
assert max_error(F(23),F(6),F(1,3))>-2
def summation(p,m):
    return F(1,2)-p+max(F(0),1-2*p/(1+m))/2
p=F(24,25)
assert summation(p,F(23))==0
assert summation(p+F(1,10000),F(23))<0<summation(p-F(1,10000),F(23))
assert summation(p+F(1,10000),F(24))>0
print("PASS exponent ledger. Weaker density power, missing low rank gain, old strip and endpoint power fail.")
