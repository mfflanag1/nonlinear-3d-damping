"""Exact finite algebra for the slope inequality. Uses no numerical star profile.
Run the independent verifier (direct.py) as a check from different expressions.
"""
import sympy as s
x,a,W,N,y,g=s.symbols('x a W N y g')
v=x+s.Rational(1,2)
p=(s.Rational(3,4)+x-a*x*x)/v**2
dx=x*(1+(1+a)*x)
dp=p*(v*(3-p)-W)
da=s.factor((dp-s.diff(p,x)*dx)/s.diff(p,a))
dW=W+W**2/N
B=s.factor(s.Rational(1,2)+v*(2-p))
def D(expr):
 return s.factor(s.diff(expr,x)*dx+s.diff(expr,a)*da+s.diff(expr,W)*dW)
L=1+(1+a)*x
Wg=s.factor(s.solve(da-x*g,W)[0])
DG=s.factor(D(da/x).subs(W,Wg))
A0=s.symbols('A0')
n=s.solve(s.limit(DG*x,x,0).subs(a,A0),N)[0]
DGn=s.factor(DG.subs(N,n))

R=s.Rational
floor=(6*x+5-4*a**2*x**2-6*a**2*x-12*a*x**2-16*a*x-9*a)
top=3*(A0-a)/x+R(3,4)-R(4,5)*x/(1+2*x)
bottom=3*(A0-a)/x-2
def inward(h):
 return s.factor((s.diff(h,x)*dx+s.diff(h,a)*x*h-DGn.subs(g,h))*(200*(1+2*x)**2*(3+4*x-4*a*x*x)))
from math import comb
def require(value,msg):
    if not value:
        raise ArithmeticError(msg)
require(n==200/(63*A0+5),'center parameter')
g0=s.factor(s.solve(s.limit(DGn.subs(a,A0+g*x),x,0),g)[0])
require(s.cancel(g0-(243*A0**2+30*A0-305)/540)==0,'central slope')
print('N and g(0)',n,g0)
print('B',B)
print('g lower estimate after dividing by x',s.factor(floor/(3*x*(2*x+1))))
require(s.cancel(da.subs(W,v*(3-p)*R(5,3))-floor/(3*(2*x+1)))==0,'floor')
require(s.cancel(floor.subs(a,1/(2*(1+x)))-(2*x+1)**2/(2*(1+x)**2))==0,'a lower')
print('DB-B+2B^2/3 lower, divided by x^2',
      s.factor((D(B)-B+R(2,3)*B**2).subs(W,v*(3-p)*R(5,3))/x**2))
targetB=((20*x**2+12*x)*a**2+(68*x**2+60*x+15)*a+
         (12*x**2+6*x)*g+56*x**2+72*x+21)/(3*(1+2*x)**2)
targetA=2*a**2+a+g
require(s.cancel((D(B)-B+R(2,3)*B**2).subs(W,Wg)/x**2-targetB)==0,
        'T expression')
require(s.cancel((D(a*x)-a*x+(a*x)**2).subs(W,Wg)/x**2-targetA)==0,
        'A expression')
Tfloor=(12*a*a*x*x+44*a*x*x+28*a*x-3*a+56*x*x+84*x+31)/(3*(1+2*x)**2)
require(s.cancel(targetB.subs(g,floor/(3*x*(2*x+1)))-Tfloor)==0,'T floor')
print('PASS both unaveraged identities and substitution of the lower bound')
e,b,c=s.symbols('e b c')
i=R(4,5)*e
j=R(5,9)+R(40,63)*c
q=R(7,5)
def certify(name,F,sub,degree,want):
    h0=s.Poly(s.expand(F),x,a,A0)
    require(h0.degree_list()==(5,4,3),'base degree')
    if name=='upper-large':
        out=s.Poly(0,e,b,c,domain=s.QQ)
        for (i1,i2,i3),cc in h0.terms():
            xe=s.Poly((4+e)**i1*(5-5*e)**(5-i1),e,b,c,domain=s.QQ)
            ab=s.Poly(((1-b)*(5-5*e)+2*(9-4*e)*q*b)**i2*
                      (2*(9-4*e))**(4-i2),e,b,c,domain=s.QQ)
            out+=xe*ab*s.Poly(j**i3,e,b,c,domain=s.QQ)*cc
    else:
        out=s.Poly(s.expand(F).subs(sub,simultaneous=True),e,b,c,domain=s.QQ)
    require(out.degree_list()==degree,'box degree')
    ni,nj,nk=degree
    coeff={}
    for X in range(ni+1):
        for Y in range(nj+1):
            for Z in range(nk+1):
                num=sum(v*comb(ni-I,X-I)*comb(nj-J,Y-J)*comb(nk-K,Z-K)
                        for (I,J,K),v in out.terms() if I<=X and J<=Y and K<=Z)
                coeff[X,Y,Z]=s.Rational(num,comb(ni,X)*comb(nj,Y)*comb(nk,Z))
    minimum=min(coeff.values())
    require(minimum==want and minimum>0, name)
    print(name, degree,len(coeff),minimum,min(coeff,key=coeff.get))
    print('lower bounds by first index',[int(min(v for (I,J,K),v in coeff.items() if I==t)) for t in range(ni+1)])
    return coeff
data=[certify('lower',-inward(bottom),{x:i,a:q*b,A0:j},(5,4,3),R(1982,3)),
      certify('upper-small',inward(top),{x:i,a:(j-i/2)*(1-b)+q*b,A0:j},(9,4,5),R(25625,49)),
      certify('upper-large',inward(top),{},(9,4,3),7350000000)]
print('PASS 620 exact coefficients, central, floor and local slope identities')
