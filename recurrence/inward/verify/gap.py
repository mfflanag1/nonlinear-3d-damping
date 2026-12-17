"""Rigid optimization in a compact-force example.

Perform the two-field comparison in cylindrical components on all of
space. The full force includes a Newtonian exterior. Compare its optimized cost
with the cost obtained by freezing translation at zero.
"""
from math import pi
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize_scalar
from scipy.integrate import quad

z, w = roots_legendre(58)
a = .65
amp = 3.
r0, weight = [], []
for p,q in ((0.,.3),(.3,.6),(.6,.96),(.96,1.),(1.,1.04),(1.04,3.)):
    r0.extend(p+(q-p)*.5*(z+1))
    weight.extend(.5*(q-p)*w)
r0.extend(6./(z+1.))
weight.extend(6*w/(z+1.)**2)
r = np.array(r0)[:, None]
dvol = 2*pi*(np.array(weight)[:,None]*w)*r*r
x = r*z
p = r*np.sqrt(1.-z*z)


def background(h):
    zz = x-h
    c = np.maximum(1.,p**2+zz**2)**(-1.5)
    return p*c, zz*c


def bump(h):
    zz = x-h
    c = amp*np.maximum(0.,1.-(p*p+zz**2)/a**2)**6
    return p*c, zz*c


def cost(eps, y):
    s,t = background(0.)
    u,v = background(y)
    b,c = bump(eps)
    d,e = bump(.25*eps+y)
    return np.sum(dvol*((s+b-u-d)**2+(t+c-v-e)**2))


def divergence(r):
    t = (r/a)**2
    return amp*(3*(1-t)**6-12*t*(1-t)**5)


def run():
    # derivative prediction from the separate divergence, without
    # differentiating any of the force-difference quadrature
    A = 4*pi
    B = (4*pi/3)*quad(lambda r: divergence(r)**2*r*r,0.,a)[0]
    norm = .75**2*A*B/(A+B)
    right = .75*B/(A+B)
    defect = 4*pi*quad(lambda r: divergence(r)*r*r,0.,a)[0]
    assert abs(defect) < 1.e-12
    assert min(divergence(np.linspace(0,a,200))) > -3
    for eps in (.024,.012,.006,.003):
        res = minimize_scalar(lambda y: cost(eps,y),bounds=(-eps,eps),
                              method="bounded",options={"xatol":1.e-11})
        err = abs(res.fun/eps**2/norm-1)
        frozen = abs(cost(eps,0)/eps**2/norm-1)
        print(f"eta {eps:.3f}, fitted shift/eta {res.x/eps:.7f} "
              f"vs {right:.7f}, relative cost error {err:.2e}, "
              f"ignore translation {frozen:.2e}")
    assert err < .0006 and frozen > .02 and abs(res.x/eps-right)<.0001
    print("PASS compact defect and global rigid optimization")


if __name__ == "__main__":
    run()
