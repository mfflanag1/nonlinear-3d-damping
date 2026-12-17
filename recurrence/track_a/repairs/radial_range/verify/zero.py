"""Direct Laurent-polynomial checks of the fourth sine, drift and latitude.
Use unaveraged vector fields. All equalities in this file are exact.
"""
import sympy as sp

z, w, t = sp.symbols("z w t", nonzero=True)  # w = exp(i phi), t = exp(i omega s)
x, y, j, lam, b = sp.symbols("x y j lambda b", nonzero=True)
ii = sp.I
g = 1-z*z
h = -2*z*g
omega = 2*lam


def C(m, n):
    return (w**m/t**n+t**n/w**m)/2


def S(m, n):
    return (w**m/t**n-t**n/w**m)/(2*ii)


def dphi(a):
    return ii*w*sp.diff(a, w)


def ds(a):
    return ii*omega*t*sp.diff(a, t)


def pb(a, c):
    return sp.expand((dphi(a)*sp.diff(c, z)-sp.diff(a, z)*dphi(c))/j)


def avg(a):
    return sp.expand(a).coeff(t, 0)


def fourth(a):
    return sp.factor(ii*(avg(a).coeff(w, 4)-avg(a).coeff(w, -4)))


Y = b*g*(x*C(2, 1)+y*C(2, -1))
F = -lam*g*(x*C(2, 1)-y*C(2, -1))
P = g*(x*S(2, 1)+y*S(2, -1))/2
B = b*x*y*h*C(0, 2)/j


def D(u):
    return pb(u, F)


def G(u):
    return -pb(u, P)


assert sp.expand(ds(P)-F) == 0
assert sp.expand(ds(B)+D(Y)) == 0
assert sp.expand(ds(B)-D(Y)) != 0
drift = lam*(x*x-y*y)*(-1+3*z*z)/j**2
for m, pol in [(2, g), (4, z*g**2), (8, z**3*g**4)]:
    U = pol*C(m, 0)
    assert sp.expand((D(G(U))-G(D(U)))/2-drift*dphi(U)) == 0
    assert sp.expand(-avg(G(D(U)))-drift*dphi(U)) == 0
    if m == 4:
        control = fourth(-G(D(U)))
        assert sp.simplify(control.subs(z, 1/sp.sqrt(3))) == 0
        assert sp.simplify(control.subs(z, sp.Rational(1, 2))) != 0
a = fourth(-G(D(B)))
pred = 6*lam*b*x*y*(x*x-y*y)*z*g*g/j**3
assert sp.simplify(a-pred) == 0
node = sp.simplify(a.subs(z, 1/sp.sqrt(3)))
assert node != 0 and a != -pred
print("Raw sine from transported zonal term:", a)
print("Fourth sine at positive node:", node)
print("Free fourth sine derivative coefficient:", control)
print("PASS exact bracket, time primitive, drift, nodes, sign and off-node controls")
