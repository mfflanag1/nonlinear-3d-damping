"""Independent finite examples. They are not estimates for a stellar solution."""
from math import acos, cos, sin, pi, sqrt, fsum

count = 0


def paired(name, value, reference, control, tol=1e-9, floor=1e-5):
    global count
    err = abs(value-reference)
    bad = abs(control-reference)
    if not (err < tol and bad > floor and floor > tol):
        raise SystemExit(f"FAIL {name} {value} {reference} {control} {err} {bad}")
    count += 1
    print(f"{name}  error < {tol:.1e}   rejected control error > {floor:.1e}")

from cmath import exp

# Independent pendulum integration, including the angle variation.
# U = cos(psi), nu = -2. Stable point at (psi,y) = (0,0).
nu = -2.


def flow(theta, speed, s, n=800):
    state = (theta, speed, 1., 0., 0.)
    def rhs(z):
        psi, y, a, da, u = z
        return y, nu*sin(psi), da, nu*cos(psi)*a, sin(psi)
    dt = s/n
    def shift(z, f, scale):
        return tuple(x+scale*t for x, t in zip(z, f))
    for _ in range(n):
        a = rhs(state)
        b = rhs(shift(state, a, dt/2))
        c = rhs(shift(state, b, dt/2))
        d = rhs(shift(state, c, dt))
        state = shift(state, [i+2*j+2*k+l for i,j,k,l in zip(a,b,c,d)], dt/6)
    return state


for s in (.15, .55, .96):
    psi, y, A, _, u = flow(.4, .33, s)
    paired(f"energy s={s}", y*y/2+nu*cos(psi), .33**2/2+nu*cos(.4),
           y*y/2-nu*cos(psi))
    paired(f"material label s={s}", y-nu*u, .33, y+nu*u)
    h = 1.e-4
    fd = (flow(.4+h, .33, s)[0]-flow(.4-h, .33, s)[0])/(2*h)
    paired(f"angle differential s={s}", A, fd, 1., 1e-8)
for s in (.1, pi/(2*sqrt(2)), 1.5):
    paired(f"fold s={s:.4f}", flow(0., 0., s)[2], cos(sqrt(2)*s), 1.)

# Direct two-channel solution, compared with the reduced formula.
phi0 = acos(-8/201)/4
Aminus, Aplus, B, C = 1/6720, 67/17920, 247/14336, 41/645120
for phi in (.31, .52, phi0):
    D5 = D9 = 0.
    for angle in (phi, pi/2-phi):
        Q = 1/(cos(angle)/sin(angle)-1j)
        r = Q/sin(angle)
        a1 = -1j/48*Q*abs(r)**2*r
        a2 = 1j/720*1j*(-1)*abs(r)**2*r*r
        L8 = -C*abs(r)**4*r+(Aminus*a1.conjugate()*r*r+Aplus*abs(r)**2*a1)
        L8 += 2*B*r.conjugate()*a2
        D5 += (abs(r)**2*r*r).real
        D9 += (L8*r).real
        paired(f"scattering phase {angle:.4f}", (1+2j*Q)*r.conjugate(), r,
               (1-2j*Q)*r.conjugate())
    paired(f"signed fifth {phi:.4f}", D5, 0., 2.)
    exact = -(Aminus+Aplus*cos(4*phi))/48
    paired(f"signed ninth {phi:.4f}", D9, exact, exact+Aminus/48, 1e-13, 1e-6)
paired("joint zero", D9, 0., Aminus/48, 1e-13, 1e-6)

# Causal denominator by direct quadrature, with a reversed time control.
for x in (-.53, .1, 1.7):
    t, n = 2.28, 8192
    z = 1j*t/n * sum(exp(-1j*x*(j+.5)*t/n) for j in range(n))
    paired(f"outgoing primitive {x}", z, (1-exp(-1j*x*t))/x, -z.conjugate(), 3e-8)
# Exactly rationally related centers must be combined before applying separation.
for j, k in [(2, 3), (7, 8), (25, 26)]:
    x = (j+1)/j
    v = (k+1)/k
    paired(f"ray separation {j},{k}", abs(x-v)*j*k, 1., abs(x-v))
print(f"PASS numerical {count} pairs, all controls rejected")
