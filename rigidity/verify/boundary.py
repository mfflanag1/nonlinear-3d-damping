"""Check a one-harmonic boundary jump by finite imaginary parts.
One ray at a time. Use actual angle from the Lane--Emden travel times.
An extra check samples T_ell on the energy edge via turning roots."""
import numpy as np
from scipy.optimize import brentq
from star import Star,gauss
def ray(k,y):
    s=Star(k)
    def orbit(R):
        a=R*y
        b=R*(1-y)
        E,L=s.constants(a,b)
        return a,b,E,L
    R_top=brentq(lambda r:orbit(r)[2]+1,1e-4,2.)
    R0=R_top*.615
    def wt(rs):
        a,b,E,L=orbit(np.atleast_1d(rs))
        N=256
        phi=np.pi*(np.arange(N)+.5)/N
        u=a[:,None]+(b-a)[:,None]*np.sin(.5*phi)**2
        D=2*u*(E[:,None]-s.U(np.sqrt(u.ravel())).reshape(u.shape))-L[:,None]
        dt=.5*np.pi/N*np.sqrt((u-a[:,None])*(b[:,None]-u)/D)
        T=2*dt.sum(axis=1)
        om=2*np.pi/T
        angle=om[:,None]*(dt.cumsum(axis=1)-dt/2)
        V=2*(np.cos(angle)*u*dt).sum(axis=1)/T
        def dD(x):
            return 2*(E-s.U(np.sqrt(x)))-s.mass(np.sqrt(x))/np.sqrt(x)
        mu=-dD(a)*dD(b)*(a+b)/(2*(b-a)*om)
        return om,k*(-1-E)**(k-1)*V**2*mu
    om,F=wt(R0)
    tau=om[0]
    h=R0*1.e-4
    slope=(wt(R0+h)[0][0]-wt(R0-h)[0][0])/(2*h)
    assert slope<0
    ref=np.pi*tau*F[0]/(-slope)
    def jump(rel):
        # panel refinement toward the pole, no singular change of variable
        eps=tau*rel
        x,w=gauss(24)
        t=np.r_[0,.38*R_top*2.**np.arange(-18,1)]
        pts=np.sort(np.r_[R0-t[1:],R0+t])
        a,b=pts[:-1,None],pts[1:,None]
        r=((a+b)/2+(b-a)*x/2).ravel()
        q=((b-a)*w/2).ravel()
        o,p=wt(r)
        return np.dot(q,p*o*eps/((o-tau)**2+eps**2))
    c=jump(1e-2)/ref
    f=jump(5e-5)/ref
    print("k %.2f y %.3f tau %.6f slope %.4f jump ratios %.7f %.7f wrong %.5f"%
          (k,y,tau,slope,c,f,f/(-slope)))
    assert abs(f-1)<.003 and abs(f-1)<abs(c-1)*.1 and abs(f/(-slope)-1)>.1
def edge():
    st=Star(1.5)
    def L(r):
        return 2*r*r*(-1-st.U(r))
    rc=brentq(lambda r:2*(-1-st.U(r))-st.mass(r)/r,.01,1)
    top=L(rc)
    def T(x):
        r1=brentq(lambda r:L(r)-x*top,0,rc,xtol=1e-15)
        r2=brentq(lambda r:L(r)-x*top,rc,1,xtol=1e-15)
        return st.period(r1**2,r2**2,96)
    slopes=[]
    for t in [.0001,.05,.3,.6,.93,.998]:
        d=5e-5
        slopes.append((T(t+d)-T(t-d))/(2*d*top))
    print("sampled fixed-energy edge derivatives"," ".join("%.5f"%s for s in slopes))
    assert max(slopes)<-.001
for k,y in [(1.06,.08),(1.5,.31),(2.55,.15)]:
    ray(k,y)
edge()
print("PASS spectral jump, wrong Jacobian control and edge samples.")

