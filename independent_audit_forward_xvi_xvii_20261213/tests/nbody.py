"""Cartesian test-particle integration in the stellar field (audit helper).

Fourth-order symplectic (Forest-Ruth) steps with the acceleration
a(x) = -2 U_u(|x|^2) x tabulated in u = |x|^2.  Nothing here uses action
variables, channels or the manuscripts' response formulas.
"""
import numpy as np

_W1 = 1.0 / (2.0 - 2.0 ** (1.0 / 3.0))
_W0 = -(2.0 ** (1.0 / 3.0)) * _W1
_C = (_W1 / 2, (_W0 + _W1) / 2, (_W0 + _W1) / 2, _W1 / 2)
_D = (_W1, _W0, _W1)


class Field:
    def __init__(self, star, ntab=400001, umax=None):
        self.umax = star.R2 if umax is None else umax
        self.ug = np.linspace(0.0, self.umax, ntab)
        self.fu = -2.0 * star.Uu(self.ug)
        self.du = self.ug[1] - self.ug[0]
        self.ntab = ntab

    def acc(self, x):
        u = np.einsum("ij,ij->i", x, x)
        s = u / self.du
        i = np.minimum(s.astype(np.int64), self.ntab - 2)
        f = s - i
        a = self.fu[i] * (1.0 - f) + self.fu[i + 1] * f
        return a[:, None] * x

    def step(self, x, v, dt):
        x += (_C[0] * dt) * v
        v += (_D[0] * dt) * self.acc(x)
        x += (_C[1] * dt) * v
        v += (_D[1] * dt) * self.acc(x)
        x += (_C[2] * dt) * v
        v += (_D[2] * dt) * self.acc(x)
        x += (_C[3] * dt) * v


def Y2(x, m):
    """Degree-two harmonic with unit mean square on the sphere, order m = +-2."""
    r2 = np.einsum("ij,ij->i", x, x)
    z = x[:, 0] + (1j if m > 0 else -1j) * x[:, 1]
    return np.sqrt(15.0 / 8.0) * z * z / r2


def rotations(c, a, b):
    """Rotation matrices from cos(inclination) c and two angles a, b."""
    s = np.sqrt(1 - c * c)
    ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b)
    Rz1 = np.zeros((len(c), 3, 3)); Rz1[:, 0, 0] = ca; Rz1[:, 0, 1] = -sa
    Rz1[:, 1, 0] = sa; Rz1[:, 1, 1] = ca; Rz1[:, 2, 2] = 1
    Rx = np.zeros((len(c), 3, 3)); Rx[:, 0, 0] = 1; Rx[:, 1, 1] = c; Rx[:, 1, 2] = -s
    Rx[:, 2, 1] = s; Rx[:, 2, 2] = c
    Rz2 = np.zeros((len(c), 3, 3)); Rz2[:, 0, 0] = cb; Rz2[:, 0, 1] = -sb
    Rz2[:, 1, 0] = sb; Rz2[:, 1, 1] = cb; Rz2[:, 2, 2] = 1
    return Rz1 @ Rx @ Rz2
