"""Dimensionless shooting. The first zero and mass set the units."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre
class Star:
    def __init__(self,k):
        self.k=k
        self.n=k+1.5
        def rhs(x,z):
            u,m=z
            return [-m/x**2,x*x*max(u,0)**self.n]
        def end(x,z):
            return z[0]
        end.terminal=True
        h=1e-6
        sol=solve_ivp(rhs,[h,4000],[1-h*h/6,h**3/3],events=end,
                      dense_output=True,rtol=4e-13,atol=4e-15,method='DOP853')
        assert sol.success and sol.status==1
        self.sol=sol.sol
        self.rc=sol.t[-1]
        self.mc=sol.y[1,-1]
    def get(self,r):
        x=np.asarray(r)*self.rc
        y,m=self.sol(np.clip(x,1e-6,self.rc))
        return np.where(x<=self.rc,y,0.), np.where(x<1e-6,x**3/3,m)
    def U(self,r):
        r=np.asarray(r)
        y,_=self.get(r)
        return np.where(r<=1.,-1.-self.rc/self.mc*y,-1/np.maximum(r,1e-15))
    def mass(self,r):
        return self.get(r)[1]/self.mc
    def rho(self,r):
        return self.rc**3/(4*np.pi*self.mc)*self.get(r)[0]**self.n
    def constants(self,a,b):
        e=(b*self.U(np.sqrt(b))-a*self.U(np.sqrt(a)))/(b-a)
        return e,2*a*(e-self.U(np.sqrt(a)))
    def period(self,a,b,N=128):
        e,l=self.constants(a,b)
        z,q=gauss(N)
        phi=.5*np.pi*(1+z)
        s=a+(b-a)*np.sin(.5*phi)**2
        D=2*s*(e-self.U(np.sqrt(s)))-l
        assert np.all(D>0)
        return .5*np.pi*np.dot(q,np.sqrt((s-a)*(b-s)/D))
from functools import lru_cache
gauss=lru_cache(None)(roots_legendre)

