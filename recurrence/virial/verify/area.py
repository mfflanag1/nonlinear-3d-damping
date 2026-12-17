"""Compare the area-preserving stellar energy response with independent
phase-plane areas before and after perturbing a radial potential. Each
point is held fixed in physical phase space."""
from chart import Chart
from scipy.optimize import brentq
import numpy as np
from numpy.polynomial.legendre import leggauss

m=Chart(1.5)
z,weight=leggauss(96)
def action(E,ell,t):
    def root(s):
        return 2*s*(E-m.potential(s,t))-ell
    circle=brentq(lambda s:2*s*s*m.slope(s,t)-ell,0.,35.)
    assert root(circle)>0
    a=brentq(root,0.,circle)
    c=brentq(root,circle,54.)
    ang=np.pi*.5*z
    r=(np.sqrt(a)+np.sqrt(c))/2+(np.sqrt(c)-np.sqrt(a))*np.sin(ang)/2
    dr=weight*np.pi*.25*(np.sqrt(c)-np.sqrt(a))*np.cos(ang)
    w=np.sqrt(2*(E-m.U(r*r)-t*m.T(r*r))-ell/r**2)
    return 2*np.dot(w,dr),2*np.dot(dr,1/w),np.dot(dr,m.T(r*r)/w)/np.dot(dr,1/w)
err=[]
neg=[]
print("a    c    r   predicted      exact FD    wrong(no avg)")
for a,c in [(.02,2.),(.14,7.),(1.45,2.3),(.6,13.)]:
    for t in [.16,.71]:
        y=m.orbit(a,c,t)
        _,_,E,ell=m.acts(y)
        s=y[0]**2
        J,p,M=action(E,ell,0.)
        def inverse(u):
            target=action(E+u*m.T(s),ell,u)[0]
            return brentq(lambda e:action(e,ell,0.)[0]-target,E-.0003,E+.0003,xtol=1e-14)
        h=.0003
        fd=(8*(inverse(h)-inverse(-h))-(inverse(2*h)-inverse(-2*h)))/(12*h)
        pred=m.T(s)-M
        control=m.T(s)
        err.append(abs(pred-fd))
        neg.append(abs(control-fd))
        print(f"{a:.3f} {c:.3f} {y[0]:.3f} {pred: .9f} {fd: .9f} {control: .9f}")
assert max(err)<1e-7 and min(neg)>.001
print("PASS energy derivative from an actual area inversion and fixed-point countertest")
