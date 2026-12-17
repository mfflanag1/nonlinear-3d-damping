"""Apsidal time and inverse action derivative on actual stellar ovals.
Compute azimuth by direct time quadrature and by differentiating the
action with respect to angular momentum at fixed energy.
"""
import numpy as np
from scipy.optimize import brentq
from star import Star,zz,ww,ang

def observe(s,E,j):
    W=lambda r:float(s.effective(r,j)-E)
    c=brentq(lambda r:s.moment(r)-j,.0001,3*s.R)
    a=brentq(W,.00001,c,xtol=1.e-14)
    b=brentq(W,c,-1.1*s.M/E,xtol=1.e-14)
    # Split so both the inner turn and the exterior one remain resolved.
    nodes=np.geomspace(a,b,max(2,int(2+np.log(b/a)*1.9)))
    r=(nodes[1:,None]+nodes[:-1,None]-np.diff(nodes)[:,None]*np.cos(ang))/2
    wt=(np.pi/4)*np.diff(nodes)[:,None]*np.sin(ang)*ww
    v=np.sqrt(2*(E-s.effective(r.ravel(),j).reshape(r.shape)))
    x=np.sum(wt*v)/np.pi
    H=2*np.sum(wt/v)
    return x,H,2*np.sum(wt*j/r**2/v)/H

for k in (1.08,1.5,2.9):
    s=Star(k)
    j=s.moment(1.2)
    ratio=[]
    for fac in (1.0,2.4,20.,500.,20000.):
        b=s.R*fac
        E=float(s.effective(b,j))
        h=2.e-4*j
        x,H,az=observe(s,E,j)
        az2=(observe(s,E,j-h)[0]-observe(s,E,j+h)[0])*np.pi/(h*H)
        dj=az2/az
        # radial derivative using independent neighboring apocenters
        hm=observe(s,s.effective(.999*b,j),j)[1]
        hp=observe(s,s.effective(1.001*b,j),j)[1]
        time=(hp-hm)/(.002*H)
        assert abs(dj-1)<.00002 and abs(dj-2)>.8 and time>.5
        ratio.append([x/np.sqrt(b),H/b**1.5,az*H,time])
    ratio=np.array(ratio)
    print(f"k={k:.2f} turns={len(ratio)} period slopes={ratio[:,3].min():.5f}..{ratio[:,3].max():.5f} last angle advance={ratio[-1,2]:.5f}")
    assert abs(ratio[-1,3]-1.5)<.0001
    assert np.ptp(ratio[-2:,2])<.01
    assert abs(ratio[-1,2]-2*np.pi)>.1
    assert abs(ratio[-1,1]*np.sqrt(2*s.M)/np.pi-1)<.0001
    assert abs(ratio[-1,0]/np.sqrt(s.M/2)-1)<.02
print("PASS inverse action, angle and period. Doubled derivative and full Kepler apsidal angle fail.")
