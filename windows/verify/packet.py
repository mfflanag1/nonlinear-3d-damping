"""Velocity slice of the odd packet test in Proposition 12.
Integrate real trajectories and their Cartesian first variations for
the full time triangle. Compare against an independent period derivative
and first harmonic. This tests the free pairing, not a Vlasov solution."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from star import Star,gauss
s=Star(1.5)
r0,w0,u=.117,.45,1.40
l=(r0*u)**2
def info(w):
    E=s.U(r0)+.5*(w*w+u*u)
    assert E < -1
    D=lambda r: 2*r*r*(E-s.U(r))-l
    a=brentq(D,0,r0)
    b=brentq(D,r0,1.)
    return 2*np.pi/s.period(a*a,b*b,144)
tau=info(w0)
slope=(info(w0+.0002)-info(w0-.0002))/.0004
period=2*np.pi/tau
r=np.linspace(.001,1,6001)
c=CubicSpline(r,-s.mass(r)/r**3)
def rhs(t,z):
    x,y,v,w,dx,dy,dv,dw=z.reshape(8,-1)
    R=np.hypot(x,y)
    assert np.all((R>.001)&(R<1.))
    C=c(R)
    dC=c(R,1)*(x*dx+y*dy)/R
    return np.array([v,w,C*x,C*y,dv,dw,C*dx+dC*x,C*dy+dC*y]).ravel()
def solve(W,t,T):
    q=W*0
    init=np.array([q+r0,q,W,q+u,q,q,q+1,q])
    sol=solve_ivp(rhs,[0,T],init.ravel(),t_eval=t,method="DOP853",
                  rtol=1e-10,atol=3e-12)
    assert sol.success
    return sol.y.reshape(8,len(q),-1)
a,da=gauss(96)
time=(1+a)*period/2
x,y=solve(np.array([w0]),time,period)[:2,0]
V1=np.dot((x*x+y*y)*np.cos(tau*time),da/2)
assert abs(V1)>1e-4 and abs(slope)>.01
b,db=gauss(10)
xi=.34*b/abs(slope)
weight=.34*db/abs(slope)*(1-b*b)**3
t=(1+a)*.5
prediction=w0*slope*V1*weight@np.cos(slope*xi[:,None]*t)@(t*(1-t)*da/2)
print("omega %.6f slope %.6f V1(real) %.7g leading %.8g"%(tau,slope,V1,prediction))
def run(N):
    T=N*period
    # Midpoint rule only for the outer integral, exact inner s integral.
    t=(np.arange(160*N)+.5)*period/160
    W=w0+xi/T
    W=np.r_[W,-W]
    x,y,_,_,dx,dy,_,_=solve(W,t,T)
    M=(np.r_[weight,weight]*W)@(2*(x*dx+y*dy))
    def obs(k):
        # (integral exp(-i*tau*s) cos(k*tau*s) ds)
        def primitive(z):
            return T-t if z==0 else np.expm1(1j*z*(T-t))/(1j*z)
        H=(primitive(tau*(k-1))+primitive(-tau*(k+1)))*.5
        return (np.exp(-1j*tau*t)*H)@M*(period/160)/T**3
    rat=obs(1)/(1j*prediction)
    miss=abs(obs(1.31)/prediction)
    print("periods %d ratio %.6f%+.6fi detuned %.6f"%(N,rat.real,rat.imag,miss))
    return abs(rat-1),miss
a0,b0=run(12)
a1,b1=run(48)
assert a1<.07 and b1<.07 and a1<a0*.5 and b1<b0*.55
print("PASS time triangle, signed velocity pair and detuned control.")
