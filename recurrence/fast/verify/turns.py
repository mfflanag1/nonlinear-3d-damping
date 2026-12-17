"""Integrate the orbit in physical time. Compare to the normalized potential
drop and its mass-slope derivative. All radii are in Lane-Emden units."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

class Star:
    def __init__(self,k):
        self.n=k+1.5
        n=self.n
        def rhs(t,z):
            return [z[1],-2*z[1]/t-max(z[0],0.)**n]
        h=1.e-6
        sol=solve_ivp(rhs,[h,8.],[1-h*h/6,-h/3+n*h**3/30],
                      rtol=3e-14,atol=2e-15,method="DOP853",dense_output=True)
        assert sol.success
        self.y=sol.sol
    def mass(self,r):
        return -self.y(r)[1]*r**2
    def turns(self,a,R):
        x=a*R
        depth=self.y(np.array([x,R]))[0]
        j2=2*(depth[0]-depth[1])/(1/x**2-1/R**2)
        return np.sqrt(j2),.5*j2/R**2-depth[1]
    def orbit(self,a,R):
        j,E=self.turns(a,R)
        assert E<0
        def rhs(s,y):
            r,w,phi=y
            return [w,(j**2/r-self.mass(r))/r**2,j/r**2]
        def outer(s,y): return y[1]
        outer.terminal=True
        outer.direction=-1
        sol=solve_ivp(rhs,[0,90],[a*R,0.,0.],rtol=8.e-13,atol=2e-14,
                      method="DOP853",events=outer)
        assert sol.status==1 and abs(sol.y[0,-1]-R)<1.e-8
        return 2*sol.y[2,-1]
    def dilation(self,a,R):
        Z,w=leggauss(72)
        end=a**-2
        theta=(Z+1)*np.pi/4
        y=1+(end-1)*np.sin(theta)**2
        # Independent quadrature of the mass measure and its R derivative.
        def pair(l,u):
            h=(u-l)*.5
            z=l[:,None]+h[:,None]*(Z+1.)
            r=R/np.sqrt(z)
            psi,rp=self.y(r.ravel()).reshape(2,*r.shape)
            f=-rp*r*r/np.sqrt(z)
            g=r**3*psi**self.n/np.sqrt(z)
            return h*(f@w),h*(g@w)
        L,DL=pair(0*y+1,y)
        H,DH=pair(y,0*y+end)
        q=L/(L+H)
        dq=(DL*H-DH*L)/(L+H)**2/R
        gap=(end-1)*q-(y-1)
        assert np.all(gap>0.) and np.all(dq<0.)
        base=(end-1)*np.sin(2*theta)*np.pi/4/np.sqrt(y*gap)
        return w@base,w@(-.5*base*(end-1)*dq/gap)
if __name__=="__main__":
    for k in [1.01,1.5,2.,2.9,3.4]:
        s=Star(k)
        res=[]
        for a,R in [(.12,1.4),(.42,2.),(.68,2.7),(.93,2.6)]:
            theta,der=s.dilation(a,R)
            value=s.orbit(a,R)
            h=.0004
            diff=(s.orbit(a,R+h)-s.orbit(a,R-h))/(2*h)
            res.append([abs(value-theta),abs(der-diff),der,abs(-der-diff)])
        arr=np.array(res)
        print("k=%.2f angle err %.3g slope err %.3g min slope %.4f reversed error >= %.3f"%
              (k,max(arr[:,0]),max(arr[:,1]),min(arr[:,2]),min(arr[:,3])))
        assert max(arr[:,0])<1.e-6 and max(arr[:,1])<1.e-5 and min(arr[:,3])>1.e-3
    s=Star(2.)
    a=.76
    R=brentq(lambda y:s.dilation(a,y)[0]-4*np.pi/3,1.,3.6)
    v=s.orbit(a,R)
    print("odd order 3 crossing R=%.6f 3Delta-4pi=%.2e slope %.6f"%(R,3*v-4*np.pi,s.dilation(a,R)[1]))
    assert abs(3*v-4*np.pi)<1.e-6
    print("PASS 20 direct stellar orbits and one zero-frequency crossing")
