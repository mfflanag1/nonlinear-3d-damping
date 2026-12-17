"""Independent Lane-Emden star and orbit integrals in s=r^2 (auditor's own code, catch-up audit)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
class Star:
    def __init__(self, n, rtol=2.5e-14):
        self.n=n
        r0=1e-3
        y0=1-r0**2/6+n*r0**4/120-n*(8*n-5)*r0**6/15120
        yp0=-r0/3+n*r0**3/30-n*(8*n-5)*r0**5/2520
        def rhs(r,Y): return [Y[1], -max(Y[0],0.0)**n-2*Y[1]/r]
        ev=lambda r,Y: Y[0]; ev.terminal=True; ev.direction=-1
        sol=solve_ivp(rhs,[r0,1e7],[y0,yp0],method='DOP853',rtol=rtol,atol=1e-300,dense_output=True,events=ev,first_step=1e-3)
        assert len(sol.t_events[0])==1, 'surface not reached'
        self.R=sol.t_events[0][0]; self.sol=sol.sol; self.r0=r0
        self.MR=-self.R**2*self.yp(self.R)
    def y(self,r):
        r=np.asarray(r,float); out=np.where(r<self.r0, 1-r**2/6+self.n*r**4/120, self.sol(np.clip(r,self.r0,self.R))[0])
        return np.maximum(out,0.0)
    def yp(self,r):
        r=np.asarray(r,float); return np.where(r<self.r0, -r/3+self.n*r**3/30, self.sol(np.clip(r,self.r0,self.R))[1])
    def milne(self,r):
        y=self.y(r); yp=self.yp(r); M=-r**2*yp
        return dict(g=M/r, m=r**3*y**self.n/M, t=-self.n*r*yp/y)
    # orbit quantities, E in (-1,0): A(s)=2(E+y)
    def A(self,s,E): return 2*(E+self.y(np.sqrt(s)))
    def F(self,s,E): return s*self.A(s,E)
    def f(self,s,E):  # f=g-A=-F'
        r=np.sqrt(s); return -r*self.yp(r)-self.A(s,E)
    def sE(self,E): return self.R**2 if E>=0 else brentq(lambda s:self.A(s,E),1e-14,self.R**2,xtol=1e-15,rtol=1e-15)
    def circ(self,E):
        c=brentq(lambda s:self.f(s,E),1e-12,self.sE(E)*(1-1e-13),xtol=1e-16,rtol=1e-15); return c,self.F(c,E)
    def turns(self,E,j):
        c,Fc=self.circ(E); L=j*j
        a=brentq(lambda s:self.F(s,E)-L,0.0,c,xtol=1e-17,rtol=1e-15)
        b=brentq(lambda s:self.F(s,E)-L,c,self.sE(E),xtol=1e-17,rtol=1e-15)
        return a,b
    def TD(self,E,j,N=160):
        """T=int ds/sqrt(P), Delta=j int ds/(s sqrt P), Gauss-Chebyshev in s."""
        a,b=self.turns(E,j); ph=(np.arange(N)+0.5)*np.pi/N
        s=0.5*(a+b)+0.5*(b-a)*np.cos(ph); P=self.F(s,E)-j*j; Q=P/((s-a)*(b-s))
        T=np.pi/N*np.sum(1/np.sqrt(Q)); D=j*np.pi/N*np.sum(1/(s*np.sqrt(Q)))
        return T,D
def richardson(fun,x,h):
    d1=(fun(x+h)-fun(x-h))/(2*h); d2=(fun(x+h/2)-fun(x-h/2))/h
    return (4*d2-d1)/3
