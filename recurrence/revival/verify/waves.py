"""Resolve the rephasing pulses versus a filled frequency interval.
The density is computed by velocity polar quadrature at one scaled radius.
"""
from orbits import Star,pi
from scipy.special import roots_legendre,beta
import numpy as np


def experiment(k):
    model=Star(k)
    E=.22
    H,B,*_=model.periods(E,0.)
    c=4*np.sqrt(2*E)*B/H
    R=1./(.958*c)
    # A single-energy slice at an inner radius where p=2 cannot contribute.
    # Use a compact finite-order polynomial for both spectral functions.
    P=2*pi*840
    A=12.
    w=1/(A*P)
    h=2*pi/P
    def band(u):
        return np.maximum(1.-((u-1)/.015)**2,0.)**6
    centers=1+h*np.arange(-12,13)
    xs,ws=roots_legendre(100)
    times=np.array([0.,1.2,.28*P,.5*P,P,P+1.2,1.5*P,3*P+1.2,5.5*P,8*P+1.2])
    def response(center,width,g):
        left,right=np.arcsin((center+width*np.array([-1.,1.]))/(c*R))
        angle=(left+right)/2+xs*(right-left)/2
        u=c*R*np.sin(angle)
        a=ws*(right-left)/(2*R)*c*np.cos(4*angle)*g(u)
        return a@np.sin(np.outer(u,times))
    def comb(v,ctr):
        return band(ctr)*h*np.maximum(1-((v-ctr)/w)**2,0.)**6/(w*beta(.5,7))
    actual=sum(response(v,w,lambda u:comb(u,v)) for v in centers)
    # Resolve the control at high time by subdivision to avoid aliasing.
    # Integrate directly on each small polar segment.
    edges=np.linspace(.985,1.015,101)
    filled=sum(response(.5*(l+r),.5*(r-l),band) for l,r in zip(edges,edges[1:]))
    print(f"k {k}, observing radius {R:.6f}, first pulse {actual[1]:.8f}")
    print("normalized response",np.round(actual/actual[1],6))
    print("filled interval",np.round(filled/actual[1],6))
    assert abs(actual[1])>.0002 and np.max(abs(actual[[0,2,3,4,6,8]]/actual[1]))<.001
    assert np.min(actual[[5,7,9]]/actual[1])>.94
    assert abs(filled[1]/actual[1]-1.)<.001
    assert np.max(abs(filled[5:]/actual[1]))<.0001


if __name__=="__main__":
    experiment(1.5)
    experiment(2.9)
    print("PASS inner pulses after quiet intervals, absent for filled spectral support")
