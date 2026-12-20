"""Finite rational checks of 20B formulas. No estimate in the paper uses them."""

from fractions import Fraction as F
from math import prod


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def mul(c, a):
    return tuple(c * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


zero = (F(0),) * 3
n1, n2 = (F(1), F(0), F(0)), (F(0), F(1), F(0))
n3 = mul(F(1, 51), (-10, 10, 49))
normals = (n1, n2, n3)
pairs = ((0, 1), (1, 2), (2, 0))
xyz = tuple(dot(normals[i], normals[j]) for i, j in pairs)
triple = dot(n1, cross(n2, n3))
assert sum(xyz) == 0 and triple > 0
assert triple**2 == 1 - dot(xyz, xyz) + 2 * prod(xyz)
assert all(dot(n, n) == 1 for n in normals)

# General quartic test Hamiltonian with the signs and ordering of the paper.
a, b = (1, 2, 3), (1, 0, -1)
slopes = tuple(a[i] * x + b[i] * x**3 / 6 for i, x in enumerate(xyz))
velocity = [zero] * 3
for (i, j), slope in zip(pairs, slopes, strict=True):
    flux = mul(slope, cross(normals[i], normals[j]))
    velocity[i] = add(velocity[i], flux)
    velocity[j] = add(velocity[j], mul(-1, flux))
assert add(add(*velocity[:2]), velocity[2]) == zero
assert all(dot(u, v) == 0 for u, v in zip(normals, velocity, strict=True))
dx = tuple(dot(velocity[i], normals[j]) + dot(normals[i], velocity[j])
           for i, j in pairs)
expected = tuple(triple * (slopes[i - 2] - slopes[i - 1]) for i in range(3))
assert dx == expected and sum(dx) == 0 and dot(dx, slopes) == 0
assert 2 * xyz[1] * dx[1] != 0  # changing shell quadrupole contraction
wrong = (-dx[0], dx[1], dx[2])
assert sum(wrong) != 0 and wrong != expected
print(f"PASS spin   D={triple}  d(y^2)/dt={2 * xyz[1] * dx[1]}  wrong sign breaks plane")

# For equal coefficients, h=a r^2/2 + b r^4/48 on the spin plane.
# Along the ray (0,t,-t) compute the reciprocal speed coefficient
# directly from D^2=1-2t^2 and the polynomial derivative of h.
def normalized_twist(aa, bb):
    aa, bb = F(aa), F(bb)
    speed_t2 = -1 + bb / (6 * aa)
    return -speed_t2 / aa


assert normalized_twist(2, 1) == F(11, 24)
assert normalized_twist(2, 1) == F(1, 2) - F(1, 2) / (3 * 2**2)
assert normalized_twist(2, 12) == 0 and normalized_twist(2, 13) < 0
ratio = F(1, 10)
bound = 35 * ratio**2 / (1 - ratio)**4
assert bound == F(3500, 6561) < 1
assert 35 * F(1, 4)**2 / F(3, 4)**4 > 3
print(f"PASS twist  T'(0)/T(0)=11/24  kernel ratio bound={bound}  large quartic reverses sign")

# Funk mean via a basis of the plane and the one-dimensional chain rule.
e, n = mul(F(1, 3), (-2, 2, 1)), mul(F(1, 3), (2, 1, 2))
w, axis, radius = cross(e, n), (0, 0, 1), F(3, 2)
assert dot(e, n) == 0 and dot(w, w) == 1
mean = (e[2]**2 + w[2]**2) / 2 - F(1, 3)
assert mean == -(n[2]**2 - F(1, 3)) / 2
torque = mul(2 * e[2], cross(e, axis))
dn = mul(1 / radius, add(torque, mul(-dot(torque, n), n)))
forcing = -n[2] * dn[2]
Y = mul(radius, n)
primitive_rate = 2 * n[2]**2 * e[2] * cross(Y, e)[2] / radius**2
assert forcing == primitive_rate == -2 * e[2] * n[2]**2 * w[2] / radius != 0
assert 2 * n[2] * dn[2] != forcing  # omitting the great-circle multiplier
kappa = F(5, 7)
de = mul(kappa, cross(Y, e))
potential_rate = 2 * e[2] * de[2]
assert potential_rate - kappa * dot(Y, torque) == 0
assert potential_rate + kappa * dot(Y, torque) != 0


def odd_product(k):
    return prod(range(1, 2 * k + 1, 2))


# Haar-distributed last row, moment of 4 e_3^2 n_3^4 w_3^2.
moment = F(4 * prod(odd_product(j) for j in (1, 2, 1)), odd_product(5))
assert moment == F(4, 315)
print(f"PASS layer  incidence={forcing}  mean square={moment}  reversed torque loses energy")

# A rank-one negative Newton analogue, two labels, three fast cells each.
# Solve V = -u u^T (a - p N V) by a scalar Schur complement.
def project(v):
    return tuple(sum(v[3 * (i // 3):3 * (i // 3 + 1)], F(0)) / 3 for i in range(6))


def complement(v):
    return add(v, mul(-1, project(v)))


def weight(v):
    return tuple((2 if i < 3 else 3) * x for i, x in enumerate(v))


u = mul(F(1, 16), (1, 2, -1, -3, 1, 1))
a = (F(2),) * 3 + (F(-1),) * 3
g = mul(F(1, 5), (-1, 2, 2, -2, 1, 3))
Vg = mul(-dot(u, g), u)
V = mul(-dot(u, a) / (1 - dot(u, weight(complement(u)))), u)
q = add(a, mul(-1, weight(complement(V))))
assert V == mul(-dot(u, q), u) and project(q) == a
left = dot(g, project(V)) - dot(Vg, a)
right = -dot(add(g, weight(Vg)), complement(V))
assert left == right and left != -dot(g, complement(V))
A2 = sum(t * t / p for t, p in zip(q, weight((1,) * 6), strict=True)) + dot(q, V)
split = sum(t * t / p for t, p in zip(a, weight((1,) * 6), strict=True)) + dot(a, V)
assert A2 == split and A2 != split - 2 * dot(a, V)
print(f"PASS defect 2A2={A2}  projected identity={left}  missing polarization fails")
# Project mu^2 Q2 onto Q2, averaging in latitude after azimuthal integration.
mass = F(1) - F(2, 3) + F(1, 5)
weighted = F(1, 3) - F(2, 5) + F(1, 7)
assert weighted / mass == F(1, 7) and weighted / mass != F(1, 3)
assert -32 * weighted / mass == F(-32, 7)
print("PASS shape  second variation coefficient=-32/7  unweighted latitude fails")

# Overlap for two small balls along a free flight in three dimensions.
# On u>r the Radon transform bound uses (r/u)^3. A missing velocity
# restriction gives 1/r and has no uniform dyadic bound.
for j in (2, 8, 24):
    scale = F(1, 2**j)
    unit = 1 + scale**2 * (scale**-2 - 1) / 2
    assert unit == (3-scale**2)/2 and unit < F(3, 2) < 1/scale
print("PASS visits  one-sided integrated majorant < 3/2  dropping velocity restriction fails")
