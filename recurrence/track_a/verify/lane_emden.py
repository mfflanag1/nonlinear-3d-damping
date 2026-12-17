"""Independent regular Lane--Emden solve and shell quadratures, 4*pi*rho=theta**n."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta,roots_legendre
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from functools import lru_cache
if not __debug__:raise RuntimeError("enable assertions")
pi=np.pi
@lru_cache(None)
def nodes(order):
    x,w=roots_legendre(order)
    return (x+1)*.5,w*.5
def quad(a,b,order):
    p,w=nodes(order)
    return a+(b-a)*p,(b-a)*w
class Star:
    def __init__(self,k):
        self.n=n=k+1.5
        self.k=k
        r=1e-6
        def rhs(r,X):
            y,d=X
            return [d,-max(y,0.)**n-2*d/r]
        def exit_surface(r,X):return X[0]
        exit_surface.terminal=True
        exit_surface.direction=-1
        sol=solve_ivp(rhs,(r,250.),[1-r*r/6+n*r**4/120,-r/3+n*r**3/30],
            method='DOP853',atol=2e-15,rtol=6e-14,events=exit_surface,dense_output=True,max_step=.04)
        assert sol.status==1
        self.R=R=sol.t[-1]
        self.e0=R*sol.y[1,-1]
        self.mass=-self.e0*R
        self.norm=1/(16*pi**2*np.sqrt(2)*beta(1.5,k+1))
        g=np.linspace(0,R,30001)
        self.f=CubicSpline(g,sol.sol(g)[0],bc_type=((1,0.),(1,sol.y[1,-1])))
        self.inv=CubicSpline(1-self.f(g),g)
        assert abs(self.f(0)-1)<5e-14
        rs,wt=quad(0,R,360)
        assert abs(np.sum(wt*rs**2*self.y(rs)**n)-self.mass)<1e-10
    def y(self,r):
        return np.where(r<=self.R,self.f(r),self.e0+self.mass/np.maximum(r,self.R))
    def yp(self,r):
        return np.where(r<=self.R,self.f(r,1),-self.mass/np.maximum(r,self.R)**2)
    def radius(self,z):
        # z = e - min U.  Use the central expansion to start very small solves.
        x=np.where(z<.0001,np.sqrt(6*z)*(1+.15*self.n*z),self.inv(np.minimum(z,1.)))
        for i in range(4): x-=(1-self.y(x)-z)/(-self.yp(x))
        return x
    def pts(self,z,N=96):
        R=self.radius(z)
        a,w=quad(0,pi/2,N)
        r=R[...,None]*np.sin(a)
        dx=4*pi*r*r*R[...,None]*np.cos(a)*w
        u=self.y(r)+np.asarray(z)[...,None]-1
        assert np.all(u>0)
        return r,dx,u
    def G(self,z):return self.norm*(1-z)**self.k
