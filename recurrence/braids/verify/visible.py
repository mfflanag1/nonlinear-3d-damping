"""Count actual velocity crossings of a free packet in a Lane--Emden field.
Interpolate the action and phase on a compact positive-speed line. The
selected profile is local on this line, with constant bump amplitude.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from star import Star,zz,ww
from scipy.optimize import brentq

star = Star(1.82)
k = star.n-1.5
c = 1.07
r = 1.28

def sample(b):
    j,E,x,H = star.orbit(c,b)
    a = brentq(lambda s:star.effective(s,j)-E,.001,c)
    u = (zz+1)*.5
    R = a+(r-a)*u**2
    elapsed = np.dot(ww*(r-a)*u,1/np.sqrt(2*(E-star.effective(R,j))))
    w = np.sqrt(2*(E-star.effective(r,j)))
    return w, (star.e0-E)**k, 2*np.pi/H, 2*np.pi*elapsed/H

def evaluate(n):
    s = np.array([sample(b) for b in np.linspace(1.49,1.68,n)])
    wf = np.linspace(s[0,0],s[-1,0],140001)
    levels,omega,phi = CubicSpline(s[:,0],s[:,1:])(wf).T
    amp = np.ptp(levels)*1.45
    assert levels.min()>amp
    cuts = (levels[0]+levels[-1])/2+np.linspace(-.4,.4,7)*amp
    slope = 4*abs(omega[0]-omega[-1])/np.pi
    def hits(val):
        return np.array([np.count_nonzero(np.diff(val>h)) for h in cuts])
    results = []
    for t in (2000,8000,32000):
        true = hits(levels+amp*np.cos(4*(phi-t*omega)))
        fail = hits(levels+amp*np.cos(4*(phi-t*omega[0])))
        assert np.max(abs(true-t*slope))<3 and np.max(fail)<4
        results.extend(true.tolist())
        print(f"nodes={n} t={t} crossings={true.min()}..{true.max()} phase_prediction={slope*t:.3f} no_shear_max={fail.max()}")
    return results
assert evaluate(90)==evaluate(170)
print("PASS simultaneous crossings at seven heights. A constant frequency removes the growth.")
