"""Rational identities for the shape, first contacts and the mass bound."""
import sympy as S

p,h,n,B,C,E=S.symbols('p h n B C E')
b=3-p
w=(h+5*b)/3
def eq(a,b):
    if S.cancel(a-b)!=0:
        raise ArithmeticError(S.factor(a-b))
def D(f):
    return S.factor(-p*(w-b)*S.diff(f,p)+(3*w*(p-1+w/n)-5*p*(w-b))*S.diff(f,h))
def pos(poly,*variables):
    a=S.Poly(poly,*variables).coeffs()
    if min(a)<=0: raise ArithmeticError(min(a))
    print('positive coefficients',len(a),min(a),max(a))
J=(n-1)*h**2+((2*n+10)*p+15*(n-2))*h-5*(5-n)*b**2
L=5*(5-n)*b**2-(7*n*p+5*p-15)*h
eq(D(w),w*(p-1+w/n))
F2=b**2/9-b/3+D(b)/6
eq(F2,p*h/18)
log3=b/3-2+D(F2)/(2*F2)
eq(log3,-J/(6*n*h))
eq(log3+(n-1)*w/(2*n),L/(6*n*h))
print('logarithmic derivatives exact')
def central(f):
    return S.expand(f.subs({p:3-B,h:C*B**2+E*B**3}))
res=central(D(h)-(2*C*B+3*E*B**2)*D(b))
c=S.factor(S.solve(res.coeff(B,2),C)[0])
e=S.factor(S.solve(res.coeff(B,3).subs(C,c),E)[0])
eq(c,5*(5-n)/(21*n))
eq(e,20*(5-n)*(13*n+5)/(3969*n**2))
for T,q in [(J,10*(5-n)*(17*n-35)/(189*n)),(L,5*(5-n)*(11*n+25)/(189*n))]:
    poly=central(T).subs({C:c,E:e}).expand()
    for l in range(3): eq(poly.coeff(B,l),0)
    eq(poly.coeff(B,3),q)
    print('central cubic',S.factor(q))
def contact(T):
    return S.factor(D(T).subs(n,S.solve(T,n)[0]))
R=(15-24*p)*h**2+(315-351*p-16*p**2)*h+(180+40*p)*b**2
eq(contact(J),h*(h+5*b)*R/(3*(h**2+(2*p+15)*h+5*b**2)))
eq(contact(L),5*h*p*(h+5*b)*(21*h+16*b**2)/(3*(7*h*p+5*b*b)))
u,x=S.symbols('u x')
P=R.subs(h,5*b*b/(3*(1+u)*(2*p+1))).subs(p,3*x/(1+x))
pos(S.cancel(P*(1+u)**2*(1+x)**3*(1+7*x)**2/135),u,x)
v=S.symbols('v')
poly=S.expand((2-3*v/4)*sum(S.binomial(i+2,2)*(v/2)**i for i in range(5)))
half=S.Rational(5,2)
mass=half*S.sqrt(2)*sum(poly.coeff(v,i)*S.gamma(i+half)*S.gamma(half)/S.gamma(i+5)
                     for i in range(6))
eq(mass,1958745*S.sqrt(2)*S.pi/8388608)
print('mass lower bound',S.simplify(mass))
if 1958745*141*314<=8388608*100**2:raise ArithmeticError
print('PASS shape identities, central signs, first contacts and exact mass comparison')
