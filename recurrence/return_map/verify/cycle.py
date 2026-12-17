"""Solve the five critical-arc equations and test by a full delay integration."""
from osc import Model
import numpy as np
from scipy.optimize import root
from numpy.polynomial.legendre import leggauss

def arc(h,r,y,m):
    i=int(y<r)
    u,v=sorted((r*r,y*y))
    T,P=h.period(u,v)
    E=h.Eder(u,v)[0]
    c=m+.5
    lam=-P[i]/P[1-i]
    a,b=1/(2*c*P[0]*(2*E-h.P(u))),1/(2*c*P[1]*(h.P(v)-2*E))
    initial=[u,v,lam,b if i else -a,a if i else -b]
    def func(x):
        u,v,L,t,z=x
        X,U=h.near(u,v,i,t)
        Y,V=h.near(u,v,1-i,z)
        _,DT=h.period(u,v)
        d=V-L*U-c*DT*(2*Y[1])
        return [X[0]-r*r,Y[0]-y*y,Y[1]-L*X[1],d[0],d[1]]
    sol=root(func,initial,tol=2.e-10)
    residual=max(abs(np.array(func(sol.x))))
    assert residual<1e-7, (residual,sol.x)
    u,v,L,t,z=sol.x
    E=h.Eder(u,v)[0]
    assert E<h.e0 and 0<u<v
    T,_=h.period(u,v,True)
    lag=c*T+z-t
    X,_=h.near(u,v,i,t)
    Y,_=h.near(u,v,1-i,z)
    assert X[1]<0<Y[1]
    # Independent direct integration. Do not reduce the delay by any periods.
    _,R,A=h.shoot(r*r,X[1],E,lag,False,True)
    mis=max(abs(R[0]-y*y),abs(R[1]-Y[1]))
    err=max(abs(A[0]-[L,0.,0.]))
    bad=abs(h.shoot(r*r,X[1],E,lag+.08)[2][0,2])
    assert mis<1.e-6 and err<.0005 and bad>.01,(mis,err,bad)
    return [L,lam,lag,mis,err,bad,2*X[1],2*Y[1]]

def quadrature(h,r,y):
    # Arc-sine quadrature and five-point differences with no shooting.
    u,v=sorted((r*r,y*y))
    q,w=leggauss(80)
    t=np.sin(np.pi*(q+1)/4)**2
    def time(a,b):
        s=a+(b-a)*t
        D=((1-t)*h.B(a)+t*h.B(b)-h.B(s))/((s-a)*(b-s))
        return np.pi/2*w@(1/np.sqrt(D))
    g=.003
    def diff(f):
        return (f(-2*g)-8*f(-g)+8*f(g)-f(2*g))/(12*g)
    z=diff(lambda x:time(u+x,v))/diff(lambda x:time(u,v+x))
    return -z if r<y else -1/z

def test(k,m):
    h=Model(k)
    path=[.32,2.1,1.4,4.2,.32]
    z=[]
    for r,y in zip(path,path[1:]):
        a=arc(h,r,y,m)
        z.append(a)
        assert abs(a[1]-quadrature(h,r,y))<2.e-5
    slopes,limit,lags,steps,errs,bad,pi,pf=np.array(z).T
    ratio=slopes.prod()
    assert ratio<.9999 and np.all(pf-np.roll(pi,-1)>0)
    print(f"k={k:.2f} m={m} loop={ratio:.8f} limit={limit.prod():.8f} elapsed={lags.sum():.4f}")
    print(f"  direct endpoint err={max(steps):.2g} critical row err={max(errs):.2g} mistimed min={min(bad):.4g}")
    print(f"  min junction mismatch={min(pf-np.roll(pi,-1)):.6f}  repeated(100)={ratio**100:.6f}")

if __name__=="__main__":
    for k in (1.5,1.01,2.5,3.45):
        test(k,24)
