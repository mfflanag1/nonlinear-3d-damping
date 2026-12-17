"""Manufacture the angular partition using the actual corrected law.

Compute the density transition by physical velocity quadrature. Differentiate
a quintic interpolant and restore the derivative with the width-normalized
logarithmic lift. Check it against velocity integration, and bound the sampled
signed phase correction relative to the principal band height.
"""
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.special import roots_legendre,beta
from band import Band,quad,smooth,smooth_p,rho,pi


def g(x):
    return np.exp(-1./np.maximum(x,1.e-10))


def profile(d):
    band=Band(d)
    # L/h^2 in the angular section. Integrate on each separate cutoff.
    t=np.linspace(.40,1.10,721)
    theta=pi*(np.arange(56)+.5)/56
    c=np.cos(theta)
    y,w=quad(36)
    s=1+d*t
    result=np.zeros_like(t)
    for l,r in zip([0.,.0625,.25,.5],[.0625,.25,.5,1.]):
        h2=l+(r-l)*y
        lam=np.sqrt(h2)*band.h
        E=s[:,None,None]+lam[:,None]*c
        q=band.base*np.sqrt(E)*smooth(2.-2.*h2)[:,None]
        if l==.0625:
            q+=band.p.ev(E,lam[:,None])
        x=(E-1.)/d
        z2=(lam[:,None]/d)**2
        left=g(1-x)*g((1-x)**2-z2)
        right=g(x-.5)*g((x-.5)**2-z2)
        result+=(r-l)*(np.mean(q*left/(left+right),axis=2)@w)
    B=2*pi*pi*result*band.h**2/np.sqrt(s)
    assert abs(B[0]-rho)<1.e-8 and abs(B[-1])<1.e-12
    return make_interp_spline(t,B,k=5),band.base*d*d


def lift(B,d,x,z,b,omit=False):
    # x=(E-1)/delta, z=lambda/delta, returns delta^3 P
    t,w=quad(44)
    th=pi*(.5-.5*np.cos(pi*t))
    w=w*(pi/2)*np.sin(pi*t)
    r=x[...,None]+z[...,None]*np.cos(th)
    s=1+d*r
    radius=np.sqrt(s)
    A=radius*B(r,1)/(2*pi*pi)
    dA=radius*(B(r,2)+d*B(r,1)/(2*s))/(2*pi*pi)
    log=np.log(z[...,None]/b)+2*np.log(np.sin(th))
    V=(A*log)@w
    Vp=(dA*log*np.cos(th)+(0 if omit else A/z[...,None]))@w
    u=np.clip(2*z/b-1.,0.,1.)
    C1=-2/b*smooth_p(u)
    C2=-(2/b)**2*9*(u*(1-u))**8*(1.-2*u)/beta(10,10)
    return -(C2+C1/z)*V-2*C1*Vp


def test(d):
    B,q0=profile(d)
    b=1./128
    u,w=quad(38)
    z=b*(1.+u)/2
    c=np.cos(pi*(np.arange(50)+.5)/50.)
    t=np.linspace(.54,.96,21)
    x=t[:,None,None]+z[:,None]*c
    target=2*B(t,1)
    errors=[]
    for omit in (False,True):
        P=lift(B,d,x,z[:,None],b,omit)
        recovered=(4*pi*pi/np.sqrt(1+d*t))*(np.mean(P,axis=2)@(w*z*b/2))
        errors.append(max(abs(recovered-target))/max(abs(target)))
        if not omit:
            amp=abs(P).max()/q0
    # Upper estimate on the sampled signed correction for eta=10^-9 delta
    print(f"delta {d:.4f} derivative density relative error {errors[0]:.3e}, "
          f"omit flux {errors[1]:.4f}, sampled size ratio {2.e-9*amp:.4e}")
    assert errors[0]<1.e-6 and errors[1]>.1 and 2.e-9*amp<.01
    return amp


if __name__=="__main__":
    values=[test(d) for d in [.032,.008,.002]]
    assert max(values)<1.12*min(values)
    print("PASS scaled split, derivative restoration and sampled reserve")
