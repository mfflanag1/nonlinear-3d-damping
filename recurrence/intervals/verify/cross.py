"""Integrate signed phase moments, then check the full force at each layer.

A radial Gaussian surrogate for the lift is used only for
the required zeroth through third polynomial moments. No fitted angular
momentum coefficient is subtracted. A differentiated global potential
separately checks the cumulative moving accelerations.
"""
from itertools import product
import numpy as np
from math import pi
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss
from scipy.special import betainc


freq=np.sqrt([1.,.97,1.05])
mass=np.array([1.,.88,.76])
radii=np.array([1.25,1.,.75])
p=np.eye(3)
q=np.roll(p, -1,axis=0)
amp=np.array([.009,.008,.007])
kappa=np.array([.47,.68,.76])
node,weights=hermgauss(3)
grid=np.array(list(product(range(3),repeat=6)))
base=np.sqrt(2)*node[grid]
prob=np.prod(weights[grid]/np.sqrt(pi),axis=1)
sigma,ws=leggauss(4)
sigma,ws=.5*(sigma+1),.5*ws


def shift(t,k):
    a=freq*t+k*pi/2
    return (freq**k*amp)[:,None]*(np.cos(a)[:,None]*p+(kappa*np.sin(a))[:,None]*q)


def totals(t,k):
    return np.vstack([np.zeros(3),np.cumsum(shift(t,k),axis=0)])


def spin(t,wrong):
    c,v=shift(t,0),shift(t,1)
    X,V=totals(t,0),totals(t,1)
    result=np.sum((mass-np.r_[mass[1:],0])[:,None]*np.cross(X[1:],V[1:]),axis=0)
    for i in range(3):
        u,w=base[:,:3],freq[i]*base[:,3:]
        scalar=u@c[i]+w@v[i]/freq[i]**2
        for s,a in zip(sigma,ws):
            if wrong:
                x,y=u+s*c[i],w+s*v[i]
            else:
                x,y=u+X[i]+s*c[i],w+V[i]+s*v[i]
            result-=mass[i]*a*((prob*scalar)@np.cross(x,y))
    return result


def W(x):
    r=np.linalg.norm(x)
    # an analytic test profile with exactly quadratic windows.
    val=0.
    for i in range(3):
        cut=betainc(7,7,np.clip((.12-abs(r-radii[i]))/.05,0.,1.))
        val+=.5*r*r*freq[i]**2*cut
    return val


def compact(i,x):
    r=np.linalg.norm(x)
    if r>=radii[i]:
        return 0.
    return W(x)-.5*freq[i]**2*r*r


def gradient(fn,x):
    h=1.e-5
    return np.array([(fn(x+h*a)-fn(x-h*a))/(2*h) for a in p])


def main():
    s=sbad=f=fbad=0.
    for t in np.linspace(0.,13.,23):
        s=max(s,np.linalg.norm(spin(t,False)))
        sbad=max(sbad,np.linalg.norm(spin(t,True)))
        X,A=totals(t,0),totals(t,2)
        def pot(x,bad=False):
            return W(x)+sum(compact(i,x-X[i+1])-compact(i,x-X[0 if bad else i])
                            for i in range(3))
        for i,r in enumerate([1.34,1.154,.85,.647]):
            y=r*np.array([.48,.64,-.6])
            x=y+X[i]
            pred=-gradient(W,y)+A[i]
            f=max(f,np.linalg.norm(-gradient(pot,x)-pred))
            fbad=max(fbad,np.linalg.norm(-gradient(lambda u:pot(u,True),x)-pred))
    print(f"spin {s:.2e}, reset interpolating frame {sbad:.2e}")
    print(f"acceleration {f:.2e}, subtract all at origin {fbad:.2e}")
    assert s<1.e-13 and sbad>1.e-5 and f<2.e-7 and fbad>.01
    print("PASS mixed spin and acceleration terms at all three interfaces")


if __name__=="__main__":
    main()
