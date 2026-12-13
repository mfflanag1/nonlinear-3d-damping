"""Exact integration of the observed degree-three component for radial
Dirichlet optimizers times solid harmonics. No exterior norm or Bessel
calculation is used. Source limits are H^1_0, as in the sharpness proof.
"""
import sympy as s
import itertools
from functools import lru_cache
x,y,z=s.symbols('x y z',real=True)
X=(x,y,z)
R=x*x+y*y+z*z
inds=list(itertools.combinations_with_replacement(range(3),3))
def df(j):return s.factorial2(j)
@lru_cache(None)
def avg(a):
    if any(i%2 for i in a):return s.S.Zero
    return s.prod(df(i-1) for i in a)/df(sum(a)+1)
def ball(poly):
    return sum(c*avg(a)/(sum(a)+3) for a,c in s.Poly(poly,*X).terms())
def add(a,b):return tuple(i+j for i,j in zip(a,b))
powers=[tuple(m.count(i) for i in range(3)) for m in inds]
unit=[(1,0,0),(0,1,0),(0,0,1)]
gram=s.Matrix([[avg(add(a,b)) for a in powers] for b in powers])
lin=s.Matrix([[avg(add(a,b)) for a in powers] for b in unit])
# Subtract the linear least-squares fit on the velocity sphere.
high=gram-3*lin.T*lin
assert high.rank()==7
def lap(V):return sum(s.diff(V,t,2) for t in X)
def test(V):
    h=lap(V)
    den=sum(ball(s.diff(h,t)**2) for t in X)
    C=s.Matrix([s.diff(V,*(X[j] for j in m))*s.factorial(3)/
                s.prod(s.factorial(i) for i in p) for m,p in zip(inds,powers)])
    M=s.Matrix(10,10,lambda i,j:ball(C[i]*C[j]) if C[i] and C[j] else 0)
    values=[s.Rational(35,2)*s.trace(G*M)/den for G in [high,gram]]
    return values
for l in range(6):
    H=s.expand((x+s.I*y)**l).as_real_imag()[0]
    assert s.expand(lap(H))==0
    B=s.Rational(1,4*l+6)
    C=-s.Rational(1,8*l+20)
    A=-B-C-(2*B+4*C)/(2*l+1)
    V=s.expand((A+B*R+C*R**2)*H)
    assert s.expand(lap(V)-(1-R)*H)==0
    low,wrong=test(V)
    target=s.Rational(2,5)-s.prod(s.Rational(l+j,2*l+2*j-1) for j in [1,2,3])
    print("degree",l,"ratio",low,"raw cubic",wrong)
    assert low==target and wrong>low
upper,wrong=test(s.expand((1-R)**4*x*y))
assert upper==s.Rational(2,5)
print("compact potential ratio",upper)
print("PASS exact angular projection, sharp ratios and unprojected control.")
