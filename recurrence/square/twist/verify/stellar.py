"""Lane--Emden equilibrium and independent physical-time orbits."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

GRID=(1.01,1.5,2.,2.5,3.,3.25,3.45)
ROOT=dict(xtol=6e-15,rtol=1e-14)

class Star:
    def __init__(self,k,initial_radius=1.e-4):
        n=self.n=k+1.5
        def rhs(r,state):
            y,mass=state
            return -mass/r**2,r**2*max(0.,y)**n
        def surface(r,state):
            return state[0]
        surface.terminal=True
        r=initial_radius
        ini=(1-r*r/6+n*r**4/120,r**3/3-n*r**5/30)
        sol=solve_ivp(rhs,(r,5000.),ini,method="DOP853",
                      events=surface,dense_output=True,rtol=4e-14,atol=2e-15)
        assert sol.status==1
        self.R=sol.t[-1]
        self.profile=sol.sol
        self.rmin=r

    def F(self,E,r):
        return 2*r**2*(E+self.profile(r)[0])

    def circle(self,E):
        def balance(r):
            y,mass=self.profile(r)
            return -y+mass/(2*r)-E
        c=brentq(balance,self.rmin,self.R,**ROOT)
        return c,np.sqrt(c*self.profile(c)[1])

    def turns(self,E,c,L):
        def P(r):
            return self.F(E,r)-L
        return (brentq(P,self.rmin,c,**ROOT),brentq(P,c,self.R,**ROOT))

    def orbit(self,E,j):
        # Cartesian Newton equations, using circle radius and angular speed
        # as units. First downward zero of x dot v terminates the half orbit.
        c,jc=self.circle(E)
        massc=jc*jc/c
        ri,ro=self.turns(E,c,j*j)
        def rhs(t,a):
            x,y,dx,dy=a
            r=np.hypot(x,y)
            h=self.profile(c*r)[1]/(massc*r**3)
            return dx,dy,-h*x,-h*y
        def apocenter(t,a):
            return a[0]*a[2]+a[1]*a[3]
        apocenter.direction=-1
        apocenter.terminal=True
        sol=solve_ivp(rhs,(0.,12.),[ri/c,0.,0.,j*c/(jc*ri)],events=apocenter,
                      method="DOP853",rtol=1.2e-12,atol=3e-14,max_step=.13)
        assert sol.status==1
        x,y=sol.y[:2,-1]
        assert abs(c*np.hypot(x,y)/ro-1)<3e-9
        # Choose the observed angle continuously, allowing precession.
        phi=np.unwrap(np.arctan2(sol.y[1],sol.y[0]))[-1]
        return np.array([2*sol.t[-1]*c*c/jc,2*phi])
