"""Lane-Emden equilibrium in units with unit central enthalpy and 4 pi rho=y^n."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre

class Star:
    def __init__(self,k):
        n=self.n=k+1.5
        self.k=k
        def rhs(r,z):
            return [z[1],-2*z[1]/r-max(z[0],0.)**n]
        def edge(r,z):return z[0]
        edge.terminal=True
        sol=solve_ivp(rhs,(1.e-6,3000.),[1-1.e-12/6,-1.e-6/3],
                      events=edge,rtol=6.e-14,atol=1.e-15,dense_output=True,
                      method='DOP853')
        assert sol.success
        self.R=sol.t[-1]
        self.M=-self.R**2*sol.y[1,-1]
        nodes=np.linspace(0.,min(self.R,8.),40001)
        self.y=CubicSpline(nodes,sol.sol(nodes)[0])
        self.sol=sol.sol
        self.rc=brentq(lambda r:2*sol.sol(r)[0]+r*sol.sol(r)[1],.1,self.R)
    def B(self,s):
        return -2*s*self.y(np.sqrt(s))
    def dB(self,s):
        return -2*self.y(np.sqrt(s))-np.sqrt(s)*self.y(np.sqrt(s),1)
    def pair(self,a,b):
        E=(self.B(b)-self.B(a))/(2*(b-a))
        return E,2*a*E-self.B(a)
    def freq(self,a,b):
        E,l=self.pair(a,b)
        s=a+(b-a)*np.sin(.5*phi)**2
        Q=(2*E*s-self.B(s)-l)/((b-s)*(s-a))
        return 2*np.pi/np.sum(pw/np.sqrt(Q))
t,u=roots_legendre(46)
phi=(1+t)*np.pi/2
pw=u*np.pi/2
