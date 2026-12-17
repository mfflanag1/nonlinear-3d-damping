"""Differentiate a changing radial chart by actual perturbed orbits. Work in R=M=1 units."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.optimize import brentq

class Star:
    def __init__(self,k):
        n=self.n=k+1.5
        def eq(r,Y):
            return Y[1],-2*Y[1]/r-max(0.,Y[0])**n
        def edge(r,Y):
            return Y[0]
        edge.terminal=True
        sol=solve_ivp(eq,(1.e-7,4000),[1-1.e-14/6,-1.e-7/3],
            events=edge,method='DOP853',rtol=4.e-14,atol=2.e-16,dense_output=True)
        assert sol.success
        self.R=R=sol.t_events[0][0]
        self.g=g=-R*sol.y[1,-1]
        self.c=R**2*g**(n-1)
        self.sol=sol.sol
    def U(self,r):
        r=np.asarray(r)
        return np.where(r>=1,-1/np.maximum(1.,r),-1-self.sol(np.minimum(r,1)*self.R)[0]/self.g)
    def j(self,E,r):
        return r*np.sqrt(2*(E-self.U(r)))

def Q(r):return (r*r+.22)**(-.5)
def solve(star,j,E,l):
    def gap(r):return 2*r*r*(E-star.U(r)-l*Q(r))-j*j
    # Find an interior point with positive radial kinetic energy.
    seek=np.r_[np.geomspace(.00001,1.,80),np.linspace(1.,4.,500)]
    r0=seek[np.argmax(gap(seek))]
    assert gap(r0)>0
    b=brentq(gap,r0,12.,xtol=1.e-15)
    def force(t,Y):
        r=np.hypot(Y[0],Y[1])
        m=1 if r>=1 else -star.R*r*r*star.sol(star.R*r)[1]/star.g
        return np.r_[Y[2:],Y[:2]*(l*Q(r)**3-m/r**3)]
    def inner(t,Y):return np.dot(Y[:2],Y[2:])
    inner.direction=1
    inner.terminal=True
    sol=solve_ivp(force,(0,36),[b,0,0,j/b],events=inner,rtol=1.e-13,
                  atol=2.e-15,method='DOP853',dense_output=True)
    assert sol.success and sol.status==1
    u=np.pi/sol.t[-1]
    return u,lambda a:np.linalg.norm(sol.sol(a/u)[:2],axis=0)
def trial(k,E,j):
    star=Star(k)
    t=.94
    u,path=solve(star,j,E,0.)
    r=path(t)
    def direct(l):
        freq,P=solve(star,j,E+l*Q(r),l)
        return np.array([freq,brentq(lambda a:P(a)-r,.5*t,1.6*t)])
    def predicted(h):
        freq,P=solve(star,j,E+h,0.)
        x,w=roots_legendre(280)
        avg=.5*w@Q(P(np.pi*(1+x)/2))
        prim=t/2*w@Q(P(t*(1+x)/2))-t*avg
        return np.array([freq,avg,prim/freq])
    h=min(3.e-6,2.e-4*(E+.5/j**2)) if j>1 else 3.e-6
    def D(fun,step):
        return (8*(fun(step)-fun(-step))-(fun(2*step)-fun(-2*step)))/(12*step)
    ref=D(direct,h)
    ue,ae,be=D(predicted,h)
    pred=np.array([ue*(Q(r)-predicted(0.)[1])+u*ae,-u*be])
    err=np.max(abs(ref-pred)/(1+abs(ref)))
    miss=abs(u*ae)/(1+abs(ref[0]))
    rev=abs(2*u*be)/(1+abs(ref[1]))
    print('k %.2f j %.4f turns %.5g %.5g twist %.6g error %.3g omit %.3g reverse %.3g'%(
        k,j,path(np.pi),path(0.),ue,err,miss,rev))
    assert err<.001 and ue<0 and min(miss,rev)>.005
if __name__=='__main__':
    for k in (1.1,2.,3.2):
        trial(k,-.46,.014)
        trial(k,-.38,.73)
    for e in [.23,.054,.018]:
        trial(2.,-.32,np.sqrt((1-e*e)/.64))
    print('PASS moving angle and frequency on plunging and nearly circular stellar orbits, both controls fail')
