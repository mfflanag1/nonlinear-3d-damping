"""Differentiate Cartesian trajectory data in the physical E,j coordinates."""
import numpy as np
from stellar import Star,GRID

def stats(star,E,q):
    c,jc=star.circle(E)
    j=jc*q
    Y=star.orbit(E,j)
    def fun(E,j):
        T,D=star.orbit(E,j)
        return np.array([T,D,2*np.pi/T,D/T])
    def diff(axis,h):
        def val(a):
            return fun(E+a*(1-axis)*h,j+a*axis*h)
        return (val(-2)-8*val(-1)+8*val(1)-val(2))/(12*h)
    te,de,re,pe=diff(0,min(.0004,-E/50))
    tj,dj,rj,pj=diff(1,jc*.0007)
    jac=re*pj-pe*rj
    test=-2*np.pi*(te*dj+tj**2)/Y[0]**3
    assert te>0 and dj>0 and jac<0
    return (te/Y[0],dj*jc,-jac*jc,max(abs(jac/test-1),abs(de+tj)/(1+abs(tj))),
            abs(de-tj)/(1+abs(tj)))

for k in GRID:
    star=Star(k)
    vals=np.array([stats(star,E,q) for E in (-.61,-.17,-.055) for q in (.18,.6,.91)])
    err=max(vals[:,3])
    wrong=max(vals[:,4])
    assert err<2e-5 and wrong>.01,(err,wrong)
    def slope(E):
        c,jc=star.circle(E)
        return star.orbit(E,.992*jc)[0]/star.orbit(E,.956*jc)[0]-1
    inner,outer=slope(-.61),slope(0.)
    print('k %.2f R %.4f min TE/T %.3g Dj*jc %.3g -det*jc %.3g err %.2g swap %.3g near-circular fractional changes %+.6g %+.6g'%
          (k,star.R,*vals[:,:3].min(axis=0),err,wrong,inner,outer))
    assert inner<0
    if k>=2.5:
        assert outer>0
    if k<=1.5:
        assert outer<0
print('PASS 63 physical-time derivative matrices and 14 fixed-energy sign tests')
