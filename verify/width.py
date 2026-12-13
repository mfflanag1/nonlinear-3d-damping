"""Vacuum proof. Generate both branches before imposing period constraints."""
import sympy as S
v,u,n,Z,B,C=S.symbols("v u n Z B C",positive=True)
def trunc(f):
    return S.series(f,v,0,5).removeO().expand()

def check(a,b):
    diff=S.factor(a-b)
    assert diff==0,diff

b=B*(1-Z*v/B+S.sqrt(1-2*Z*v/B))/2
check(b.subs(v,0),B)
check(b.diff(v).subs(v,0),-Z)
def residual(branch):
    bp=branch.diff(v)
    return branch.diff(v,2)-bp**3*(v/branch-1/bp)/(2*branch)
check(residual(b),0)
assert S.factor(b.subs(v,B*v).diff(v).subs(v,0)+Z)!=0
s=S.symbols('s')
F=2*s*(1-s/6+n*s**2/120-n*(8*n-5)*s**3/15120)
a=v/2
for i in [2,3,4]:
    a-=S.expand(F.subs(s,a)).coeff(v,i)*v**i/2
check(a.coeff(v,4),n**2/30240-11*n/24192+S.Rational(5,3456))
W=trunc((b-a)/B-S.sqrt(1-v/C))
C0=S.solve(W.coeff(v,1),C)[0]
B0=S.solve(W.coeff(v,2).subs(C,C0),B)[0]
check(C0,B/(1+2*Z))
check(B0,3*(1+4*Z+2*Z**2))
print('unscaled outer ODE exact, incorrect scale rejected, first two constraints exact')
expected={3:[[-44,-96,20,32,9],[-368,-2208,-3568,448,1716,848,129]],
          4:[[-8,-12,20,14,3],[-76,-456,-326,1736,1587,586,78]]}
for j in (3,4):
    pol=[]
    for k in (3,4):
        c=S.factor((B**k*W.coeff(v,k)).subs(C,C0).subs(B,B0).subs(n,j))
        p=S.Poly(S.primitive(c,Z)[1],Z)
        assert p.all_coeffs()==expected[j][k-3]
        f=p.set_modulus(7)
        assert f.degree()==p.degree()
        pol.append(f)
    f,g=pol[::-1]
    while not g.is_zero:
        f,g=g,f.rem(g)
        print('n',j,'remainder mod 7',g.all_coeffs())
    assert f.degree()==0
    assert S.resultant(*pol)!=0
print('PASS vacuum jets, both modular coprimality tests and scale control')
