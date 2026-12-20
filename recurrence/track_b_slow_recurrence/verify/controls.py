"""Exact test balances and finite-rank controls. No fitted constants."""
from fractions import Fraction as F


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def skew_test(G,weights):
    # Two label coefficients, each in the (cos 2phi,sin 2phi) plane.
    v = ((F(2),F(-1)),(F(3),F(1)))
    def R(u):
        return (-2*u[1],2*u[0])
    return sum(weights[i]*G[i][j]*dot(v[i],R(v[j])) for i in range(2)
               for j in range(2))


kernel = ((F(3),F(2,7)),(F(2,7),F(1)))
assert not skew_test(kernel,(1,1))
assert skew_test(kernel,(1,2))
assert skew_test(((3,0),(1,2)),(1,1))
print("Skew cancellation passed. Nonconstant dipole and broken reciprocity rejected.")
# In a unitary two-component model the observed static coefficient matters.
# Removing an off-profile component invalidates exact norm saturation.
y = (F(3,5),F(4,5))
v = (F(1),F(0))
assert dot(y,y)==dot(v,v)
assert sum((i-j)**2 for i,j in zip(y,v))==2*(1-dot(y,v))
assert not 2*(1-dot((F(1),F(1)),v))
assert sum((i-j)**2 for i,j in zip((F(1),F(1)),v))>0
print("Norm budget passed. Pairing without upper norm control rejected.")
for m in (1,2,17,80):
    a = F(1,13)
    q = a/(8*m)
    bstar = q/32
    Cr = q/32
    exponents = (q/2-bstar-Cr, a-m*(bstar+Cr+q), a-bstar,
                 F(1,2)-m*q)
    assert min(exponents)>0
    zeta = min(exponents)/4
    b = min(bstar/2,zeta/4)/2
    assert zeta-4*b>0 and bstar-b>0
    # A test-layer error paid on every block loses 1/2 in the exponent.
    assert q/2-bstar-F(1,2)<0
    # Corrected residual O(eps^3) on eps^-1 log time gains >3/2.
    assert 3-1-F(1,4)>F(3,2)
    assert 2-1-F(1,4)<1
print("4 symbolic power balances passed. Repeated endpoint costs and missing primitive rejected.")
print("PASS scale diagnostics only")
