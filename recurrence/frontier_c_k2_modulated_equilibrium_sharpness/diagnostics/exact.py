"""Finite rational models and exponent bookkeeping. No PDE proof inputs."""
from fractions import Fraction as F

count = 0


def pair(label, computed, predicted, wrong):
    global count
    if computed != predicted:
        raise ValueError(f"{label} mismatch {computed!r}, expected {predicted!r}")
    if computed == wrong:
        raise ValueError(f"{label} missed negative control")
    count += 1
    print("PASS", label, "| altered formula rejected")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def sub(x, y):
    return [a-b for a, b in zip(x, y)]


def mul(A, v):
    return [dot(row, v) for row in A]


def pi(v):
    return [sum(v[3*i:3*i+3])/3 for i in range(2) for _ in range(3)]


def solve(A, b):
    rows = [list(row)+[y] for row, y in zip(A, b)]
    for j in range(len(rows)):
        pivot = next(k for k in range(j, len(rows)) if rows[k][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        rows[j] = [a/rows[j][j] for a in rows[j]]
        for k, row in enumerate(rows):
            if k != j:
                rows[k] = sub(row, [row[j]*x for x in rows[j]])
    return [row[-1] for row in rows]


# Two orbit means, three nodes apiece, and a triangular mass-to-field map.
f = list(map(F, [1, 3, 2, 7, 3, 5]))
g = pi(f)
e = sub(f, g)
A = [[F(int(i >= j), i+4) for j in range(6)] for i in range(6)]
At = list(zip(*A))
field = lambda v: mul(A, v)
norm2 = lambda v: dot(v, v)
E = list(map(F, [1]*3 + [4]*3))
kin = [u+v for u, v in zip(E, mul(At, field(g)))]
energy = lambda v: dot(v, kin)-norm2(field(v))/2
pair("projected energy", energy(g)-energy(f), norm2(field(e))/2, -norm2(field(e))/2)
pair("projection variance", norm2(f)-norm2(g), norm2(e), F(0))
pair("orbit energy orthogonality", dot(E, e), F(0), dot(kin, e))

# Eliminate phase polarization, solving independently in phase and field.
I = [[F(i == j) for j in range(6)] for i in range(6)]
N = lambda v: sub(v, pi(v))
P = lambda v: [x*F(1 + i//3, 9) for i, x in enumerate(N(v))]


def invert_response(action, vector):
    return solve(zip(*(sub(unit, action(unit)) for unit in I)), vector)


s = list(map(F, [-1]*3 + [1]*3))
phase = invert_response(lambda v: P(mul(At, field(v))), s)
wave = invert_response(lambda v: field(P(mul(At, v))), field(s))
pair("static inverse", wave, field(phase), field(s))
pair("projected law", pi(phase), s, phase)
lam = F(24, 25)
pair("homology energy", F(-12, 7)/lam, F(-25, 14), F(-12, 7)*lam)

# Pointwise product rule with independently assigned derivatives.
B0, C, u, F0 = map(F, [2, 5, -2, 7])
Bt, flux, residual, Ft = map(F, [3, 11, -7, 13])
dq = residual-F0*flux
dB = Bt+flux
dW = dB*u+B0*dq+B0*dB*F0+B0*B0*Ft/2
rhs = dW-(u+B0*F0)*Bt-B0*residual-B0*B0*Ft/2
pair("two static derivatives", u*flux, rhs, rhs+B0*B0*Ft/2)

# Compare the root of each monomial envelope to the formula in the table.
matrix = [(F(1), F(1)), (F(3, 2), F(1)), (F(2), F(6, 7)),
          (F(9, 4), F(4, 5)), (F(5, 2), F(2, 3))]
for beta, ans in matrix:
    terms = [(F(2), -1), (F(3), 0), (F(4), F(3, 2))]
    crossings = [(power-1)/(beta+time) for power, time in terms if beta+time > 0]
    pair(f"horizon beta={beta}", min([F(1)] + crossings), ans,
         1/beta if beta != 1 else F(1, 2))

for d in [9, 53, 197]:
    old, delay = F(7, 3), F(1001, 7)
    t = delay
    valid = True
    control = True
    for j in range(1, d):
        m = d-j+1
        t = (m*t+old)/(m-1)
        valid &= t == (d*delay+j*old)/(d-j)
        control &= t == (d*delay-j*old)/(d-j)
    pair(f"lowering times N={d}", valid, True, control)

s0, h0 = F(1, 32), F(3, 64)
tau = F(1, 100000)
costs = (h0/2-s0, s0-h0+2*tau, -h0/2+2*tau, -F(1, 8)+2*s0+2*tau)
pair("phase and nonlinear power margins", max(costs), -F(1, 128), max(costs+(s0,)))
pair("freezing spectral phase", F(1, 4)-1+F(1, 4), -F(1, 2), F(1, 2))
# Check the two strict inequalities of the stopped spatial criterion.
alpha, rho = F(3, 5), F(5, 4)
g = (5*alpha-2)/(2-alpha)
block = 1-alpha/2-rho*alpha
pair("trajectory integrability", g, F(5, 7), (5*F(2, 3)-2)/(2-F(2, 3)))
pair("dyadic work margin", block, -F(1, 20), 1-alpha/2-alpha)
pair("dyadic criterion at inverse size", min(F(2), F(5, 2)-1, F(4)-F(3, 2)-1),
     F(3, 2), F(1))
print("EXACT", count, "pairs")
