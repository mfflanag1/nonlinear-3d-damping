"""Nonstationary quadratic torque and energy work in a stellar potential."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp,simpson,cumulative_simpson
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star

for k in (1.45,2.35):
    star=Star(k)
    def force(t,x):
        c,s=np.cos(.67*t),np.sin(.67*t)
        return .056*np.exp(-((t-.5)/4)**2)*np.array([[c,s],[s,-c]])@x
    def motion(t,z):
        x=z[:2]
        r=np.linalg.norm(x)
        return np.r_[z[2:],-star.profile(r)[1]*x/r**3+force(t,x)]
    t=np.linspace(-8,7,5001)
    sol=solve_ivp(motion,(t[0],t[-1]),[1.1,0,.12,.42],method='DOP853',
                  rtol=2e-13,atol=2e-14,t_eval=t)
    assert sol.success
    x,v=sol.y[:2],sol.y[2:]
    r=np.linalg.norm(x,axis=0)
    assert r.min()>.05 and r.max()<star.R
    f=np.array([force(u,z) for u,z in zip(t,x.T)]).T
    b=(v*f).sum(axis=0)
    E=(v*v).sum(axis=0)/2-star.profile(r)[0]
    j=x[0]*v[1]-x[1]*v[0]
    a=j*(1+E)
    da=(x[0]*f[1]-x[1]*f[0])*(1+E)+j*b
    # Left side integrates the ordered triangle in the opposite order.
    lhs=simpson(b*cumulative_simpson(a*b,x=t,initial=0.),x=t)
    W=E[-1]-E
    frozen=a[0]*W[0]**2/2
    rhs=frozen+.5*simpson(da*W**2,x=t)
    print('k %.2f  triangle %.10e  difference %.2e  frozen-error %.4e' %
          (k,lhs,abs(lhs-rhs),abs(lhs-frozen)))
    assert abs(lhs-rhs)<2e-10 and abs(lhs-frozen)>1e-7
print('PASS ordered work from Newton trajectories, frozen-coefficient control fails')
