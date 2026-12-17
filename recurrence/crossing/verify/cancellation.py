"""Tune a signed delay to vanish inside the tested arc and follow nearby actions."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from passage import a,eta,H,pi
from scipy.integrate import solve_ivp

t,w=roots_legendre(96)
q=1.-t*t
weight=.002
I0=brentq(lambda I:H(I)-3*pi,.76,.90)
J0=I0+eta**2/2


def delay(J,c,absolute=False):
    U=weight*q**4*(t*t-c)
    if absolute: U=abs(U)
    s=np.sqrt(2*J-(a*t)**2)
    y=np.sqrt(s*s-2*U)
    return a*(w@(2*U/(s*y*(s+y))))


c=brentq(lambda x:delay(J0,x),.02,.25,xtol=5.e-16)
assert abs(delay(J0,c))<1.e-18 and delay(J0,c,True)>1.e-6


def run(th,I):
    increments=0.
    for _ in range(2):
        z=np.sqrt(2*I)*np.exp(1j*th)
        d=delay(.5*abs(z-eta)**2,c)
        new=z+(z-eta)*np.expm1(1j*d)
        dI=eta*(-2*np.sin(d/2)**2*(z.real-eta)-np.sin(d)*z.imag)
        I+=dI
        increments+=dI
        th+=np.angle(new/z)+(H(I)-3*pi)
    return th,increments


def direct(J):
    def rhs(t,z):
        y,v=z
        h=(y/a)**2
        du=weight*2*y/a**2*max(0.,1-h)**3*(1+4*c-5*h)
        return v,-y-du
    def stop(t,z): return z[0]-a
    stop.terminal=True
    r=solve_ivp(rhs,[0.,.3],[-a,np.sqrt(2*J-a*a)],method="DOP853",
                rtol=4.e-14,atol=1.e-15,max_step=.0008,events=stop)
    return r.t_events[0][0]-2*np.arcsin(a/np.sqrt(2*J))


print(f"tuned zero c={c:.9f}, signed delay {delay(J0,c):.2e}, "
      f"absolute control {delay(J0,c,True):.2e}")
signs=[]
for off in (-.28,-.04,.04,.28):
    th=pi/2+off
    I=brentq(lambda s:run(th,s)[0]-th,I0-.0001,I0+.0001,xtol=1.e-14)
    J=J0-eta*np.sqrt(2*I0)*np.cos(th)
    d=direct(J)
    jump=run(th,I)[1]
    est=-2*eta*np.sqrt(2*I0)*d*np.sin(th)
    assert abs(d)>1.e-12 and abs(d-delay(J,c))<4.e-14
    assert abs(jump/est-1.)<.003
    signs.append(np.sign(jump))
    print(f"offset {off:+.2f}, direct delay {d:+.4e}, two-pass action {jump:+.4e}, ratio {jump/est:.6f}")
assert signs[0]==signs[1]==-signs[2]==-signs[3]
print("PASS changing signs, interior delay zero and relative two-passage comparison")
