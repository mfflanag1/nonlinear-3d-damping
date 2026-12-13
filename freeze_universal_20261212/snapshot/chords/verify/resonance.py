"""Apsidal geometry by split quadrature and the differentiated Binet ODE.
The two solvers use the same equilibrium but different time variables.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'verify'))
from star import Star
import numpy as np
from scipy.optimize import brentq

def turns(g,a,b):
    if b<a:return turns(g,b,a)
    if b-a<1e-8*b:raise ValueError('use circular formula')
    ya,yb=g.ym(np.sqrt([a,b]))[0]
    e=(b*yb-a*ya)/(b-a)
    # Split the integration at approximately geometric angular scales
    # to resolve the boundary layer when b/a is large.
    f=np.sqrt(a/b)
    h=[0.]
    while f<.60:
        h.append(np.pi/2-2*np.arctan(f))
        f*=4
    h=np.array(sorted(h+[np.pi/2]))
    phi=(h[1:,None]+h[:-1,None]+np.diff(h)[:,None]*g.nodes)/2
    wt=(np.diff(h)[:,None]*g.wt/2).ravel()
    s=a*b/(b*np.cos(phi.ravel())**2+a*np.sin(phi.ravel())**2)
    Y=g.ym(np.sqrt(s))[0]
    def dd(u,U):
        near=abs(u-s)<2.e-5*u
        value=(u*U-s*Y)/np.where(near,1.,u-s)
        r=np.sqrt((s[near]+u)/2)
        if len(r):
            v,m=g.ym(r);value[near]=v-m/(2*r)
        return value
    Q=2*(dd(a,ya)-dd(b,yb))/(b-a)
    if not np.all(Q>0): raise ArithmeticError('Q')
    return 2*np.sqrt(2*(ya-e)/b)*(wt@Q**(-.5)),e
def sig(g,a,b): return turns(g,a,b)[0]
def diff(g,a,b,h=.0004):
    return (sig(g,a*(1+h),b)-sig(g,a*(1-h),b))/(2*h),(sig(g,a,b*(1+h))-sig(g,a,b*(1-h)))/(2*h)

def test(g,r,q): # r array variable end, q fixed original radius
    t=q/r
    Y,M=g.ym(r)
    y,m=g.ym(q)
    h0=m/M
    p=g.g*r**3*Y**g.n/M
    B=2*(y-Y)*q/M/(1-t*t)
    return (-(1-t*t)*p/t-B-t+2/B+(1-t*B)**2/(B-h0))/(1-t)**2

from scipy.integrate import solve_ivp
from scipy.special import beta,roots_legendre
class Deep(Star):
    def __init__(self,k):
        self.k=k; self.n=k+1.5
        self.c=4*np.pi*np.sqrt(2)*beta(1.5,k+1); self.g=4*np.pi*self.c
        # Evolve with log radius, using the central leading mass at r=exp(-14)
        def rhs(u,A):
            r=np.exp(u)
            return -A[1]/r,self.g*r**3*max(0.,A[0])**self.n
        def stop(u,A):return A[0]
        stop.terminal=True
        eq=solve_ivp(rhs,[-14,22],[1.-self.g*np.exp(-28)/6,self.g*np.exp(-42)/3],events=stop,dense_output=True,
                     method='DOP853',rtol=3.e-14,atol=6.e-16,max_step=.012)
        if not eq.success or len(eq.t_events[0])==0: raise ArithmeticError('surface')
        self.R=np.exp(eq.t[-1]);self.M=eq.y[1,-1];self.E0=-self.M/self.R
        self.sol=lambda r:eq.sol(np.log(r))
        self.nodes,self.wt=roots_legendre(56)
    def jc(self,e):
        rc=brentq(lambda r:self.ym(r)[0]-e-self.ym(r)[1]/(2*r),1.e-5,self.R)
        return rc,np.sqrt(rc*self.ym(rc)[1])
    def roots(self,e,j):
        rc,jc=self.jc(e)
        def H(r):return 2*(self.ym(r)[0]-e)*r*r-j*j
        return brentq(H,1e-5,rc,xtol=2e-15)**2,brentq(H,rc,self.R,xtol=2e-15)**2

def require(x,msg):
    if not x:raise ArithmeticError(msg)


def variational(g,a,b):
    # Hold the initial radius sqrt(a) fixed and vary log(b).
    ya,yb=g.ym(np.sqrt([a,b]))[0]
    e=(b*yb-a*ya)/(b-a)
    J=2*a*(ya-e)
    Hprime=2*(yb-e)-g.ym(np.sqrt(b))[1]/np.sqrt(b)
    dJ=b*Hprime/(1-b/a)
    initial=1/np.sqrt(a)
    def rhs(x,z):
        u,du,v,dv=z
        if u<1/g.R:
            M,dM=g.M,0.
        else:
            Y,M=g.ym(1/u)
            dM=-g.g*max(0,Y)**g.n/u**4
        return du,M/J-u,dv,(dM/J-1)*v-M/J*(dJ/J)
    def turn(x,z):return z[1]
    turn.terminal=True
    turn.direction=1 if a<b else -1
    sol=solve_ivp(rhs,[0,4],[initial,0.,0.,0.],events=turn,method='DOP853',
                  rtol=2.e-11,atol=3.e-14)
    require(sol.success and len(sol.t_events[0])==1,'Binet')
    z=sol.y[:,-1]
    require(abs(z[0]*np.sqrt(b)-1)<3e-7,('turn',z[0]*np.sqrt(b)))
    return 2*sol.t[-1],-2*z[3]/rhs(0,z)[1]


def run():
    for k in [1.001,1.1,1.25,1.5,2,2.5,3,3.2,3.4,3.49,3.499]:
        g=Deep(k)
        vals=[]
        for e in (0.,.05,.12,.20,.26,.33,.40):
            rc,jc=g.jc(e)
            Y,M=g.ym(rc)
            if 2/np.sqrt(1+g.g*rc**3*Y**g.n/M)<4/3+.003:continue
            def fn(z):return sig(g,*g.roots(e,z*jc))-4*np.pi/3
            z=brentq(fn,.001,.9999,xtol=2.e-13)
            a,b=g.roots(e,z*jc)
            da,db=diff(g,a,b,h=.002)
            P,A=variational(g,b,a)
            Q,B=variational(g,a,b)
            require(min(A,B,da,db)>0 and max(abs(P-4*np.pi/3),abs(Q-4*np.pi/3))<5e-7,
                    (k,e,P,Q,A,B,da,db))
            err=max(abs(da-A)/A,abs(db-B)/B)
            require(err<.005,('derivative',err,k,e,A,B,da,db))
            vals.append((z,A,B,err))
        z0,A0,B0,_=vals[0]
        print('k R count',k,g.R,len(vals),'vacuum j/jc and log derivatives',z0,A0,B0)
        print('min slopes and worst relative cross-check',*np.min(vals,axis=0)[1:3],max(r[-1] for r in vals))
    print('PASS sampled 4pi/3 turns, Binet variations and independent orbit integrals')


if __name__=='__main__':run()
