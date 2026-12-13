"""Independent energy check on a nested patch. Compute the root with the
gradient form and check density, mass and the symmetrized interaction with
a new quadrature. Use piecewise C^17 cutoffs and a central Lane-Emden series.
"""
from numpy.polynomial import Polynomial as Poly
import numpy as np
from scipy.special import betainc, beta, roots_legendre
from scipy.optimize import brentq
def star(N):
    # Taylor coefficients Y in s=r^2 and Z=Y^N, from Y Z' = N Y' Z
    y=[1.]
    z=[1.]
    for n in range(1,22):
        y.append(-z[-1]/(2*n*(2*n+1)))
        z.append(sum(((N+1)*i/n-1)*y[i]*z[n-i] for i in range(1,n+1)))
    return -Poly(y)
def check(k,r):
    U=star(k+1.5)
    dU=Poly([-1.,1/6])-U
    scales=r*np.array([1.,.5,.25,.125])
    weights=1/np.arange(4,8,dtype=float)
    weights/=weights.sum()
    edges=np.unique(np.r_[0,scales**2,(scales[-1]/2)**2,2*r*r,3*r*r])
    def setup(n):
        y,w=roots_legendre(n)
        s=((edges[:-1]+edges[1:])+y[:,None]*np.diff(edges)).ravel()/2
        W=(w[:,None]*np.diff(edges)).ravel()*np.sqrt(s)/4
        def jet(P):
            return np.array([P(s),P.deriv()(s),P.deriv(2)(s)])
        base=jet(U)
        add=np.zeros_like(base)
        for a,l in zip(weights,scales):
            c=-4/(3*l*l)
            t=np.clip((1-s/(l*l))*4/3,0,1)
            b=t*(1-t)
            h=betainc(18,18,t)
            hp=c*b**17/beta(18,18)
            hpp=17*c*c*b**16*(1-2*t)/beta(18,18)
            val,der,sec=jet(dU)
            add+=a*np.array([h*val,h*der+hp*val,h*sec+2*hp*der+hpp*val])
        t=np.clip(s/r**2-2,0,1)
        b=4*t*(1-t)
        p=4*(1-2*t)
        B=np.array([r**4*b**18,r**2*18*b**17*p,18*b**16*(17*p*p-8*b)])
        return s,W,base,add,B
    s,W,base,patch,B=setup(70)
    def energy(lam):
        g=patch[1]+lam*B[1]
        return W@(4*s*g*(2*base[1]+g))
    lam=brentq(energy,-.01,.01,xtol=1.e-16)
    s,W,base,patch,B=setup(109)
    def lap(Q):return 6*Q[1]+4*s*Q[2]
    change=patch+lam*B
    density=lap(base)+lap(change)
    assert np.max(abs(lap(base)-(-base[0])**(k+1.5)))<2.e-13
    assert np.min(density)>.5
    core=s<scales[-1]**2/4
    assert np.max(abs(density[core]-1))<2.e-14
    mass=abs(W@lap(change))/(W@abs(lap(change)))
    interaction=abs(W@(lap(change)*base[0]+density*change[0]))/abs(energy(0.))
    print("k %.2f r %.4f lambda % .7e mass %.2e energy %.2e"%
          (k,r,lam,mass,interaction))
    assert mass<1e-10 and interaction<2e-8
    return energy(0.)/r**7
for k in (1.06,1.5,2.64,3.37):
    a,b=[check(k,r) for r in (.125,.0625)]
    assert abs(a/b-1)<.05 and abs(b)>1.e-6
print("PASS nested harmonic patch, compensator, mass and interaction checks.")
