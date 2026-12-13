"""Dimensionless Lane-Emden orbit quadrature and independent Cartesian integrator."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import beta,roots_legendre

class Star:
    def __init__(self,k):
        self.k=k
        self.n=k+1.5
        self.c=4*np.pi*np.sqrt(2)*beta(1.5,k+1)
        self.g=4*np.pi*self.c
        def rhs(r,y):
            return -y[1]/r**2 if r else 0.,self.g*r*r*max(0.,y[0])**self.n
        def stop(r,y):return y[0]
        stop.terminal=True
        eq=solve_ivp(rhs,[0,200],[1.,0.],events=stop,dense_output=True,
                     method='DOP853',rtol=1.e-13,atol=3.e-15,max_step=.004)
        assert eq.success and len(eq.t_events[0])
        self.R=eq.t[-1];self.M=eq.y[1,-1];self.E0=-self.M/self.R
        self.sol=eq.sol
        self.nodes,self.wt=roots_legendre(112)
    def ym(self,r):return self.sol(r)
    def force(self,x):
        r=np.linalg.norm(x)
        if r<1.e-7:return self.g/3*x,np.eye(3)*self.g/3
        y,m=self.ym(r) if r<self.R else (0.,self.M)
        a=m/r**3
        return a*x,a*np.eye(3)+(self.g*max(y,0.)**self.n-3*a)*np.outer(x/r,x/r)
    def jc(self,e):
        rc=brentq(lambda r:self.ym(r)[0]-e-self.ym(r)[1]/(2*r),1.e-10,self.R)
        return rc,np.sqrt(rc*self.ym(rc)[1])
    def roots(self,e,j):
        rc,jc=self.jc(e)
        assert 0<j<jc and 0<=e<1
        def H(r):return 2*(self.ym(r)[0]-e)*r*r-j*j
        return brentq(H,0,rc,xtol=2e-15)**2,brentq(H,rc,self.R,xtol=2e-15)**2
    def orbit(self,e,j):
        a,b=self.roots(e,j)
        th=(self.nodes+1)*np.pi/4
        s=a+(b-a)*np.sin(th)**2
        def Q(s):
            return (2*s*(self.ym(np.sqrt(s))[0]-e)-j*j)/((s-a)*(b-s))
        T=(np.pi/2)*(self.wt@Q(s)**(-.5))
        # Transform the polar integral independently to resolve the inner turning radius.
        d=a*b/(b*np.cos(th)**2+a*np.sin(th)**2)
        ang=(np.pi/2)*j/np.sqrt(a*b)*(self.wt@Q(d)**(-.5))
        return np.array([T,ang])
    def freq(self,e,j):
        T,ang=self.orbit(e,j)
        return np.array([2*np.pi/T,ang/T])
    def state(self,e,j):
        a,b=self.roots(e,j)
        r=np.sqrt(.61*a+.39*b)
        w=np.sqrt(2*(self.ym(r)[0]-e)-j*j/r**2)
        return np.array([r,0.,0.,w,j/r,0.])
    def actions(self,z):
        r=np.linalg.norm(z[:3])
        return np.array([self.ym(r)[0]-.5*z[3:]@z[3:],np.linalg.norm(np.cross(z[:3],z[3:]))])
    def traj(self,z,t,variational=True,dense=False):
        def rhs(_,a):
            force,hess=self.force(a[:3])
            out=np.empty_like(a)
            out[:3]=a[3:6];out[3:6]=-force
            if variational:
                mat=a[6:].reshape(6,6)
                out[6:]=np.vstack((mat[3:],-hess@mat[:3])).ravel()
            return out
        val=solve_ivp(rhs,[0,t],np.r_[z,np.eye(6).ravel()] if variational else z,
                      method='DOP853',rtol=4.e-12,atol=1.e-13,dense_output=dense)
        assert val.success
        return val.sol if dense else val.y[:,-1]

