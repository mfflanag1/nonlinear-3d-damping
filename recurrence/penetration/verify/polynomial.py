"""Differentiate the branch comparison from the Lane-Emden system."""
import sympy as S
s,m,t,g,z,x,K=S.symbols('s m t g z x K')
def dot(a):
    rates={s:2*s,m:m*(3-m-t),t:t*(m-1+z*t),g:(m-1)*g,x:x*(m-1+2*x)}
    return S.factor(sum(S.diff(a,u)*v for u,v in rates.items()))
def p(a): return S.factor(dot(a)/(2*s))
A=g/x
f=g-A
F=s*A
D=S.factor(A*p(f)-p(A)*f)
G=S.factor(3*p(f)*D-f*p(D))
N=S.factor(A*p(D)-3*p(A)*D)
V=F+f**2*(A+K*f)/(2*D)
q=m+2*x-1
d=t-3+m
def check(name,a):
    assert S.cancel(a)==0, (name,S.factor(a))
    print(name, 'exact')
check('period convexity',s*p(p(p(f)))+4*p(p(f))+g*(m*t*(m+6-(1-z)*t)+3*(3-m))/(8*s**2))
check('V prime',p(V)-f**2*(K*G-N)/(2*D**2))
check('lower affine value',-q**2*g*N/D**2-(m*d+2*m*q-3*q**2))
check('upper affine value',q**2*g*(G-N)/D**2-m*x*(3*m+t+4*x-5))
P=S.factor(p(N/G)*G**2/D)
R=-5*m*d**2/q+(7*m+9*t-21)*q-2*m**2-2*m*t+3*m+3*(1-z)*t**2-9*t+9
check('crossing numerator',16*s**4*x**2*P/(m*g**4*q)-R)
l,h=S.symbols('l h')
a=h*(3*h-2)
b=1-l+l*a
new=R.subs(x,(m*h-m+1)/2)/t**2
L=(15*h*h-50*h+35)*l*l+(-45*h*h+100*h-60)*l+27*h*h-48*h+25
check('all bound energies',new.subs({m:3*(1-l)/b,t:3*a/b})-3*(S.Rational(2,5)-z)-L/(5*a))
for i in (0,S.Rational(3,5)):
    assert S.discriminant(S.diff(L,l).subs(l,i),h)<0 and S.diff(L,l).subs({l:i,h:0})<0
check('endpoint factors',L.subs(l,S.Rational(3,5))-S.Rational(27,5)*(h-S.Rational(2,3))*(h-S.Rational(4,9)))
check('circle barrier',dot(m*t-7*m-3).subs({t:7+3/m,z:S.Rational(2,5)})-(35*m**3+63*m**2+9*m-27)/(5*m))
wrong=S.factor((16*s**4*x**2*P/(m*g**4*q)-R-5*m*d**2/q).subs({m:1,t:4,x:1,z:S.Rational(1,3)}))
assert wrong!=0
print('omitting the reciprocal term gives residual',wrong)
print('PASS branch and crossing algebra with a dropped-term control')
