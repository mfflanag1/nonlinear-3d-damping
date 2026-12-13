"""Check the logarithmic derivative, the integrated quadratic and positivity."""
import sympy as S
t,g,G,B,gp=S.symbols('t g G B gp')
A=g-t*B
N=(1-t*t)*gp-B-t*g+2*g**2/B+A**2/(B-G)
inv=G*A**2/(B**2*(1-t**2)*(B-G))
def dt(f):return S.diff(f,t)+gp*S.diff(f,g)-2*A*S.diff(f,B)/(1-t*t)
def check(f):
    if S.cancel(f)!=0: raise ArithmeticError(S.factor(f))
check(dt(inv)/(2*inv)-N/((1-t**2)*A))
z,K,H,p,d,a,x,y,u=S.symbols('z K H p d a x y u')
D=-(1-z)*p-z*H-z+2/H+(1-z*H)**2/(H-z*K)
check((t*N/g).subs({B:t*g*H,G:t**3*g*K,gp:-p*g/t})-D.subs(z,t*t))
X=(1-z*H)/(H-z*K)
check(S.diff(D,H)+z+2/H**2+2*z*X+X**2)
check(S.diff(D,K)-z*X**2)
check(D.subs({H:1,K:1,p:3}))
check(D.subs({H:2/(t*(1+t)),K:t**-3,p:0,z:t**2}))
flat=D.subs({H:2/(d*(1+d)),K:d**-3,p:3*(d*d-z)/(1-z)})
check(flat-(z-d*d)*(d-1)*(2*z*(d*d+d+1)-3*d*d*(d+1))/(d*(d+1)*(z*(d+1)-2*d*d)))
print('log derivative, normalization, tangent derivatives and three model identities exact')
q=d*d-1-a
f=1+a*y+q*y*y
check(S.diff(2*S.diff(f,y)/S.sqrt(f)/(4*q-a*a),y)*f**S.Rational(3,2)-1)
Hq=2*(1+d)/(d*(2+2*d+a))
check(2*((2*q+a)/d-a)/(4*q-a*a)-Hq)
R=D.subs({H:Hq,K:d**-3,p:3-3*a/(z-1)})
C=d*(2+2*d+a)
B=2*(1+d)
num=(2*z-3-3*a)*B*C*(z*C-d**3*B)-z*B**2*(z*C-d**3*B)+2*C**2*(z*C-d**3*B)-d**3*B*(C-z*B)**2
check(num-B*C*(z*C-d**3*B)*R)
L=S.cancel(R.subs(z,d*d+y).subs(a,(d*d-1)*(1+2*u)/(2+2*u)).subs(d,1+x))
den=2*(1+u)*(1+x)*(2*u*x+4*u+x+4)*(2*u*x**3+4*u*x**2+2*u*x*y+2*u*x+4*u*y+x**3+2*x**2+x*y+x+4*y)
check(L.as_numer_denom()[1]-den)
for P in L.as_numer_denom():
    c=S.Poly(P,u,x,y).coeffs()
    print('positive coefficients',len(c),min(c),max(c))
    if min(c)<=0:raise ArithmeticError
print('PASS quadratic bound and inner sign by exact expansion')
