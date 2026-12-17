"""Exact arithmetic for the competing powers, plus direct sums over geometries."""
from fractions import Fraction as F
from itertools import product
import math
eps=F(1,10000)
alpha=F(2,5)
beta=F(12,25)
# A_* absorption, normalized T/s = v^-2 R sqrt(p) g
margins=[]
for r,v,p in product((1-eps,1+eps),(F(0),eps),(F(0),F(1,1000))):
    mid=(r*(3*alpha-1)/2-2*v*alpha)/(1-alpha)-p
    short=r*(beta-7*(1-beta)/8)-2*v*beta-p
    margins.extend((mid,short))
print('endpoint absorption min',min(margins))
assert min(margins)>F(1,50)
assert (F(9,20)-7*(1-F(9,20))/8)<0   # using a smaller short exponent fails
# Hot sources, no ceiling. Compute separately from the time scales.
h=F(1,1000)
def hot(p,r):
    bad=3-5*h-2*p-5*r/2
    first=3+p-3*r
    pairs=F(3,2)-h-r
    return [bad,first,pairs,h]
for r in [1-eps,1+eps]:
    a=hot(F(1,8),r)
    print('hot ',r,'pre-sum',*(str(x) for x in a),'net',min(a)-2*eps)
    assert min(a)-2*eps>0
    assert min(hot(F(1,3),r))<0
# Enumerate breakpoints in log L/log(1/m). Test all four middle powers,
# both exterior estimates and the simple ball bound at the other endpoint.
def exponents(a,b):
    # a = log L/log(1/m); b = log(lambda)/log(m)
    return [a-b/2,F(1,3)-2*b/3,F(1,2)-2*a+b/2,1-2*a]
end=F(4,15)
p=exponents(end,3*end-F(2,5))
print('four exponents at outer transition',*(str(x) for x in p))
assert min(p)==end/4==F(1,15)
assert min(exponents(end,F(1,2)))<F(1,15)
# Directly sum a competing bound for every shell over a broad time range.
# The control replaces the separated-pair incidence count by the single-hit
# estimate using only the square root of total area.
def simulate(j):
    m=2.**(-j)
    good=[]; bad=[]
    for i in range(-3*j,3*j):
        L=2.**(.5*i)
        outer=min(L*L,L**(-.25))
        if L<m**(1/30) or L>m**(-4/15):
            good.append(outer); bad.append(outer)
            continue
        layer=min(1.,m**(-.4)/L**3)
        smooth=1/(L*math.sqrt(layer)) if layer<1. else 0.
        block=(m*layer)**(2/3)*L*L
        g=L**(-3)
        unit=L*L
        rest=smooth+unit*(math.sqrt(m*layer)+m+g/layer*math.sqrt(block)+math.sqrt(g)*block**.75)
        good.append(min(outer,rest+unit*m/block))
        bad.append(min(outer,rest+unit*math.sqrt(m*layer/block)))
    return math.fsum(good)*2**(j/15),math.fsum(bad)*2**(j/15)
for j in (60,120,240,360,480):
    f,c=simulate(j)
    print(f'j={j} normalized sum={f:.4f} alternative={c:.4f}')
    assert f<80.
print('PASS short, fast-source and work powers with failing exponent controls')
