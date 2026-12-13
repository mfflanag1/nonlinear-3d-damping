"""Fixed-frequency tangent in a slightly non-Keplerian extended field.
All tested radii exceed the unit stellar radius. Add a smooth extended
component with potential -m/sqrt(r^2+a^2) on the observed annulus.
The orbit period is measured by independent pericenter crossings.
"""
import numpy as np
from scipy.integrate import solve_ivp
a=.84
def run(m):
    def rhs(t,z):
        r,w,L=z[:3]
        acc=L/r**3-1/r**2-m*r/(r*r+a*a)**1.5
        if len(z)==3:return w,acc,0.
        g=-3*L/r**4+2/r**3+m*(2*r*r-a*a)/(r*r+a*a)**2.5
        return w,acc,0.,z[4],g*z[3]+1/r**3,z[6],g*z[5]
    def peri(t,z):return z[1]
    peri.direction=1
    def period(z):
        tr=solve_ivp(rhs,(0,32),z,method="DOP853",events=peri,
                     rtol=1.1e-13,atol=2.e-15)
        t=tr.t_events[0]
        assert min(tr.y[0])>1 and len(t)>1
        return t[1]-t[0]
    r,w=1.27,.065
    L=1.31*(1+m*r**3/(r*r+a*a)**1.5)
    z=np.array([r,w,L])
    T=period(z)
    def gradient(k):
        d=np.eye(3)[k]*4.e-5
        return (period(z-2*d)-8*period(z-d)+8*period(z+d)-period(z+2*d))/(12*d[k])
    dw,dL=gradient(1),gradient(2)
    times=np.linspace(0,2*T,4001)
    out=solve_ivp(rhs,[0,2*T],np.r_[z,0.,0.,0.,1.],
                  t_eval=times,rtol=8.e-14,atol=1.e-15,method="DOP853")
    r,w,L,l1,l2,w1,w2=out.y
    J=w1-l1*dw/dL
    Jp=w2-l2*dw/dL
    Jpp=(-3*L/r**4+2/r**3+m*(2*r*r-a*a)/(r*r+a*a)**2.5)*J-dw/dL/r**3
    good=np.max(abs(J[:2001]-J[2000:]))
    bad=np.max(abs(w1[:2001]-w1[2000:]))
    bound=min(np.maximum.reduce([abs(J),abs(Jp),abs(Jpp)]))
    print("m %.3f T %.7f partial_L omega %.7f periodic defect %.2e uncorrected %.5f minimum %.5f"%
          (m,T,-2*np.pi/T**2*dL,good,bad,bound))
    assert min(r)>1 and good<1.e-6 and bad>.01 and bound>.05
    assert -2*np.pi/T**2*dL<-.1
for m in (0.,.005,.08):run(m)
print("PASS independent period gradient and two-period variational test.")
