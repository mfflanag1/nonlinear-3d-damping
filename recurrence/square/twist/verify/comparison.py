"""Exact identities in s, with h varying along a fixed energy shell."""
import sympy as S
m,h,t,z,g,s,k=S.symbols('m h t z g s k')

def ds(e):
    rate={m:m*(3-m-t),t:t*(m-1+t*z),h:-2-(m-1)*h,g:(m-1)*g,s:2*s}
    return S.factor(sum(a*e.diff(v) for v,a in rate.items())/(2*s))

def check(a,b):
    diff=S.factor(a-b)
    assert diff==0, diff

A=h*g
F=s*A
f=-ds(F)
f1=ds(f)
f2=ds(f1)
f3=ds(f2)
check(f,g-A)
check(f1,(1+m)*g/(2*s))
check(f2,-g*(m*t-m+3)/(4*s**2))
check(s*f3+4*f2,-g*(m*t*(m+6-(1-z)*t)+3*(3-m))/(8*s**2))
D=S.factor(A*f1-ds(A)*f)
D1=ds(D)
D2=ds(D1)
J=S.factor(ds(A)*f2-ds(ds(A))*f1)
d=t-3+m
check(J,g**2*m*d/(4*s**3))
check(D1,-g**2*(h*m*t+h*m-3*h-2*m+6)/(4*s**2))
print('mass jets, fourth derivative and Wronskians exact')
G=S.factor(3*f1*D-f*D1)
N=S.factor(A*D1-3*ds(A)*D)
P=S.factor(9*J*D+3*D2*D-5*D1**2)
check(ds(N)*G-N*ds(G),D*P)
V=F+f**2*(A+k*f)/(2*D)
check(ds(V),f**2*(k*G-N)/(2*D**2))
check((N/G).subs(h,1),(7*m+3-m*t)/(3*(m+1)**2))
x=1/h
q=m+2*x-1
check(-q*q*g*N/D**2,m*d+2*m*q-3*q**2)
check(q*q*g*(G-N)/D**2,m*x*(3*m+t+4*x-5))
W=-5*m*d**2/q+(7*m+9*t-21)*q-2*m**2-2*m*t+3*m-3*t**2*z+3*t**2-9*t+9
check(16*s**4*x*x*P/(m*g**4*q),W)
L=-5*m*d**2/q+(7*m+6*t-21)*q-2*m**2+m*t+3*m+3*t**2-12*t+9
check(W-L,3*t*(2*x-z*t))
print('V derivative, tangent, root test and full polynomial exact')
u,y=S.symbols('lambda eta')
R=y*(3*y-2)
b=1-u+u*R
repl={m:3*(1-u)/b,t:3*R/b}
at=lambda H:S.factor(H.subs(h,2/(m*y-m+1)).subs(repl))
check(at(m*d+2*m*q-3*q**2),0)
br=(9-3*u)*y**2-(15-10*u)*y+7-7*u
check(at(L),9*(1-u)*R*br/b**2)
check(br.subs(u,S.Rational(3,5)),(12*y-7)*(3*y-2)/5)
assert S.discriminant(br.subs(u,0),y)<0
print('PASS apsidal crossing identities and endpoint factorization')
