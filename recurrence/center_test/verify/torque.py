"""A fixed quadrupole on a Lane--Emden background. Compare a true particle
(not a self-consistent run) to the slow equations in the critical chart.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
from scipy.integrate import solve_ivp
star=Star(2.,1.e-6)
E=-.57
c,jc=star.circle(E)
R=brentq(lambda r: star.profile(r)[0]+E,c,star.R)
def slope(j):
    T,Delta=star.orbit(E,j)
    return (Delta-np.pi)/(j*T)
B=(4*slope(.002)-slope(.004))/3
z,w=leggauss(80)
r=R*np.sin(np.pi*(1+z)/4)
tweight=w*np.sqrt((R*R-r*r)/(2*(star.profile(r)[0]+E)))
mean=(tweight@(r*r))/tweight.sum()
A=np.array([1.,-1.,0.])
k=.047
q=np.array([2.,-1.,2.])/3
J=np.array([.21,.14,-.14])
assert abs(q@J)<1.e-15
times=np.linspace(0.,5.,61)
def slow(a,b):
    def rhs(t,v):
        n,l=v[:3],v[3:]
        return np.r_[a*B*np.cross(l,n),-b*2*k*mean*np.cross(n,A*n)]
    sol=solve_ivp(rhs,(0.,times[-1]),np.r_[q,J],t_eval=times,
        rtol=1.e-12,atol=1.e-14,method='DOP853')
    n,l=sol.y.T[:,:3],sol.y.T[:,3:]
    return l,.5*B*(l*l).sum(1)+k*mean*(n*n*A).sum(1)
ref,H=slow(1,1)
inv=slow(1,-1)[0]
half=slow(1,.5)[0]
assert np.ptp(H)<1.e-10
print('B %.8f  mean r^2 %.8f  H range %.3e'%(B,mean,np.ptp(H)))
def orbit(d):
    j=d*np.linalg.norm(J)
    ri,ro=star.turns(E,c,j*j)
    def rhs(t,u):
        x=u[:3]
        r=np.linalg.norm(x)
        f=-star.profile(r)[1]/r**3
        return np.r_[u[3:],f*x-2*d*d*k*A*x]
    sol=solve_ivp(rhs,(0.,times[-1]/d),np.r_[ro*q,d*np.cross(J,q)/ro],
       t_eval=times/d,rtol=1.e-11,atol=1.e-13,method='DOP853')
    y=sol.y.T
    return np.cross(y[:,:3],y[:,3:])/d
last=[]
for d in (.08,.04,.02,.01):
    obs=orbit(d)
    vals=[np.sqrt(np.mean(((u-obs)**2).sum(1))) for u in (ref,inv,half,np.tile(J,(len(times),1)))]
    print('d %.3g  rms %.7f  reversed %.7f  half %.7f  free %.7f'%(d,*vals))
    assert vals[0]<min(vals[1:])*.3
    last.append(vals[0])
assert last[-1]<last[0]*.25
print('PASS Cartesian angular momentum tracks the slow torque, sign and free controls fail')
