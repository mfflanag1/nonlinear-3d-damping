"""Cartesian orbits in the interior of a polytrope, U(0) = -1.
One signed radial passage is measured by the NEXT apocenter event."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

class Star:
    def __init__(self,k):
        n=k+1.5
        def rhs(x,y):
            return [y[1],-max(y[0],0.)**n-2*y[1]/x]
        h=1.e-6
        sol=solve_ivp(rhs,[h,4.0],[1-h*h/6.,-h/3.+n*h**3/30.],
                      rtol=4.e-14,atol=1.e-15,dense_output=True,method='DOP853')
        assert sol.success
        grid=np.linspace(0.,4.,8193)
        self.U=CubicSpline(grid,-sol.sol(grid)[0],bc_type=((1,0.),(1,-sol.y[1,-1])))
        self.Up=self.U.derivative()
        self.n=n

    def ra(self,E,j):
        r=brentq(lambda x:self.U(x)-E,1.e-5,3.99)
        if j==0: return r
        return brentq(lambda x:self.U(x)+.5*(j/x)**2-E,.8*r,1.001*r)

    def passage(self,E,j):
        R=self.ra(E,j)
        def rhs(t,z):
            x,y,v,w=z[:4]
            r=np.hypot(x,y)
            m=self.Up(r)/r if r>1.e-9 else 1./3.
            return [v,w,-m*x,-m*y,r*r]
        def apo(t,z): return z[0]*z[2]+z[1]*z[3]
        apo.direction=-1
        apo.terminal=True
        init=[R,0.,0.,j/R,0.]
        start=solve_ivp(rhs,[0,.1],init,method='DOP853',rtol=1e-12,atol=3e-15)
        sol=solve_ivp(rhs,[.1,80],start.y[:,-1],events=apo,
                      method='DOP853',rtol=1e-12,atol=3e-15)
        assert sol.status==1
        x,y,v,w,I=sol.y[:,-1]
        assert abs(np.hypot(x,y)-R)<3.e-9 and abs(x*w-y*v-j)<2.e-10
        T=sol.t[-1]
        return np.pi/T,np.arctan2(-y,-x)/T,I/T

    def jc(self,E,omega):
        return brentq(lambda j:self.passage(E,j)[1]-omega,0.,.24,xtol=1.e-13)
