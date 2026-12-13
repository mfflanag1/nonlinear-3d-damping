"""Independent Taylor inversion and rational Lane-Emden barrier checks."""
import sympy as s
r,t,x=s.symbols('r t x')
a,b,c,n=s.symbols('a b c n',positive=True)
m=s.Function('m')(r)
force=m/r**2-1/r**3
jets={m:1,m.diff(r):a,m.diff(r,2):2*a+b,m.diff(r,3):2*a+4*b+c,r:1}
A,B,C=[s.diff(force,r,j).subs(jets,simultaneous=True).expand() for j in (1,2,3)]
print("effective potential derivatives at unit radius and mass:",A,B,C)
u,v,z=s.symbols('u v z')
y=z/s.sqrt(A)+u*z**2+v*z**3
err=s.expand(A*y**2+B*y**3/3+C*y**4/12-z**2)
ans=s.solve([err.coeff(z,3),err.coeff(z,4)],(u,v),dict=True)[0]
num=s.cancel(ans[v]*72*A**s.Rational(7,2))
assert s.simplify(num-5*B**2+3*A*C)==0
expr=num.subs(c,(n-1)*b**2/(n*a)+(a-2)*b)
assert s.cancel(expr-(4*(3-a)*(6+a)-(3*a*a+11*a+48)*b+(5-3*(1+a)*(n-1)/(n*a))*b*b))==0
assert s.cancel(expr.subs(b,-a*t)-(4*(3-a)*(6+a)+48*a*t-s.Rational(12,5)*a*t*t)
                -((3*a*a+11*a)*a*t+(2+3/n)*a*a*t*t+(3/n-s.Rational(3,5))*a*t*t))==0
print("inverse cubic numerator",num.expand())
bar=1+t/5+3*t**2/100+t**3/250+t**4/5000
def residual(D):
    return s.expand(D*((t-3)*D+3)-t*D.diff(t)*(3+(2*t/5-1)*D))
F=residual(bar)
coef=s.cancel((1+x)**9*F.subs(t,8*x/(1+x))).expand()
assert coef.coeff(x,1)==coef.coeff(x,0)==0 and s.degree(coef,x)==9
print("barrier residual:",F)
print("transformed coefficients:",[coef.coeff(x,i) for i in range(2,10)])
assert all(coef.coeff(x,i)>b0 for i,b0 in enumerate([1,16,72,194,318,294,124,8],2))
a0=s.Rational(27,64)
g=4*(3-a0)*(6+a0)-s.Rational(12,5)*27
assert 192/bar.subs(t,8)<27 and 1+a0-s.Rational(8,5)<0 and g>0
neg=192/(bar-t**4/5000).subs(t,8)
print("high-t margin",g,"entry",192/bar.subs(t,8),"cubic entry",neg)
assert neg>27
print("PASS exact Taylor inversion, polynomial comparison and failed lower-degree control.")
