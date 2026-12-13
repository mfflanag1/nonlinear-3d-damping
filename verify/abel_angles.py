"""Inverse-branch Abel quadrature vs trajectories and tangent comparisons."""
import numpy as np
from stellar import GRID,Star

def branch(star,E,c,r,u):
    y,mass=star.profile(r)
    g=mass/r
    m=r**3*y**star.n/mass
    A=2*(E+y)
    f=g-A
    D=A*(m+1)*g/(2*r*r)+g*f/(r*r)
    Y=A*u/f
    dY=A/f-u*u*D/f**3
    return Y,dY

def test(star,E,q,N=40):
    c,jc=star.circle(E)
    y,mass=star.profile(c)
    m=c**3*y**star.n/mass
    t=star.n*mass/(c*y)
    kappa=(7*m+3-m*t)/(3*(m+1)**2)
    assert 0<kappa<1
    tau=np.sin((np.arange(N)+.5)*np.pi/(2*N))**2
    def H(v):
        u=jc*np.sqrt(2*(1-v))
        ri,ro=star.turns(E,c,jc*jc*v)
        y1,d1=branch(star,E,c,ri,-u)
        y2,d2=branch(star,E,c,ro,u)
        return y1+y2,d1+kappa,-kappa-d2
    vals=np.array([H(v) for v in q*q/(1-(1-q*q)*tau)])
    control=np.array([H(v)[0] for v in q*q+(1-q*q)*tau])
    assert vals[:,1:].min()>0 and np.diff(vals[:,0]).min()>0
    delta=star.orbit(E,q*jc)[1]
    rel=np.pi/(jc*np.sqrt(2)*delta)
    return abs(rel*vals[:,0].mean()-1),abs(rel*control.mean()-1),vals[:,1:].min()

for k in GRID:
    star=Star(k)
    vals=np.array([test(star,E,q) for E in (-.45,-.125,0.) for q in (.24,.68)])
    err,wrong,gap=vals[:,0].max(),vals[:,1].max(),vals[:,2].min()
    print('k %.2f max relative error %.3g affine control %.3g min tangent margin %.3g'%(k,err,wrong,gap))
    assert err<2.e-6 and wrong>.05
print('PASS 42 Abel angles, paired branch inequalities and failed affine controls')
