"""Direct event counts on a disk and a nonlinear, time-dependent field.
Evaluate the smooth action defect along two paths. Compare to an analytic
endpoint formula using the disk image, independently of event times.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.stats import qmc
from star import Star
s=Star(1.5)
R=np.linspace(.35,3.,2600)
U=CubicSpline(R,s.values(R)[0])
j=.62
A,B=.34,.22
def flow(t,z):
    r,w,L=z.reshape(3,-1)
    extra=.035*np.sin(1.3*t)
    return np.r_[w,(j**2/r**3-U(r,1)-extra*r),.5*w**2-.5*(j/r)**2-U(r)-.5*extra*r*r]
def disk(x,y):
    return 1.63+A*x,.135+B*y+.19*A*x

t=1.35
q=2*np.pi*np.arange(8192)/8192
x,y=np.r_[.66,-.6,np.cos(q)],np.r_[.46,-.31,np.sin(q)]
r,w=disk(x,y)
sol=solve_ivp(flow,(0,t),np.r_[r,w,np.zeros(len(r))],rtol=1.e-11,atol=1.e-13,method="DOP853")
assert sol.success
rf,wf,act=sol.y[:,-1].reshape(3,-1)
def primitive(r,w):
    lo,hi=r[:2]
    R,W=np.tile(r[2:],3),np.tile(w[2:],3)
    n=len(r)-2
    i=r[2:].argmin()
    k=r[2:].argmax()
    if k<i:k+=n
    assert min(np.diff(R[i:k+1]))>0 and min(-np.diff(R[k:i+n+1]))>0
    grid=np.linspace(hi,lo,1500)
    wa=np.interp(grid,R[i:k+1],W[i:k+1])
    wb=np.interp(grid,R[k:i+n+1][::-1],W[k:i+n+1][::-1])
    return np.trapezoid((wa+wb)/2,grid)
goal=primitive(rf,wf)-primitive(r,w)
# The relative ODE has coefficient below (pi/t)^2 throughout. Check
# the radial domain with the actual path ensemble prior to using one sign flip.
X=qmc.Sobol(2,seed=452).random_base2(16)
rr,ww=disk(np.sqrt(X[:,0])*np.cos(2*np.pi*X[:,1]),np.sqrt(X[:,0])*np.sin(2*np.pi*X[:,1]))
r0=rr.copy()
h=t/180
bounds=[]
for i in range(180):
    bounds.append((min(rr),max(rr)))
    ww+=h/2*(j*j/rr**3-U(rr,1)-.035*np.sin(1.3*i*h)*rr)
    rr+=h*ww
    ww+=h/2*(j*j/rr**3-U(rr,1)-.035*np.sin(1.3*(i+1)*h)*rr)
g=np.linspace(np.min(bounds)-.04,np.max(bounds)+.04,1000)
assert np.max(3*j*j/g**4+U(g,2)+.035)<(np.pi/t)**2
N=np.mean((r0[None,:]-r[:2,None])*(rr[None,:]-rf[:2,None])<0,axis=1)
obs=act[0]-act[1]
corr=np.pi*A*B/2*(N[0]-N[1])
print(f"meetings={N[0]:.5f},{N[1]:.5f} action={obs:.7f} endpoint={goal:.7f} corrected error={abs(obs-corr-goal):.4g}")
assert abs(obs-corr-goal)<.00016 and abs(obs-goal)>.002
print("PASS nonlinear time-dependent meeting count. Bare action difference fails.")
