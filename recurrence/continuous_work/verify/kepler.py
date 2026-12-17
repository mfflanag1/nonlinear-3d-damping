"""Independent full-period vs asymptotic tests in the fast-source chart."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from star import Star

z, weight=roots_legendre(160)
a=np.pi*(z+1.)/2.
u=np.sin(.5*a)**2
g=np.pi*.25*weight*np.sin(a)

def direct(star, h, ell):
    # S=r^2, inner & outer root, then a separate sine-square rule on
    # each side of the actual surface. No analytic Kepler time here.
    def f(S):
        return 2*S*(-h-star.values(np.sqrt(S))[0])-ell
    S=star.R**2
    begin=brentq(f,1e-15,S,xtol=1e-23)
    end=brentq(f,S,1.01*(star.M/h)**2,xtol=1e-10)
    def integral(x,y):
        s=x+(y-x)*u
        return (y-x)*np.dot(g,1/np.sqrt(f(s)))
    return integral(begin,S)+integral(S,end)

print('k    j     x/(2h)^1.5*M    derivative ratio   time defect ratio    wrong mass')
for k in (1.05,1.5,2.5,3.32):
    star=Star(k)
    for j in (.015,.21):
        def clock(h):
            T=direct(star,h,j*j)
            return 2*np.pi/T, T-2*np.pi*star.M/(2*h)**1.5
        h=-star.e0/96.
        x,err=clock(h)
        drift=(clock(h*1.008)[0]-clock(h*.992)[0])/(.016*h)
        d=drift*star.M/(3*np.sqrt(2*h))
        q=x*star.M/(2*h)**1.5
        t=err/clock(2*h)[1]
        print(f'{k:.2f} {j:.3f}    {q:.7f}          {d:.7f}          {t:.7f}        {1.2*q:.5f}')
        assert .997<q<1.003 and .99<d<1.01 and abs(t-1)<.06 and 1.2*q>1.18
        assert abs(err)>1.e-4
print('PASS 8 near-escape periods and derivatives, finite stellar corrections, wrong Kepler mass rejected')
