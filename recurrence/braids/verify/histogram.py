"""Invert perturbed level graphs in stellar action on a compact interior band.
Test the powers of the convex energy of a sorted law with a sign control.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from star import Star

star = Star(2.23)
k = star.n-1.5
rc = .71
b = np.linspace(1.10,1.92,70)
orb = np.array([star.orbit(rc,r) for r in b])
E = CubicSpline(orb[:,2],orb[:,1])
assert star.e0>orb[-1,1]
lo,hi = orb[1,2],orb[-2,2]
w = hi-lo
I = lo+w*np.linspace(0,1,251)
base = lambda x:(star.e0-E(x))**k
theta = np.arange(80)[None,:]*2*np.pi/80
wave = np.cos(3*theta)
def convex(z):
    return k/(k+1)*z**(1+1/k)
def cost(z):
    r = base(I[:,None])
    err = convex(z)-convex(r)-(r**(1/k))*(z-r)
    return err.mean(axis=1).sum()*w/(len(I)-1)
def evaluate(e,offset):
    def law(x):
        u = (x-lo)/w
        return base(x)+e*(16*u*(1-u))**2/16*(wave+offset)
    full = cost(law(I[:,None]))
    left = np.full((len(I),len(theta[0])),lo)
    right = left*0+hi
    height = base(I[:,None])
    for _ in range(47):
        mid = (left+right)/2
        side = law(mid)>height
        left = np.where(side,mid,left)
        right = np.where(side,right,mid)
    rank = mid.mean(axis=1)
    assert np.min(np.diff(rank))>0
    new = CubicSpline(rank,height)(I)
    return full,cost(new),np.max(abs(new-height))
for o in (0.,.37):
    data = np.array([evaluate(e,o) for e in (.003,.0015,.00075)])
    order = np.log2(data[:-1]/data[1:])
    print(f"mean={o:.2f} full={order[-1,0]:.4f} sorted={order[-1,1]:.4f} height={order[-1,2]:.4f} fraction={data[-1,1]/data[-1,0]:.6g}")
    assert np.max(abs(order[:,0]-2))<.03
    if o:
        assert np.max(abs(order[:,1]-2))<.09 and data[-1,1]/data[-1,0]>.1
    else:
        assert np.max(abs(order[:,1]-4))<.09 and np.max(abs(order[:,2]-2))<.04
print("PASS inverse heights. A nonzero angular mean destroys the quartic power.")
