"""Numerical stress test of turning frequencies at fixed period.
The theoretical result uses monotonicity on the whole continuous
interval, not a count from the mesh below.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'verify'))
from star import Star
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre


def check(cond,*detail):
    if not cond: raise ArithmeticError(detail)


def apses(g, r, b):
    # Construct from two ordinary turning radii and integrate directly.
    a, z=r*r, b*b
    u,v=g.ym(np.array([r,b]))[0]
    e=(z*v-a*u)/(z-a)
    J=np.sqrt(2*a*(u-e))
    th=(g.nodes+1)*np.pi/4
    y=a+(z-a)*np.sin(th)**2
    Q=(2*y*(g.ym(np.sqrt(y))[0]-e)-J*J)/((y-a)*(z-y))
    check(min(Q)>0 and e>0,e,J)
    w=np.pi/2*g.wt*Q**(-.5)
    return np.sum(w),J*(w@(1/y)),e,J


for k in [1.05,1.5,2.5,3.12]:
    g=Star(k)
    g.nodes,g.wt=roots_legendre(96)
    rc,jc=g.jc(.4)
    a,b=np.sqrt(g.roots(.4,.54*jc))
    period=g.orbit(.4,.54*jc)[0]
    # The second radius is the unknown. Check slopes at fixed
    # pericenter AND fixed apocenter against central differences.
    data=[]
    for r in np.linspace(.83*a,1.17*a,17):
        fun=lambda t:apses(g,r,t)[0]-period
        t=brentq(fun,.90*b,1.1*b,xtol=1e-11)
        T,A,e,J=apses(g,r,t)
        u,v=g.orbit(e,J)
        st=g.traj(np.array([r,0.,0.,0.,J/r,0.]),T,False,True)(T)
        angle=np.arctan2(-st[3],st[4])%(2*np.pi)
        h=a*2e-4
        da=(apses(g,r+h,t)[0]-apses(g,r-h,t)[0])/(2*h)
        db=(fun(t+h)-fun(t-h))/(2*h)
        check(da>0 and db>0,da,db)
        data.append((r,t,A/(2*np.pi),da,db,abs(T/period-1),abs(angle-A),
                     max(abs(u/T-1),abs(v/A-1))))
    r,t,y,da,db,tp,angle,inv=np.array(data).T
    check(max(tp)<1e-8 and max(inv)<1e-7 and max(angle)<1e-7,'orbit check')
    check(max(r)<min(t) and np.max(np.diff(t))<0,'endpoint order')
    L=int(np.ceil(1.2/np.ptp(y)))
    check(L*np.ptp(y)>1 and np.min(np.diff(y))>0,'angular sweep',y)
    # At a fixed endpoint, for one T there is just one orbit.
    # Search a gap in the fractional frequencies n + m Delta/(2 pi)
    # across all permitted m, in contrast to varying the endpoint.
    m=np.arange(-L,L+1,2)
    gaps=[]
    for z in y:
        phases=np.sort((m*z)%1)
        gaps.append(np.diff(np.r_[phases,1+phases[0]]).max())
    check(min(gaps)>.99/(L+1),'pigeonhole')
    # Separate box with four continuous sweeps. Compare edge changes
    # with Cartesian ODE propagation at all four corners.
    box=[.86*a,1.14*a,.93*b,1.07*b]
    G=np.empty((2,2))
    for i,rin in enumerate(box[:2]):
        for j,rout in enumerate(box[2:]):
            T,A,e,J=apses(g,rin,rout)
            st=g.traj(np.array([rin,0.,0.,0.,J/rin,0.]),T,False,True)(T)
            G[i,j]=np.arctan2(-st[3],st[4])%(2*np.pi)
            check(abs(G[i,j]-A)<1e-7, "corner sweep")
    diffs=np.r_[np.diff(G,axis=0).ravel(),np.diff(G,axis=1).ravel()]/(2*np.pi)
    check(min(abs(diffs))>1e-5, "flat edge",diffs)
    degree=int(np.ceil(1.1/min(abs(diffs))))
    print('k, rectangle degree, four scaled edge changes',k,degree,degree*diffs)
    print('k, period, degree, sweep span in radial-frequency units',
          k,period,L,L*np.ptp(y))
    print('minimum dT/drp, dT/dra, minimum sampled maximum gap',
          min(da),min(db),min(gaps))
    print('max period, angle, inverse errors',max(tp),max(angle),max(inv))
print('PASS fixed-period sweeps, endpoint order and Cartesian checks')

