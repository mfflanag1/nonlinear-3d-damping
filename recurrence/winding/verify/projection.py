"""Test the projection argument numerically, including thin and sheared connectors.
Integrate over exterior points selected without ray information.
"""
import numpy as np
# A long elliptical spiral with anisotropy, without a bound on its slope.
s=np.linspace(0,2*np.pi*11.35,20001)
for eccentric in [1.,45.,460.]:
    u=(.5+.004*s)*np.cos(s)
    v=eccentric*(.5+.004*s)*np.sin(s)
    # Winding about points in a fixed small box missing the path.
    pts=np.array([-.23,-.1,.13,.22])
    cost=[]
    for z in pts:
        zeta=(u-z)+1j*(v-.11)
        turns=np.angle(zeta[1:]*zeta[:-1].conj()).sum()/(2*np.pi)
        line=((u[:-1]-z)*(u[1:]-z)<0)
        ray=line & (v[:-1]>.11)
        assert abs(turns)<1+ray.sum() and turns>10
        cost.append(turns)
    def intersections(z):return ((u[:-1]-z)*(u[1:]-z)<0).sum()
    # Integrate piecewise on monotonicity intervals in the projected coordinate.
    i=np.where(np.diff(np.sign(np.diff(u))))[0]+1
    edges=np.sort(np.r_[u[i],u[0],u[-1]])
    count=sum((b-a)*intersections((b+a)/2) for a,b in zip(edges[:-1],edges[1:]))
    proj=abs(np.diff(u)).sum()
    length=abs(np.diff(u+1j*v)).sum()
    print('aspect %g turns %.4f line integral %.6g projected %.6g length %.6g'%(
        eccentric,min(cost),count,proj,length))
    assert abs(count-proj)<1.e-9
    # Endpoint-only and signed displacement controls erase the crossings.
    assert abs(u[-1]-u[0])<.1*count
    if eccentric==460.:assert length>400*proj
print('PASS ray counts and projected coarea, displacement and full length fail as comparable surrogates')
