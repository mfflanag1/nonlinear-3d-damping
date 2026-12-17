"""Test the density exponent on physical stellar orbits (not a certification)."""
import sys
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebvander2d, chebval2d, chebder
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star

def axis(n):
    return np.cos(np.pi*(np.arange(n)+.5)/n)

def test(k,radial,center,width):
    star=Star(k)
    jc=star.circle(0.)[1]
    depth=.00020
    def orbit(x,y):
        T,D=star.orbit(-depth*(1+x),jc*(center+width*y))
        return np.array([(radial*2*np.pi-D)/T,T,D/T])
    n,m=5,13
    xx,yy=np.meshgrid(axis(n),axis(m),indexing='ij')
    pts=list(zip(xx.ravel(),yy.ravel()))
    basis=chebvander2d(xx.ravel(),yy.ravel(),[n-1,m-1])
    coef=np.linalg.solve(basis,np.array([orbit(x,y) for x,y in pts])).reshape(n,m,3)
    val=lambda x,y,c=coef:chebval2d(x,y,c)
    dx=chebder(coef,axis=0)
    dy=chebder(coef,axis=1)
    yc=brentq(lambda y:val(-1.,y,dy)[0],-.85,.85)
    fc=val(-1.,yc)[0]
    error=max(np.max(abs((val(x,y)-orbit(x,y))/val(x,y)))
              for x,y in [(-1.,yc),(-1.,yc+.08),(-.62,-.12),(-.86,.29),(.42,.53)])
    assert error<1.e-8
    curv=val(-1.,yc,chebder(dy,axis=1))[0]/(jc*width)**2
    inward=val(-1.,yc,dx)[0]/depth
    jac=np.linalg.det(np.stack([val(-1.,yc,dx)[::2],val(-1.,yc,dy)[::2]]))/(jc*width*depth)
    assert curv>0 and inward>0 and abs(jac)>1.e-5
    # Independent off-grid centered second difference and one-sided energy difference.
    check=(orbit(-1.,yc+.055)[0]+orbit(-1.,yc-.055)[0]-2*orbit(-1.,yc)[0])/(.055*jc*width)**2
    normal=(orbit(-.97,yc)[0]-orbit(-1.,yc)[0])/(.03*depth)
    assert abs(check/curv-1)<.01 and abs(normal/inward-1)<.003
    print('k %.2f channel (%d,-1) j/jc %.6f frequency %.8f normal %.5f curvature %.6f'%
          (k,radial,center+width*yc,fc,inward,curv))
    h=.32*min(val(-1.,s)[0]-fc for s in [-.96,.96])
    h=min(h,.3*inward*depth)
    q,w=leggauss(80)
    def slice_at(t):
        def gap(y):
            return val(-1.,y)[0]-fc-t
        a=brentq(gap,-1.,yc)
        b=brentq(gap,yc,1.)
        y=.5*((b-a)*q+b+a)
        x=np.array([brentq(lambda xx:val(xx,yi)[0]-fc-t,-1.,1.) for yi in y])
        # Coarea along actual j, solving for the missing energy.
        j=jc*(center+width*y)
        mass=.5*(b-a)*width*jc*w*j*val(x,y)[1]*depth/val(x,y,dx)[0]
        return np.array([mass@(depth*(1+x))**(k-1),mass.sum()])
    rows=np.array([slice_at(h*2.**(-i)) for i in range(5)])
    exp=np.log2(rows[-2]/rows[-1])
    print('  slice slopes weighted %.6f bare %.6f predicted %.6f'%(exp[0],exp[1],k-.5))
    assert abs(exp[0]-(k-.5))<.015
    assert abs(exp[1]-.5)<.015 and abs(exp[1]-(k-.5))>.45
    assert abs(exp[0]-(k-1))>.45

for args in [(1.5,3,.82,.10),(2.,6,.63,.10),(2.5,16,.36,.09)]:
    test(*args)
print('PASS genuine stellar minima, weighted slopes and nonstationary/bare controls')
