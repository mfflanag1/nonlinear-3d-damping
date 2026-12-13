"""Exact checks for the reciprocal orbit change and two limiting models."""
import sympy as s
t,g,B,G,p,H,K,d=s.symbols('t g B G p H K d')
def check(expr,tag):
    if s.cancel(expr)!=0:raise ArithmeticError(tag)
    print('checked',tag)
def dt(expr):
    return s.diff(expr,t)-s.diff(expr,g)*p*g/t-2*(g-t*B)/(1-t*t)*s.diff(expr,B)
z=1-G/B
y=1-t*t
Jinv2=y*t*t*(dt(z)/dt(y))**2/(z*(1-z))
N=-(1-t*t)*p*g/t-B-t*g+2*g*g/B+(g-t*B)**2/(B-G)
check(Jinv2-G*(g-t*B)**2/(B*B*(1-t*t)*(B-G)),'arcsine change')
check(dt(Jinv2)-2*Jinv2*N/((1-t*t)*(g-t*B)),'logarithmic derivative')
R=-(1-t*t)*p-t*t*H-t*t+2/H+(1-t*t*H)**2/(H-t*t*K)
check((t*N/g).subs({B:t*g*H,G:t**3*g*K})-R,'normalized expression')
br=2*t*t*(d**2+d+1)-3*d**2*(d+1)
factor=(t*t-d*d)*(d-1)*br/(d*(d+1)*(t*t*(d+1)-2*d*d))
check(R.subs({H:2/(d*(1+d)),K:1/d**3,p:3*(d*d-t*t)/(1-t*t)})-factor,'Plummer factorization')
check(br.subs(t,d)-d*d*(2*d+1)*(d-1),'Plummer sign')
r=s.symbols('r',positive=True)
Y=1/s.sqrt(1+r**2)
M=-r*r*s.diff(Y,r)
check(s.diff(M,r)-3*r*r*Y**5,'Plummer mass')
check(R.subs({p:3,H:1,K:1}),'harmonic oscillator')
kep={p:0,H:2/(t*(1+t)),K:1/t**3}
check(R.subs(kep),'constant mass')
for v,c in [(H,-6),(K,1)]:
    check(s.limit(s.diff(R,v).subs(kep),t,1)-c,'surface derivative '+str(v))
print('PASS reciprocal change, Plummer and limiting identities')
