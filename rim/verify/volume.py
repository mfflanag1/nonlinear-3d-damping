"""Rational enclosures on a whole action interval and a separate area
quadrature with numerical turning point search. No VP simulation.
"""
from fractions import Fraction as Q
from math import isqrt,pi,sqrt
from scipy.integrate import quad
from scipy.optimize import brentq

def lo(x):
    s=10**12
    a=Q(isqrt(x.numerator*s*s//x.denominator),s)
    assert a**2<=x<(a+Q(1,s))**2
    return a

left,right=Q('.954'),Q('.9998')
a,b=Q('1.899999'),Q('1.900001')
c=Q('2.033')
def cap(r):
    return 3-r**2-Q('.001')-b/r**2
assert cap(left)>0 and cap(right)>Q('.098')
initial=Q(4,3)*(right-left)*lo(Q('.098'))
upper=Q(44,7)*(c/lo(2*c-b)-lo(a))
print("ell",a,b,"chord lower %.10f available upper %.10f"%
      (initial,upper))
assert initial>Q('.019') and upper<Q('.0187')
def check(L,C):
    def V(r):return -1/r+L/(2*r*r)
    e=V(C)
    r0=brentq(lambda r:V(r)-e,.15,L,xtol=1e-14)
    area=quad(lambda r:2*sqrt(max(0,2*(e-V(r)))),r0,C,epsabs=1.e-12)[0]
    exact=2*pi*(C/sqrt(2*C-L)-sqrt(L))
    init=quad(lambda r:2*sqrt(2.999-r*r-L/r**2),float(left),float(right),
              epsabs=1.e-12)[0]
    print("L %.6f c %.3f direct %.10f exact error %+.1e initial %.10f margin %+.7f"%
          (L,C,area,area-exact,init,init-area))
    assert abs(area-exact)<1.e-10
    return init-area
for l in (float(a),1.9,float(b)):
    assert check(l,float(c))>0
    assert check(l,2.06)<0
print("PASS phase-volume inequalities and larger-radius negative control.")
