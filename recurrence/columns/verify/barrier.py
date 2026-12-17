"""Symbolic audit of both differential inequalities and the finite-part sign."""
import sympy as s
v,u,z,n,g,r,x,m=s.symbols('v mu z nu G r x m',positive=True)
F=s.Matrix([v*(u-1-v),u*(3-u-z),z*(u-1+z/n)])
def rate(expr):
    return (s.Matrix([expr]).jacobian([v,u,z])*F)[0]
D=u-3+3*z/5
G=v+v**2/4-u
rhs=-(u-z/5)*D+s.Rational(3,5)*(1/n-s.Rational(1,5))*z**2
err=s.factor(rate(D)-rhs)
wrong=s.factor(rate(D)-rhs-(-2*z/5)*D)
print("first identity residual",err,"wrong damping residual",wrong)
assert err==0 and wrong!=0
bar=v*(1+v/2)*(u-1-v)+s.Rational(2,3)*u*(3-u)
assert s.factor(rate(G)-bar-s.Rational(5,3)*u*D)==0
a=s.expand(bar.subs(u,v+v**2/4-g))
h=s.factor(a.subs(g,0))
c=s.factor((h-a)/g)
print("forcing for G",h,"central damping",c.subs({v:2,g:0}))
assert s.factor(h-v*(2-v)**2*(v+3)/12)==0
assert c.subs({v:2,g:0})==2
def dx(a):
    return s.diff(a,x)+s.diff(a,r)*r**2/m+s.diff(a,m)*r*u
curv=dx(dx(s.sqrt(x)/r))
# d m/dx = r mu. Verify after replacing m by v*r*x.
assert s.simplify((x**s.Rational(3,2)*curv).subs(m,v*r*x)+G/(r*v**2))==0
t=s.Symbol("t",positive=True)
u0=t/6-n*t**2/120+n*(8*n-5)*t**3/15120
vv=s.series(2*t*u0.diff(t)/u0,t,0,3).removeO()
uu=s.series(t*(1-u0)**n/(2*t*u0.diff(t)),t,0,3).removeO()
assert s.simplify(s.series(G.subs({v:vv,u:uu}),t,0,3).removeO()-t**2*n*(40-n)/5040)==0
# A curvature monomial q(x)=x^d gives two beta integrals.
for d in range(2,12):
    B=lambda a,b:s.gamma(a)*s.gamma(b)/s.gamma(a+b)
    A=s.Rational(1,2)
    direct=(A-d)*(d-1)*B(d-A,A)
    after=-d*(d-1)*B(d+A,A)
    assert s.simplify(direct-after)==0
    assert s.simplify(direct+d*(d-1)*B(d+1+A,A))!=0
print("PASS both radial barriers, wrong-coefficient check, central series, curvature identity and ten Abel weights")
