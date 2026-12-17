"""Binned squared density of drift frequencies, keeping or freezing speed."""
import numpy as np
from orbits import Star, CubicSpline

def quadratic(c,zmax,n):
    # Use both branches of sine, normalized by pi. Energy measure is l dl.
    z=np.linspace(0,zmax,n+1)
    mass=np.zeros(n)
    for cc in np.array_split(c,32):
        cdf=(2/np.pi)*np.arcsin(np.minimum(z[None,:]/cc[:,None],1.))
        mass+=np.diff(cdf,axis=1).sum(axis=0)/len(c)
    assert abs(mass.sum()-1)<1e-10
    return n*mass@mass/zmax

for k in [1.13,2.,2.78]:
    star=Star(k)
    E=np.linspace(.02,1+.04*(star.esc-1),451)
    def drift(E):
        H,B,*_=star.periods(E,0.)
        return np.sqrt(2*E)*B/H
    basis=CubicSpline(E,[drift(e) for e in E])
    n=16384
    c=basis(E[0]+(np.arange(n)+.5)*(E[-1]-E[0])/n)
    assert c.min()>0
    grid=[64,256,1024]
    mixed=[quadratic(c,c.max(),g) for g in grid]
    frozen=[quadratic(np.full(32,c.max()),c.max(),g) for g in grid]
    print('k',k,'bins',*grid,'energy average',*(f'{x:.5f}' for x in mixed),
          'one speed',*(f'{x:.5f}' for x in frozen))
    assert 0<=mixed[-1]/mixed[-2]-1<.025 and frozen[-1]/frozen[-2]>1.1
print('PASS binned energy and angle average versus single-speed accumulation')
