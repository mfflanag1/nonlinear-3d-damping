"""Lane--Emden in central enthalpy units. The stellar surface is an ODE event."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

zz, ww = leggauss(128)
ang = np.pi*(zz+1)/2

class Star:
    def __init__(self,k):
        self.n = n = k+1.5
        def rhs(r,z):
            y,m = z
            return -m/r**2,r*r*max(0.,y)**n
        def edge(r,z):
            return z[0]
        edge.terminal = True
        r0 = 1e-6
        sol = solve_ivp(rhs,[r0,2e3],[1-r0**2/6,r0**3/3],
                        method="DOP853",rtol=3e-13,atol=1e-15,
                        dense_output=True,events=edge,max_step=.05)
        assert sol.success and len(sol.t_events[0])==1
        self.R = sol.t_events[0][0]
        self.M = sol.y_events[0][0,1]
        self.sol = sol.sol
        self.e0 = -self.M/self.R

    def values(self,r):
        R,M = self.R,self.M
        y,m = self.sol(np.minimum(r,R))
        return np.where(r<R,self.e0-y,-M/r), np.where(r<R,m,M), np.where(r<R,np.maximum(y,0.)**self.n,0.)

    def slope(self,r):
        return float(self.values(r)[1]/r**2)

    def effective(self,r,j):
        return self.values(r)[0]+.5*(j/r)**2

    def moment(self,c):
        return np.sqrt(c**3*self.slope(c))

    def orbit(self,c,b):
        j = self.moment(c)
        E = self.effective(b,j)
        assert b>c and E<0
        a = brentq(lambda r:self.effective(r,j)-E,.00001*c,c,xtol=1e-14)
        d = .5*(b-a)
        r = .5*(b+a)-d*np.cos(ang)
        v = np.sqrt(2*(E-self.effective(r,j)))
        I = np.dot(v*np.sin(ang),ww)*d/2
        H = np.pi*d*np.dot(np.sin(ang)/v,ww)
        return j,E,I,H
