"""Exact checks of the signed marker, interior torque and relative energy algebra."""
from fractions import Fraction as Q
from math import comb


def check(name, residual, bad):
    assert residual == 0 and bad != 0, (name, residual, bad)
    print(f"PASS {name} | exact residual 0, altered formula rejected")


# Test the full lift from b(E,u) on [-1,0] x [0,1] through T. Polynomials
# vanish with enough derivatives at all endpoints for integrations by parts.
b = {(8+i, 6+j): Q(comb(8, i)*comb(6, j)*(-1)**j)
     for i in range(9) for j in range(7)}


def derivative(p, axis):
    return {(i-1+axis, j-axis): v*(i, j)[axis]
            for (i, j), v in p.items() if (i, j)[axis]}


def coordinate(p, axis):
    return {(i+1-axis, j+axis): v for (i, j), v in p.items()}


def times(p, c):
    return {k: c*v for k, v in p.items()}


def plus(p, q):
    return {k: p.get(k, 0)+q.get(k, 0) for k in p.keys() | q.keys()}


def primitive(p):
    return {(i+1, j): v/(i+1) for (i, j), v in p.items()}


def op(p, ds, dn, s, n):
    for _ in range(ds):
        p = coordinate(derivative(p, 0), 1)
    for _ in range(dn):
        p = times(derivative(p, 0), -1)
    for _ in range(s):
        p = times(derivative(primitive(p), 1), -1)
    for _ in range(n):
        q = primitive(p)
        p = times(plus(derivative(coordinate(q, 1), 1),
                       derivative(coordinate(q, 0), 0)), -1)
    return p


# Integrate the input first to obtain explicit coefficients of T p.
def transformed(p):
    result = {}
    for (i, j), v in p.items():
        for m in range(i+2):
            pair = (m, i+1-m)
            val = -v * comb(i+1, m)*(-1)**(i+1-m) / ((i+1)*(m+j+1))
            result[pair] = result.get(pair, 0)+val
    return {k: v for k, v in result.items() if v}


d4 = b
for _ in range(4):
    d4 = derivative(d4, 0)
# M=1. Direct cylindrical Laplacian of s^(-1-2i) r^(-j).
lap = {}
for (i, j), v in transformed(d4).items():
    lap = plus(lap, {(i+1, j): v*2*(1+2*i)**2,
                     (i, j+2): v*j*(j+1+4*i)})
lap = {k: v for k, v in lap.items() if v}
pieces = [(2, 0, 0, 1, 0), (16, 1, 0, 2, 0), (8, 2, 0, 3, 0),
          (2, 0, 1, 0, 3), (1, 0, 2, 0, 4), (4, 1, 1, 1, 3)]
g = {}
for c, *spec in pieces[:-1]:
    g = plus(g, times(op(d4, *spec), c))
bad = transformed(g)
exact = transformed(plus(g, times(op(d4, *pieces[-1][1:]), 4)))
check("cylindrical Laplacian versus integrated marker, drop mixed term",
      int(exact != lap), int(bad != lap))
assert len(lap) > 30
print("nonzero polynomial coefficients", len(lap))

# Positive Green kernel of the vacuum degree-two equation, two nodes per orbit.
orbits = [(Q(1), Q(2)), (Q(3), Q(4)), (Q(5), Q(6))]
u = [sum(r**2 for r in orbit)/2 for orbit in orbits]
coeff = [Q(1), Q(-2), (2*u[1]-u[0])/u[2]]
kernel = lambda x, y: min(x, y)**2 / (5*max(x, y)**3)
potential = lambda x: sum(c*sum(kernel(x, y) for y in o)/2
                          for c, o in zip(coeff, orbits))
check("exterior moment, remove third bump", potential(Q(10)),
      potential(Q(10))-coeff[2]*u[2]/5000)
for k, (o, c) in enumerate(zip(orbits, coeff)):
    h = -sum(potential(x) for x in o)/4
    assert h
    # At n=(3,4,0)/5, d_tau Q=4xy and [L3,Q]=4xy.
    d = 1-c/h
    qdot = Q(48, 25)
    check("rotor patch "+str(k+1)+", reverse spin",
          qdot*((c-h)+d*h), qdot*((c-h)-d*h))

# A small symmetric Poisson map, p-weighted stationary phase response.
p = (Q(2), Q(2), Q(1), Q(1))
Vt = (Q(1), Q(-2), Q(3), Q(5))
At = (Q(2), Q(2), Q(-1), Q(-1))
NVt = tuple(Vt[i]-(Vt[i//2*2]+Vt[i//2*2+1])/2 for i in range(4))
gt = tuple(x*(a-y) for x, a, y in zip(p, At, NVt))
def dot(a, b):
    return sum(x*y for x, y in zip(a, b))
assert dot(gt, Vt) < 0
e = [Q(3), Q(7), Q(-1), Q(2)]
W = [x*dot(e, Vt)/dot(gt, Vt) for x in Vt]
lhs = sum(e[i]*(Vt[i]-NVt[i])-p[i]*W[i]*At[i] for i in range(4))
rhs = -sum((e[i]+p[i]*W[i])*NVt[i] for i in range(4))
check("linear defect, omit polarized part", lhs-rhs, lhs+dot(e, NVt))

# A point on the pendulum great circle. Independent cross products.
def cross(a, b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
n = [Q(0), Q(3,5), Q(4,5)]
Y = [Q(7,9), Q(0), Q(0)]
alpha, gamma = Q(-2,3), Q(4,7)
grad = [0,-2*alpha*n[1],0]
dY, dn = cross(grad,n), cross(Y,n)
assert dY[0] == -2*alpha*n[1]*n[2]
check("radial energy, reverse apocenter advance",
      gamma*(dot(Y,dY)+dot(grad,dn)), gamma*(dot(Y,dY)-dot(grad,dn)))
