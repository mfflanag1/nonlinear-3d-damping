"""Check slope, contact, inverse-period jet and barriers by exact arithmetic."""
import sympy as S
m,t,z,s,g,d,e,n,r,u,b,w=S.symbols('m t z s g d e n r u b w',positive=True)

def dot(a):
    return S.factor(m*(3-m-t)*a.diff(m)+t*(m-1+z*t)*a.diff(t)
                    +(m-1)*g*a.diff(g)+2*s*a.diff(s))

def check(a,b):
    diff=S.factor(a-b)
    assert diff==0,diff

A=3-m
X=t-5*A/3
check(dot(X),(m-1-5*m/3+z*(t+5*A/3))*X+(5*A/3)*A*(5*z-1)/3)
check(dot(m+3*(1-z)*t/4).subs({t:w*(1+b),z:b/(1+b),m:3-3*w/4}),
      3*w*(S.Rational(1,4)-b)*(1-w/2))
a=S.Rational(5,12)
upper=sum(a**i/S.factorial(i) for i in range(5))+a**5/S.factorial(5)/(1-S.Rational(5,72))
assert 9*upper**2/8<(S.Rational(13,8))**2
check(2*(w+2)*(w-2)-3*(3-w+2*w*w/3),3*w-17)
assert (S.Rational(13,8))**2*8**3*4/(27*S.Rational(77,10))<(S.Rational(27,5))**2
print('barrier equations, exponential majorant and tail bounds exact')
phi=S.sqrt(g/s)
rad=phi*S.sqrt(1+m)
slope=S.factor(dot(phi)/dot(rad))
check(slope,A*S.sqrt(1+m)/(A+m*t))
C=S.factor(2*A*(m+1)*(A+m*t)*dot(slope)/slope/m)
check(C,A**3+t*(3*m**3-7*m**2+m-21)+t*t*(2*m*m*z+m*m-4*m*z+3*m-6*z+6))
check(C.diff(z),2*(m-3)*(m+1)*t**2)
check(C.subs({z:S.Rational(2,5),t:e+5*A/3}),
      4*A**3/9+A*(9*m**2+8*m+15)*e/3+(9*m**2+7*m+18)*e**2/5)
print('circular slope from component derivatives and curvature lower bound exact')
p,q,h=S.symbols('p q h',positive=True)
xi=u/S.sqrt(p)-q*u**2/(6*p**2)+(5*q*q-3*p*h)*u**3/(72*p**S.Rational(7,2))
check(S.series(p*xi**2+q*xi**3/3+h*xi**4/12-u**2,u,0,5).removeO(),0)
p1=(1+m)*g/(2*s)
p2=dot(p1)/(2*s)
p3=dot(p2)/(2*s)
poly=16*s**4*(5*p2**2-3*p1*p3)/(m*g*g)
check(poly.subs({t:2*n,z:1/n}),6*n*m*m+(8*n**2-14*n+20)*m-12*n*n+60*n-60)
upperpoly=S.factor(poly.subs({t:2*n,z:1/n,m:S.Rational(1,8)}))
check(upperpoly.subs(n,4),-S.Rational(1,8))
assert upperpoly.diff(n).subs(n,4)<0 and upperpoly.diff(n,2)<0
D=3-w+w*w/3
check(3*D.diff(w)-1,2*(w-2))
assert sum(1/D.subs(w,i) for i in range(2,6))<S.Rational(6,5)
a=S.Rational(3,5)
upper=sum(a**i/S.factorial(i) for i in range(5))+a**5/S.factorial(5)/(1-a/6)
assert upper<S.Rational(11,6)
assert 9*S.Rational(7,27)**3*S.Rational(11,6)**2<S.Rational(3,4)**2
y=1-s/6+n*s**2/120-n*(8*n-5)*s**3/15120
check(S.series(4*s*y.diff(s,2)+6*y.diff(s)+y**n,s,0,3).removeO(),0)
B=-2*s*y
check((5*B.diff(s,3)**2-3*B.diff(s,2)*B.diff(s,4)).subs(s,0),n*(40-n)/1260)
print('PASS inverse jet, surface and central sign reversal calculations')
