"""Check the finite-part derivative via independent simplex quadrature."""
import numpy as np
from stellar import Star,GRID
from numpy.polynomial.legendre import leggauss

def test(star,E,q):
    c,jc=star.circle(E)
    j=q*jc
    a,b=np.square(star.turns(E,c,j*j))
    # Use the second-kind Chebyshev rule after the affine substitution.
    N=24
    theta=np.arange(1,N+1)*np.pi/(N+1)
    S=(a+b+(b-a)*np.cos(theta))/2
    x,weight=leggauss(24)
    u=(x[None,:,None]+1)/2
    v=(x[None,None,:]+1)/2
    s=S[:,None,None]*u+(1-u)*(a+(b-a)*v)
    wt=(1-u)*weight[None,:,None]*weight[None,None,:]/4
    r=np.sqrt(s)
    y,mass=star.profile(r.ravel()).reshape(2,*s.shape)
    m=r**3*y**star.n/mass
    g=mass/r
    t=star.n*g/y
    B2=g*(1+m)/(2*s)
    B3=-g*(m*t-m+3)/(4*s*s)
    # Differentiate B''' directly along the stellar trajectory.
    X=m*t-m+3
    Xdot=m*(3-m-t)*(t-1)+m*t*(m-1+t/star.n)
    B4=-g*((m-5)*X+Xdot)/(8*s**3)
    Q,Q1,Q2=[np.sum(W*wt,axis=(1,2)) for W in (B2,u*B3,u*u*B4)]
    assert np.all(2*Q1+S*Q2<0)
    core=-1.5*(2*Q1+S*Q2)/Q**2.5
    extra=3.75*S*Q1**2/Q**3.5
    integral=lambda h: np.pi*np.sum(h*np.sin(theta)**2)/(N+1)
    h=.0002
    T=lambda i:star.orbit(E+i*h,j)[0]
    ref=(T(-2)-8*T(-1)+8*T(1)-T(2))/(12*h)
    return abs(integral(core+extra)/ref-1),abs(integral(core)/ref-1)

for k in GRID:
    star=Star(k)
    err,control=np.max([test(star,E,q) for E in (-.52,-.24) for q in (.47,.8)],axis=0)
    print('k %.2f max relative TE error %.3g missing quadratic %.3g'%(k,err,control))
    assert err<2e-6 and control>.1
print('PASS 28 fixed-j period derivatives and missing-square controls')
