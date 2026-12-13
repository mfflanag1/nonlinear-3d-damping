"""An independent radius-space integration of the three-longitude null example.
The common scale is normalized to 1. Only the limiting equations are tested."""
import numpy as np
from scipy.integrate import quad
from numpy.polynomial import Polynomial
z=Polynomial([0,1])
def poly(m):
    return (1-z)*(3-z if m>=4 else 3+z)*(5-z if m>=6 else 5+z)
# Use an infinitely differentiable bump supported in (0.9,1.1).
# Evaluate g and its first three derivatives explicitly.
def fraw(v,m):
    u=10*(v-1.)
    if abs(u)>=.999:return 0.
    a=1-u*u
    g=np.exp(-1/a)
    d=-20*u/a**2
    dd=-200*(1+3*u*u)/a**3
    ddd=-24000*u*(1+u*u)/a**4
    y1=d*g
    y2=(dd+d*d)*g
    y3=(ddd+3*dd*d+d**3)*g
    # operator -d(v .)/dv, giving Mellin multiplier z
    E=[g,-g-v*y1,g+3*v*y1+v*v*y2,-g-7*v*y1-6*v*v*y2-v**3*y3]
    return sum(a*b for a,b in zip(coeff[m],E))
coeff={m:poly(m).coef for m in (2,4,6)}
def component(y,m,n):
    # Evaluate int g_n(v) k_m(y/(nv)) dv.
    # Substitute v^2=u^2+(y/n)^2 to remove the square-root endpoint.
    x=y/n
    if x>=1.1:return 0.
    a=np.sqrt(max(0.,.9**2-x*x))
    b=np.sqrt(1.1**2-x*x)
    def func(u):
        v=np.hypot(u,x)
        return fraw(v,n)*np.cos(m*np.arctan2(x,u))
    return quad(func,a,b,epsrel=1.e-10,epsabs=1.e-6,limit=140)[0]
sizes=[]
def test(y):
    parts=[]
    for m,n,l in [(2,4,6),(4,6,2),(6,2,4)]:
        parts.append(component(y/m,m,n)-component(y/m,m,l))
    sizes.append((max(map(abs,parts)),abs(sum(parts))))
for x in np.r_[np.linspace(.1,26.2,31),[7.2,8.,9.,12.,13.2,22.,24.]]:
    test(x)
maximum=max(s[0] for s in sizes)
ratio=max(s[1] for s in sizes)/maximum
print('samples',len(sizes),'largest component',maximum,'relative total residual',ratio)
if not (maximum>1 and ratio<1e-8):raise ArithmeticError
print('PASS nonzero components and vanishing combined shrinking-radius observation')
