"""Time integration in a prescribed spherical, time-varying force.
Extra mass fraction d^2 is redistributed in an oscillating sphere.
This tests the orbit comparison only, not self-consistent VP dynamics.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid,simpson

def step(x):
    a=np.clip(x,1.e-8,1-1.e-8)
    return 1/(1+np.exp(np.clip(1/a-1/(1-a),-100,100))) * (x>0)

def witness(d,y):
    eta=.006
    g=.2-(y-1)**2
    h=g*step((y-eta)/eta)*step((2-y)/.5)
    bump=step(2*(y-2))*step(2*(3-y))
    W=(1+d*y)**2
    return h-simpson(W*h,x=y)/simpson(W*bump,x=y)*bump
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.interpolate import CubicHermiteSpline
def run(k):
    def rhs(r,y):return [y[1],-2*y[1]/r-max(y[0],0.)**(k+1.5)]
    a=1.e-6
    def zero(r,y):return y[0]
    zero.terminal=True
    sol=solve_ivp(rhs,[a,3000],[1-a*a/6,-a/3],events=zero,dense_output=True,
                  rtol=3.e-14,atol=3.e-16,method="DOP853")
    R=sol.t_events[0][0]
    M=-sol.sol(R)[1]*R**2
    x=R*np.linspace(0,1,18001)**1.35
    value,grad=sol.sol(np.maximum(a,x))
    value[0],grad[0],value[-1]=1.,0.,0.
    Y=CubicHermiteSpline(x/R,value*R/M,grad*R**2/M)
    dY=Y.derivative()

    Ygrid=np.linspace(-.1,3.1,80001)
    # Uniform limiting law and three trajectories entering the star.
    n=64
    yi=np.r_[(np.arange(n)+.5)/n,-.35,-.25,-.08]
    times=np.linspace(0,2*np.pi,1601)
    err=[]
    for d in (.01,.005,.0025,.00125):
        lam=1+.0005*np.cos(np.arange(len(yi)))
        w0=.0005*np.sin(3*np.arange(len(yi)))
        W=witness(d,Ygrid)
        ell=1+d*lam
        r0=1+d*yi
        # Integrate in Cartesian coordinates so angular momentum and the
        # radial restoring term are not built into the discrete dynamics.
        def move(t,Z):
            x,y,vx,vy=Z.reshape(4,-1)
            r=np.hypot(x,y)
            enclosed=np.where(r<1,-r*r*dY(np.minimum(1,r)),1.)
            s=1.14+.08*np.sin(2*t+.1)
            enclosed=(1-d*d)*enclosed+d*d*np.minimum((r/s)**3,1.)
            return np.r_[vx,vy,-x*enclosed/r**3,-y*enclosed/r**3]
        sol=solve_ivp(move,[0,2*np.pi],
                      np.r_[r0,np.zeros(len(r0)),d*w0,np.sqrt(ell)/r0],
                      method='DOP853',rtol=3e-12,atol=3e-14,t_eval=times)
        X,Yp,u,v=sol.y.reshape(4,len(yi),-1)
        assert sol.success and np.max(abs((X*v-Yp*u)**2-ell[:,None]))<1e-9
        y=(np.hypot(X,Yp)-1)/d
        approx=(lam+np.outer(np.cos(times),yi-lam)+np.outer(np.sin(times),w0)).T
        err.append(np.max(abs(y-approx)))
        obs=np.interp(y,Ygrid,W,left=0,right=0)
        sig=simpson(obs,x=times)/(2*np.pi)
        en=(.5*(ell/r0**2+(d*w0)**2)-np.where(r0<1,1+Y(np.minimum(r0,1)),1/r0)+.5/ell)/d**2
        print("k %.2f d %.5f max err %.3e Q %.6f mean %.6f initial %.6f min gap %+.5f"%
              (k,d,err[-1],en[:n].mean(),sig[:n].mean(),obs[:n,0].mean(),min(sig+en-.2)))
        assert sig[:n].mean()>.02 and obs[:n,0].mean()<0
        assert en[:n].mean()<1/6+.002 and min(sig+en-.2)>-3*d
    assert .09<err[-1]/err[0]<.17
for k in (1.01,1.5,2.75,3.46):run(k)
print("PASS physical orbit comparisons and signed time averages.")
