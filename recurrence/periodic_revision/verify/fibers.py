"""Stress moving velocity sections in Cartesian variables.

Test extreme shell edges at a resolvable scale. For a simple energy split a
stationary cap can be entirely separated by the translation. Its lower
bound in the moved E-s variable is computed for every velocity in the cap.
"""
import numpy as np

delta = .024
h = delta/32
A,B = 1.+delta/2.,1.+delta
eta = .000025
e = np.array([1.,0.,0.])
rng = np.random.default_rng(777)


def margin(x,v,mobile):
    E = .5*((x*x).sum(1)+(v*v).sum(1))
    L = E*E-(np.cross(x,v)**2).sum(1)
    u = B-E if mobile else E-A
    return np.minimum.reduce([u,u*u-L,h*h-L,6*delta-abs(E-1.)])


def circle(x):
    v = np.cross(x,rng.normal(size=x.shape))
    return v*np.sqrt((x*x).sum(1)/(v*v).sum(1))[:,None]


def main():
    left = np.r_[np.geomspace(2.e-6,.0059,45),.006]
    right = left[:-1]
    total = 0
    worst = np.inf
    for t in np.linspace(.0,2*np.pi,29):
        C, V = eta*np.sin(t)*e,eta*np.cos(t)*e
        for y,moving in [(A+left,False),(B-right,True)]:
            a = rng.normal(size=(len(y),3))
            a *= np.sqrt(y/(a*a).sum(1))[:,None]
            x = a+C if moving else a
            x1 = x-C
            v = circle(x1)+V if moving else circle(x)
            mask = ((x*x).sum(1)>A) & ((x1*x1).sum(1)<B)
            both = np.minimum(margin(x,v,False),margin(x1,v-V,True))
            worst = min(worst,min(both[mask]))
            total += mask.sum()
    print(f"overlap samples {total}, smallest Cartesian margin {worst:.3e}")
    assert worst>0 and total>2000
    # x parallel to C at maximum displacement, V=0, s = A-h+eta/4.
    # With the naive E>A split each stationary velocity satisfies
    # E'-s' > A-s + sqrt(s) eta - eta^2/2. Compare with the necessary
    # mobile condition |E'-s'|<h. Both populations have nonempty fibers.
    s = A-h+eta/4
    lower = A-s+np.sqrt(s)*eta-.5*eta**2
    E = A+eta/8
    assert (E-s)**2<h*h and E>A
    assert (np.sqrt(s)-eta)**2<B
    print(f"energy-only split: forbidden joint margin {h-lower:.3e}")
    assert lower>h
    print("PASS turning point split, disjoint-cap control rejected")


if __name__=="__main__":
    main()
