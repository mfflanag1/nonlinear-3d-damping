"""Cross-momentum identity for two fixed-rank annuli.
Inverse energies are computed separately from both angular-speed integrals
and a synthetic time-fraction law. A slowly varying loss is a negative control.
"""
import numpy as np
from scipy.optimize import brentq
from star import Star,ang,ww
s=Star(1.65)
y,w=np.polynomial.legendre.leggauss(12)
ranks=.10+.045*y
weights=.045*w

def annulus(j):
    c=brentq(lambda r:s.moment(r)-j,.01,4.)
    btop=brentq(lambda r:s.effective(r,j)-s.e0,c,s.R)
    def obs(b):
        _,E,I,_=s.orbit(c,b)
        return E,I
    C=0.
    J=0.
    for x,factor in zip(ranks,weights):
        b=brentq(lambda z:obs(z)[1]-x,c+.05,btop)
        E,_=obs(b)
        a=brentq(lambda z:s.effective(z,j)-E,1.e-3,c,xtol=1.e-14)
        r=(a+b)/2-(b-a)*np.cos(ang)/2
        wt=ww*np.sin(ang)/np.sqrt(2*(E-s.effective(r,j)))
        C-=factor*E
        J+=factor*j*(wt@(1/r**2))/sum(wt)
    return C,J
errors=[]
bad=[]
for j in (.19,.3,.48,.63):
    dh=8.e-5
    c,J=annulus(j)
    left=annulus(j-dh)[0]
    right=annulus(j+dh)[0]
    errors.append(abs(.92*((right-left)/(2*dh)+J)))
    loss=lambda y:.92-.025*y
    bad.append(abs((right*loss(j+dh)-left*loss(j-dh))/(2*dh)+J*loss(j)))
print(f"fixed fraction max residual={max(errors):.4g} varying fraction min residual={min(bad):.4g}")
assert max(errors)<1.e-7 and min(bad)>1.e-3
print("PASS fixed-area difference derivative. Varying the fraction across slices fails.")
