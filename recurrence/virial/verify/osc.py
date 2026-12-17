"""Squared-radius shooting. Variations are at fixed physical time."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import make_interp_spline
from star import Star

class Model:
    def __init__(self,k,dx=.04):
        self.star=h=Star(k)
        grid=np.arange(0,60+dx,dx)
        U=h.values(np.sqrt(np.maximum(grid,1e-16)))[0]
        self.B=make_interp_spline(grid,2*grid*U,k=5)
        self.P=self.B.derivative()
        self.D=self.P.derivative()
        self.e0=h.e0

    def Eder(self,u,v):
        E=.5*(self.B(v)-self.B(u))/(v-u)
        return E,np.array([2*E-self.P(u),self.P(v)-2*E])/(2*(v-u))

    def shoot(self,s,p,E,t,event=False,small=False):
        # columns of the derivative with respect to s,p,E
        def rhs(t,h):
            x,y,a,b,c,e,f,g=h
            j=-self.D(x).item()
            return (2*y,2*E-self.P(x).item(),2*e,2*f,2*g,j*a,j*b,2+j*c)
        def turn(t,h):
            return h[1]
        turn.direction=-1
        turn.terminal=True
        sol=solve_ivp(rhs,(0,t),(s,p,1,0,0,0,1,0),method='DOP853',
                      rtol=2e-10 if not small else 4e-12,atol=2e-12 if not small else 4e-14,
                      events=turn if event else None)
        assert sol.success
        if event:
            assert sol.status==1
        end=sol.y[:,-1]
        return sol.t[-1],end[:2],end[2:].reshape(2,3)

    def period(self,u,v,small=False):
        E,d=self.Eder(u,v)
        half,q,A=self.shoot(u,0.,E,50.,True,small)
        assert abs(q[0]-v)<5e-8
        DT=-2*(A[1,0]*np.array([1.,0.])+A[1,2]*d)/(2*E-self.P(v))
        return 2*half,DT

    def near(self,u,v,i,t):
        E,d=self.Eder(u,v)
        _,q,A=self.shoot((u,v)[i],0.,E,t)
        return q,A[0,0]*np.eye(2)[i]+A[0,2]*d
