"""A nonconstant Abel kernel and a manufactured fold. Recover the second-kind continuation."""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
p,w=roots_legendre(96)
def h(v):return np.sqrt(v)*(1+v+v*v)
def xi(x):return x*(2-x)
# L(v,b)=1+(2+b)*v, hence average pi*(1+(2+b)*(v+xi(b))/2).
# H0(v)=pi*(v/2+3*v*v/8+5*v**3/16)
def F(x,M):
    u=xi(x)
    return (2-2*x)*(.5+.75*u+15*u*u/16-M/2)/(1+(2+x)*u)
def rhs(x,z):return (2+x)*F(x,z)
sol=solve_ivp(rhs,(0,1.94),[0.],dense_output=True,method='DOP853',rtol=5e-13,atol=1e-14,max_step=.025)
if not sol.success:raise ArithmeticError
def f(x):return F(x,sol.sol(x)[0])
errs=[]
for x in [.15,.37,.8,.94,.99]:
    b=x*(1-((p+1)/2)**2)
    val=(np.sqrt(x)*w)@((1+(2+b)*xi(x))*f(b)/np.sqrt(2-x-b))
    errs.append(abs(val-h(xi(x))))
print('initial Abel integral max error',max(errs))
if max(errs)>2e-10:raise ArithmeticError
errs=[]
for x in [.7,.98,1,1.01,1.33,1.88]:
    b=(p+1)*x/2
    u=xi(x)
    val=x/2*w@((1+(2+b)*(u+xi(b))/2)*f(b))
    target=u/2+3*u*u/8+5*u**3/16
    errs.append(abs(val-target))
    print('x, xi, continued amplitude',x,u,float(f(x)))
if max(errs)>2e-10 or f(1)!=0. or f(.99)*f(1.01)>=0:raise ArithmeticError
print('continued transformed identity max error',max(errs))
print('PASS inversion on the initial segment and continued equation through a fold')
