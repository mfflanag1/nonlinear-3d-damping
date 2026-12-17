"""A resonant shell and the zero-speed endpoint in the filtered stellar integral."""
from orbits import Star,pi
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline

star=Star(1.5)
def H(E,j):
    return star.periods(E,j,48)[:2]


s0=brentq(lambda s:H(.5*s*s,0)[0]-3*pi,1.21,1.35)
z,w=roots_legendre(180)
tau=(z+1)/2.
tw=w*.5*np.sin(pi*tau)**12
tw/=sum(tw)
def kernel(q):
    return np.exp(1j*np.outer(q,tau))@tw


def filtered(T):
    # At radius b the drift is nonzero, at a fixed impact angle.
    b=1./T
    v=np.linspace(s0-.135,s0+.081,144)
    obs=[]
    for s in v:
        j=.74*b*s
        p,r=H(.5*s*s+star.W(b),j)
        obs.append(1.-(3*pi+j*r)/p)
    shift=CubicSpline(v,obs)
    assert min(shift(v,1))>2
    # Uniform speed sampling. Quadratic detuning quadrature is not assumed.
    s=np.linspace(v[0],v[-1],4001)
    a=s*s*(1.+np.hypot(s-s0,b*b))
    det=T*shift(s)
    live=abs(det)<230
    out=np.zeros_like(s,dtype=complex)
    out[live]=a[live]*kernel(det[live])
    good=abs(np.trapezoid(out,s))*T*T
    wrong=np.trapezoid(abs(out),s)*T*T
    # The central endpoint has no signed kernel cancellation.
    u=np.linspace(.0005,np.sqrt(530/T),140)
    freq=CubicSpline(u,[1.-pi/H(.5*s*s,0.)[0] for s in u])
    t=np.linspace(u[0],u[-1],2401)
    det=T*freq(t)
    k=np.zeros_like(t)
    live=abs(det)<230
    k[live]=abs(kernel(det[live]))
    low=T*T*np.trapezoid(k*t**3,t)
    missing=T*T*np.trapezoid(k*t**2,t)
    return good,wrong,low,missing


if __name__=='__main__':
    print(f"stellar resonant speed {s0:.8f}")
    data=[]
    for T in [1024.,2048.,4096.]:
        good,wrong,low,miss=filtered(T)
        print(f"T {T:.0f}, scaled interior {good:.4f}, no cancellation {wrong:.3f}, "
              f"central {low:.4f}, no velocity zero {miss:.3f}")
        data.append([good,wrong,low,miss])
    r=np.array(data[-1])/data[0]
    assert .8<r[0]<1.2 and r[1]>3.6 and .86<r[2]<1.16 and r[3]>1.8
    print("PASS time localization, interior resonance and central endpoint controls")
