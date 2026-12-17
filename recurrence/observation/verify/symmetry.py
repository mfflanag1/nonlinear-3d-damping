"""Check pointwise cancellation in the optional relay extension.
The phase law is spherical and deliberately uneven in radial velocity.
"""
import numpy as np
rng = np.random.default_rng(1715)
x, v = rng.standard_normal((2, 20000, 3))
r = np.linalg.norm(x, axis=1)
axis = x/r[:,None]
halfturn = 2*axis*np.sum(axis*v, axis=1)[:,None] - v


def weight(y):
    L = np.cross(x,y)
    w = (axis*y).sum(axis=1)
    return (np.prod(L,axis=1) * (1+.7*np.tanh(w))
            * np.exp(-.25*r**2-.3*np.sum(y*y, axis=1)))


w = weight(v)
ok = np.linalg.norm(w+weight(halfturn))/np.linalg.norm(w)
wrong = np.linalg.norm(w+weight(-v))/np.linalg.norm(w)
print(f"pairs={len(x)} rotation residual < 1e-13: {ok<1.e-13} reversal residual {wrong:.5f}")
assert ok < 1.e-13 and wrong > .15
print("PASS rotation keeps radial velocity and cancels the density pair, full velocity reversal fails")
