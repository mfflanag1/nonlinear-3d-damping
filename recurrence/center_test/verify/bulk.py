"""Compare the actual analytic quadrupole response to an independent radial
Newton integral. Omitting the derivative of the background breaks the match.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
from scipy.integrate import solve_ivp
nodes,weights=leggauss(120)
for k in (1.12,2.0,2.95):
    star=Star(k,1.e-7)
    n=star.n
    R=star.R
    # W_2 = r^2 u. Simultaneous particular and homogeneous ODE solutions.
    def solve(with_response):
        def rhs(r,a):
            y=max(0.,star.profile(r)[0])
            p=with_response*n*y**(n-1)
            source=-y**(n+1)/(n+1)
            return a[1],source-6*a[1]/r-p*a[0],a[3],-6*a[3]/r-p*a[2]
        sol=solve_ivp(rhs,(1.e-7,R),[0.,0.,1.,0.],method='DOP853',
                    rtol=2.e-12,atol=2.e-14,dense_output=True)
        assert sol.status==0
        u,v,z,b=sol.y[:,-1]
        c=-(R*v+5*u)/(R*b+5*z)
        def W(r):
            a=sol.sol(r)
            return r*r*(a[0]+c*a[2])
        return W
    W=solve(1.)
    bare=solve(0.)
    def intg(lo,hi,power):
        t=(lo+hi+(hi-lo)*nodes)/2
        y=star.profile(t)[0]
        source=-t*t*y**(n+1)/(n+1)-n*y**(n-1)*W(t)
        return (hi-lo)*.5*weights@(source*t**power)
    def newton(x):
        return -(intg(0.,x,4)/x**3+x**2*intg(x,R,-1))/5
    rr=np.linspace(.2,2.8,19)
    err=max(abs(np.array([newton(x) for x in rr])-W(rr)))
    diff=max(abs(bare(rr)-W(rr)))
    assert err<2.e-8 and diff>.005
    scales=[]
    for E in (-.89,-.68,-.46):
        ro=brentq(lambda r: E+star.profile(r)[0],star.rmin,R)
        r=ro*np.sin((nodes+1)*np.pi/4)
        w=weights*np.sqrt((ro**2-r**2)/(2*(star.profile(r)[0]+E)))
        v=(w@W(r))/w.sum()
        def ang(j):
            T,D=star.orbit(E,j)
            return (D-np.pi)/(j*T)
        B=(4*ang(.002)-ang(.004))/3
        scales.append(np.sqrt(B*v))
    assert min(scales)>0 and np.ptp(scales)>.002
    print('k %.2f  Newton err %.3e  omitted background %.5f  scales %.6f %.6f %.6f'%(
        k,err,diff,*scales))
print('PASS degree-two bulk feedback, exterior matching and energy-varying torque frequency')
