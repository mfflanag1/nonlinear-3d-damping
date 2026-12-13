"""Rational jets for the normalized cubic Lane--Emden star."""
import sympy as S
from math import comb
x,y,z=S.symbols('x y z')
R=S.Rational
N=3
def jet(p,d):
    return sum(c*x**i*y**j*z**k for (i,j,k),c in
               S.Poly(p,x,y,z).terms() if i+j+k<=d)
def power(p,r,d):
    p0=p.subs({x:0,y:0,z:0})
    u=jet(p/p0-1,d)
    a=S.Integer(1)
    t=a
    for k in range(1,d+1):
        t=jet(t*u,d)
        a+=S.binomial(r,k)*t
    return S.expand(a*p0**r)
def az(p):
    # arcsine average of s^k on [x,y]
    return S.expand(sum(c*x**i*y**j*sum(
        R(comb(2*l,l)*comb(2*k-2*l,k-l),4**k)*x**l*y**(k-l)
        for l in range(k+1)) for (i,j,k),c in S.Poly(p,x,y,z).terms()))
Y=S.Integer(1)
for i in range(1,8):
    Y-=R(3,2*i*(2*i+1))*S.expand(Y**N).coeff(z,i-1)*z**i
print("Y",Y)
Q=-2*sum(Y.coeff(z,i+1)*x**a*y**b*z**(i-a-b)
         for i in range(7) for a in range(i+1) for b in range(i-a+1))
Z=power(Q,-R(1,2),6)
T=az(Z)
h=az(S.cancel((Z-Z.subs(z,0))/z))
D=jet(Q.subs(z,0)*h**2,5)
def coeff(p):
    u=jet(p/p.subs({x:0,y:0})-1,4)
    logu=0
    t=S.Integer(1)
    for i in range(1,5):
        t=jet(u*t,4)
        logu+=R((-1)**(i+1),i)*t
    g=S.Poly(logu-logu.xreplace({x:y,y:x}),x,y)
    return S.Matrix([g.coeff_monomial(x**i*y) for i in (2,3)])
A=coeff(Q.subs(z,x))
B=coeff(T.diff(x))
C=coeff(D+x*D.diff(x))
print('T_x/pi',T.diff(x).subs({x:0,y:0}), 'H1/pi',h.subs({x:0,y:0}))
print('columns Q T Delta')
print(S.Matrix.hstack(A,B,C))
for L in (B,C):
    d=S.Matrix.hstack(A,L).det()
    print('det',d,'decimal',float(d))
    assert d!=0
print("PASS independent loop effects for both foliations.")
