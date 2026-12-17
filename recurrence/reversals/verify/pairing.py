"""Independently construct paired signs on a permutation model. Test an
odd output against the adjoint, with smoothing and nonsmoothing terms.
The matrix examples do not simulate the gravitational field.
"""
import numpy as np


def check(k, periodic=False):
    p = k if periodic else 8*k
    L = p*(4*int(np.sqrt(k)))
    i = np.arange(2*L)
    # Phase atoms (plus or minus, passive coordinate, cyclic coordinate)
    permutation = np.r_[np.roll(np.arange(L).reshape(-1,p),-1,axis=1).ravel(),
                        L+np.roll(np.arange(L).reshape(-1,p),1,axis=1).ravel()]
    B = (i+L)%(2*L)
    R = permutation[B]
    assert np.all(B[B]==i) and np.all(R[R]==i)
    assert np.all(R[B]==permutation) and np.all(R!=i)
    # True angle increment on each side is opposite.
    y = np.zeros(2*L)
    at = 0
    for _ in range(k):
        y[at] = 1
        y[B[at]] = -1
        at = permutation[at]
    y /= np.linalg.norm(y)
    assert np.max(np.abs(y+y[B]))==0.
    E = lambda z:(z+z[R])/2
    raw = np.linalg.norm(E(y))
    assert abs(raw-(0 if periodic else 1/np.sqrt(2*k)))<1.e-12
    # Uniform grid refinement on a pair of circles: two compact terms.
    t = i/(2*L)
    a = np.cos(2*np.pi*t)
    c = np.sin(4*np.pi*t)
    kernel = np.fft.ifft(np.fft.fft(y)/(1+np.fft.fftfreq(2*L,d=1/(2*L))**2)).real
    smoothed = np.linalg.norm(E(y+kernel+c*(a@y)/(2*L)))
    # Negative control, an order-zero multiplier with opposite signs on the copies.
    bad = np.linalg.norm(E(y+np.where(i<L,1,-1)*y))
    assert bad>=.99
    print(f"k {k:4} closed {int(periodic)} free {raw:.5f} smoothed {smoothed:.5f} multiplier {bad:.4f}")
    return smoothed


if __name__=="__main__":
    for periodic in (False, True):
        d=[check(k,periodic) for k in (8,32,128,512)]
        assert d[-1]<(.5 if periodic else .25)*d[0]
    print("PASS open and closed towers, order-zero control is visible")
