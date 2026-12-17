"""Measure the derivative for the second hit, varying transverse energy.
Orbit times use the true radial speed, with squared radius as integration variable.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from star import Star

q, wt = roots_legendre(144)
z = np.sin((q+1)*np.pi/4)**2
fac = np.sin((q+1)*np.pi/2)*(np.pi/4)*wt

def travel(star, v, s, W, e, harmonic):
    def val(a):
        if harmonic:
            return a/6
        return (star.values(np.maximum(v*np.sqrt(a), 1e-6))[0]-star.e0+1)/v**2
    l = 2*s*s*(e-val(s*s)-W*W/2)
    def rad(a):
        return 2*a*(e-val(a))-l
    left = brentq(rad, 0., s*s, xtol=1e-29, rtol=1e-15)
    right = brentq(rad, 1., 50., xtol=2e-14, rtol=1e-15)
    def dt(b):
        a = left+(b-left)*z
        return (b-left)*.5*np.dot(fac, 1/np.sqrt(rad(a)))
    x = np.pi/dt(right)
    return x*dt(s*s), x

print('angle at fixed radius and radial speed, e=.74 W=.55')
print('k    speed   s         -dx/de/v^2    dtheta/de/s   min slope ratio   harmonic')
for k in (1.025, 1.5, 2.7, 3.48):
    star = Star(k)
    for v in (.135, .26, .53):
        s = .012*v*v
        def slope(harmo):
            def value(e):
                return np.array(travel(star,v,s,.55,e,harmo))
            h = .002
            return (value(.74-2*h)-8*value(.74-h)+8*value(.74+h)-value(.74+2*h))/(12*h)
        a, b = slope(False)
        ac, bc = slope(True)
        lag = 2.**np.arange(0,15)
        ratio = np.min(np.abs((a+b*lag)/(v*v*lag)))
        control = abs(bc)/v**2
        print(f'{k:5.3f} {v:.3f} {s:.2e}   {-b/v**2:12.7f}  {a/s:12.7f}   {ratio:.6f}   {control:.2e}')
        assert .05 < -b/v**2 < 5 and ratio > .8*(-b/v**2)
        assert abs(a/s)<4 and control<1.e-4 and abs(ac)>s*.01
print('PASS 12 Lane-Emden shear tests and derivative loss in the harmonic control')
