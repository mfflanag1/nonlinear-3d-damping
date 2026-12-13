"""Cartesian first and second variations. Unit central depth Lane-Emden stars.
No turning-root or angle derivatives in the solver."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

def solve(fun, z, times, tol=2e-11):
    r = solve_ivp(fun, [0, times[-1]], z, t_eval=times, method="DOP853",
                  rtol=tol, atol=tol*.02)
    assert r.success
    return r.y.T

J = np.block([[np.zeros((3,3)),np.eye(3)],[-np.eye(3),np.zeros((3,3))]])
A = np.array([[.5,.3,-.6],[.3,-.7,.25],[-.6,.25,.2]])

class Star:
    def __init__(self,k):
        n=self.n=k+1.5
        r=np.linspace(0,6,12001)
        def rhs(x,y):
            return [y[1], max(-y[0],0.)**n-2*y[1]/x]
        self.U=CubicSpline(r,solve_ivp(rhs,[1e-6,6],[-1+1e-12/6,1e-6/3],
                          method="DOP853",rtol=4e-14,atol=1e-15,dense_output=True
                          ).sol(r)[0],bc_type=((1,0.),"not-a-knot"))
    def terms(self,r):
        # U'(r)/r, and twice iterated (d/dr)/r
        n=self.n
        if r<.035:
            b=-n/30.
            c=(n*n/120+n*(n-1)/72)/7.
            d=(-n*c/6-n*(n-1)*n/720-n*(n-1)*(n-2)/1296)/9.
            return 1/3+r*r*(b+r*r*(c+d*r*r)),2*b+4*c*r*r+6*d*r**4,8*c+24*d*r*r
        a=float(self.U(r,1))/r
        u=max(-float(self.U(r)),0.)
        b=(u**n-3*a)/r**2
        return a,b,(-n*u**(n-1)*a-5*b)/r**2
    def orbit(self,z,times,w=None,kick=0.):
        def rhs(t,y):
            x=y[:3]
            a,b,c=self.terms(np.linalg.norm(x))
            C=-kick*(1+t)**(-2.4)*A
            dy=np.empty_like(y)
            dy[:3]=y[3:6]
            dy[3:6]=-a*x+C@x
            if len(y)>6:
                D=C-a*np.eye(3)-b*np.outer(x,x)
                h=y[6:42].reshape(6,6)
                dy[6:24]=h[3:].ravel()
                dy[24:42]=(D@h[:3]).ravel()
                u=h[:3]@w
                dy[42:45]=y[45:]
                dy[45:]=D@y[42:45]-b*(2*(x@u)*u+(u@u)*x)-c*(x@u)**2*x
            return dy
        init=z if w is None else np.r_[z,np.eye(6).ravel(),np.zeros(6)]
        return solve(rhs,init,times,1e-12 if w is None else 2e-11)
    def invariants(self,z):
        x,v=z[:3],z[3:]
        a=self.terms(np.linalg.norm(x))[0]
        C=lambda u:np.cross(u,np.eye(3)).T
        return np.r_[self.U(np.linalg.norm(x))+v@v/2,np.cross(x,v)],np.vstack(
              (np.r_[a*x,v],np.hstack((-C(v),C(x)))))

if __name__=="__main__":
    w=np.array([.31,-.14,.53,-.38,.21,.65])
    w/=np.linalg.norm(w)
    worst=0.
    for k in [1.01,1.5,3.35]:
        star=Star(k)
        r=1.4
        v=r*star.terms(r)[0]**.5
        zs=[[0,0,0,0,0,0],[.001,0,0,0,.0003,0],
            [1.8,0,0,0,0,0],[1.8,0,0,0,1e-5,0],
            [r,0,0,0,v,0],[r,0,0,0,v+1e-5,0],[1.6,0,0,-.1,.22,.1]]
        m=np.zeros(5)
        for z in map(lambda a:np.array(a,dtype=float),zs):
            times=[6.,14.,31.]
            y=star.orbit(z,times,w)
            h=1.2e-4
            left,right=[star.orbit(z+sign*h*w,times) for sign in [-1,1]]
            mid=star.orbit(z,times)
            for t,row,d1,d2 in zip(times,y,(right-left)/(2*h),(right+left-2*mid)/h**2):
                H=row[6:42].reshape(6,6)
                rel=lambda a,b:np.linalg.norm(a-b)/(1+np.linalg.norm(b))
                m=np.maximum(m,[np.linalg.norm(H)/(1+t),np.linalg.norm(row[42:])/(1+t)**2,
                   rel(H@w,d1),rel(row[42:],d2),np.linalg.norm(H.T@J@H-J)])
                worst=max(worst,rel(-row[42:],d2))
        print("k=%.2f scaled D %.3f D2 %.3f finite differences %.2e %.2e symplectic %.2e"%(k,*m))
        assert m[2]<2e-5 and m[3]<.005 and m[4]<2e-6
    print("wrong second variation sign, relative error %.3f"%worst)
    assert worst>1.
    print("PASS 21 initial states with three horizons each")
