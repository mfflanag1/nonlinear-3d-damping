"""Numerically invert and re-observe the nonstellar Abel example.
Reconstruction uses a nested quadrature in two independent variables.
"""
import numpy as np
from scipy.special import roots_legendre


def require(x,data):
    if not x: raise ArithmeticError(data)


def bump(s,order):
    z=(s-3.125)*8
    inside=np.abs(z)<1
    t=np.where(inside,1-z*z,1.)
    g=np.where(inside,np.exp(1-1/t),0.)
    return g if order==0 else -16*z*g/t**2


def rebuild(c,offset,S,n):
    # Desired right/left reflected component is specified by the bump
    # at c+offset-abs(s-c). Inversion uses w=d^2+r^2.
    x,w=roots_legendre(n)
    x,w=(x+1)/2,w/2
    inner=c+offset-3.25
    outer=c+offset-3.
    def f_over_d(d):
        lo=np.sqrt(np.maximum(inner**2-d*d,0))
        hi=np.sqrt(np.maximum(outer**2-d*d,0))
        r=lo[:,None]+(hi-lo)[:,None]*x
        radius=np.sqrt(d[:,None]**2+r*r)
        return (2/np.pi)*(hi-lo)*((bump(c+offset-radius,1)/radius)@w)
    out=[]
    for q in np.abs(S-c):
        # d^2 = q^2 + z^2 in the forward integral.
        z0=np.sqrt(max(0.,inner**2-q*q))
        z1=np.sqrt(max(0.,outer**2-q*q))
        value=0.
        for l,u in [(0.,z0),(z0,z1)]:
            if u>l:
                z=l+(u-l)*x
                value+=(u-l)*(w@f_over_d(np.sqrt(q*q+z*z)))
        out.append(value)
    return np.array(out)


S=np.r_[np.linspace(2.45,2.8,8),np.linspace(3.,3.25,9),4.,5.,np.linspace(6.1,7.5,29)]
target=bump(S,0)-bump(S+.5,0)
for sigma in [-1.42,.11,1.68]:
    n=int(np.floor(sigma))
    centers=5+.25*(sigma-np.array([n,n+1]))
    alpha=np.exp(-1/(1-(sigma-np.array([n,n+1]))**2))
    alpha/=alpha.sum()
    errors=[]
    for order in [60,152]:
        out=0.
        for c,v in zip(centers,alpha):
            out+=v*(rebuild(c,0.,S,order)-rebuild(c-.25,.5,S,order))
        errors.append(np.max(abs(target-out)))
    require(errors[-1]<3e-5 and errors[-1]<errors[0],(sigma,errors))
    print('sigma',sigma,'absolute reconstruction errors',*errors)
print('PASS nested inversion and cancellation in the nonstellar model')
