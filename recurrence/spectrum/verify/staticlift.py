"""Direct velocity integral for quadrupole data at finite b versus its limiting Abel profile.
The transverse angular integral is evaluated without using the zonal reduction.
"""
import numpy as np
from scipy.special import roots_legendre
from orbits import Star,pi

def bump(x):
    return np.maximum(0.,1.-x*x)**7

def gamma(z,cancel):
    return bump((z-.57)/.23)-cancel*.5*bump((z-1.14)/.23)

def trial(star):
    x,w=roots_legendre(256)
    l=.8*(x+1)
    E=.5*l*l
    norm=4*pi*.8*np.sum(w*l*l*bump((E-.48)/.28))
    def alpha(E):
        return bump((E-.48)/.28)/norm
    # Position direction is (sqrt(.84),0,.4). Axis of the harmonic is vertical.
    angle=np.arange(24)*2*pi/24.
    harm=.5*(3*.84*np.cos(angle)**2-1.)
    def direct(b,R,cancel):
        wr=1.4*x[:,None]
        # transverse speed u with angular momentum bounded by the energy band
        top=min(1.4,1.85/R)
        u=.5*top*(1.+x[None,:])
        E=star.W(R*b)+.5*(wr**2+u**2)
        z=u*R/np.sqrt(2*E)
        wt=1.4*w[:,None]*(.5*top*w[None,:])*u
        return np.sum(wt*alpha(E)*gamma(z,cancel))*np.sum(harm)*2*pi/len(angle)
    def limit(R):
        th=.25*pi*(x+1.)
        return -.5*(3*.4**2-1.)*.5*(pi*.25)*(w@(gamma(R*np.sin(th),1)*np.sin(th)))
    radii=[.73,1.19,1.82]
    ref=np.array([limit(R) for R in radii])
    errs=[]
    for b in (.08,.04,.02):
        rho=np.array([direct(b,R,1) for R in radii])
        errs.append(np.linalg.norm(rho-ref)/np.linalg.norm(ref))
    print(f"k={star.k:.2f} quadrupole relative errors",np.array2string(np.array(errs),precision=7))
    assert errs[0]>11*errs[2] and errs[2]<.015
    # Keep physical r fixed as the scale b changes.
    radii=np.array([6.,12.,24.])
    tails=[]
    for cancel in [1,0]:
        vals=np.array([direct(.24/R,R,cancel) for R in radii])
        power=np.log2(abs(vals[-2]/vals[-1]))
        print(f"moment cancellation={cancel} apparent power={power:.4f}")
        tails.append(power)
    assert 3.95<tails[0]<4.12 and 1.94<tails[1]<2.06

for k in (1.25,2.7):
    trial(Star(k))
print("PASS three-dimensional static projection and exterior moment control")
