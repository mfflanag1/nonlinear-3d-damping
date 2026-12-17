"""Recover phase coordinates from spatial observations in unknown frames.

Only a radial derivative of the excess density along three Cartesian chords
is fed to the decoder. A rotated observation with a known barycenter is
used. The smallest rings sit in displaced holes rather than at the origin.
"""
import numpy as np
from scipy.spatial.transform import Rotation
from math import pi

a = np.array([1., .19, .037])
amp = np.array([.13,.021,.005])
b = np.array([.74,.45,.62])
axes = np.eye(3)


def generate(theta, Q, origin):
    disp = amp[:,None]*(np.cos(theta)[:,None]*axes
                         + (b*np.sin(theta))[:,None]*np.roll(axes,-1,axis=0))
    C = origin+np.cumsum(disp,axis=0) @ Q.T
    def signal(x, axis):
        # radial factor is analytic in each open annulus and flat at
        # both sides to high finite order. An interior sign change is
        # deliberately included.
        value = np.zeros(x.shape[0])
        for R,c in zip(a,C):
            y = x-c
            r2 = (y*y).sum(axis=1)
            t = np.clip((r2/R**2-1)/3.,0.,1.)
            value += (4*t*(1-t))**6*(t-.47)*np.sum(y*axis,axis=1)/R
        return value
    return signal


def decode(f,origin):
    prev = origin
    angles = []
    frozen = []
    for r,d,e in zip(a,amp,b):
        offset = []
        # Locate outermost nontrivial chord on both sides. Bisection
        # uses the zeros of the observable, rather than any known center.
        for u in axes:
            left = []
            for sign in [1.,-1.]:
                t = np.linspace(1.6,2.4,65)
                y = prev+sign*(t*r)[:,None]*u
                y0 = f(y,u)
                k = np.flatnonzero(y0!=0.)[-1]
                lo,hi = t[k],t[k+1]
                for _ in range(38):
                    mid = .5*(lo+hi)
                    if f((prev+sign*mid*r*u)[None,:],u)[0] == 0.:
                        hi = mid
                    else:
                        lo = mid
                left.append(sign*mid*r)
            offset.append(.5*sum(left))
        prev = prev+np.array(offset)
        def angle(length):
            return np.arcsin(np.sqrt(np.clip((1.-(length/d)**2)/(1-e**2),0.,1.)))
        angles.append(angle(np.linalg.norm(offset)))
        frozen.append(angle(np.linalg.norm(prev-origin)))
    return np.array(angles),np.array(frozen)


def main():
    rng = np.random.default_rng(7319)
    err = fail = 0.
    for _ in range(18):
        theta = rng.uniform(.1,pi/2-.1,3)
        Q = Rotation.from_rotvec(rng.normal(size=3)).as_matrix()
        origin = rng.normal(size=3)
        data = generate(theta,Q,origin)
        good,bad = decode(data,origin)
        err = max(err,np.max(abs(good-theta)))
        fail = max(fail,np.max(abs(bad-theta)))
    print(f"maximum angular error {err:.2e}, ignore parent displacement {fail:.2e}")
    assert err<1.e-9 and fail>1.
    print("PASS three recovered shape coordinates after moving the frame")


if __name__ == "__main__":
    main()
