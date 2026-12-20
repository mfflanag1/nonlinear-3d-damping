"""Algebra and negative controls for two prescribed frequency profiles."""
from math import cos, sin, isclose, pi
from fractions import Fraction as F


def close(x, y, tol=1e-12):
    return isclose(x, y, abs_tol=tol, rel_tol=tol)


def poly_gradient(theta, n):
    x,y,_ = n
    c,s = cos(2*theta),sin(2*theta)
    return (2*(x*c+y*s),2*(-y*c+x*s),0)


def bracket(g, h, n, J):
    return sum(n[i]*(g[i-2]*h[i-1]-g[i-1]*h[i-2]) for i in range(3))/J


def mix(g, h, a, b):
    return tuple(a*x+b*y for x,y in zip(g,h))


J, a, b = .61, 1.3, -.72
lam, nu = .47,.23
n = (2/3,1/3,2/3)
delta = nu-lam
P = pi/abs(delta)
wrong_sign = 0
for j in range(-25,26):
    t = j*P/11
    g, h = poly_gradient(lam*t,n), poly_gradient(nu*t,n)
    tangent = bracket(mix(g,h,a,b),mix(g,h,lam*a,nu*b),n,J)
    z = n[2]
    primitive_derivative = 4*a*b*z*(1-z*z)*delta*sin(2*delta*t)/J
    assert close(tangent,primitive_derivative)
    wrong_sign += int(not close(tangent,-primitive_derivative))
    for theta,u in ((lam*t,lam),(nu*t,nu)):
        grad = poly_gradient(theta,n)
        actual = bracket((0,0,J),mix(grad,grad,u,0),n,J)
        deriv = 2*u*((2*n[0]*n[1])*cos(2*theta)-
                     (n[0]**2-n[1]**2)*sin(2*theta))
        assert close(actual,deriv)
assert wrong_sign > 40
print("51 direct angular derivative and torque checks")
print("Wrong primitive sign rejected at",wrong_sign,"times")
# A cubic has a nonzero degree-three harmonic even though part is linear.
# With z uniform on [-1,1], P3=(5z^3-3z)/2.
moment = (8*F(1,5)-3*F(1,3)-5*F(1,7))/2
assert moment == F(-2,35)
print("z(1-z^2) degree-three projection",moment)
assert 1/2-4/pi**2 > 0
for j in range(13):
    # Sum of the two extracted quadrupoles, normalized to equal one in phase.
    t = j*P/2
    value = ((cos(2*lam*t)+cos(2*nu*t))**2+
             (sin(2*lam*t)+sin(2*nu*t))**2)**0.5 / 2
    assert close(value,1-(j%2))
    # False diagnostic: norm of either profile alone never finds a trough.
    assert close((cos(2*nu*t)**2+sin(2*nu*t)**2)**0.5,1)
print("13 alternating maxima and minima of the leading observable")

# Three equal cross responses are a model, not a claim about the star.
def test_three_axes():
    from math import sqrt
    a = [(1., 0., 0.), (-.5, sqrt(3)/2, 0.), (-.5, -sqrt(3)/2, 0.)]
    b = [(-p[1], p[0], 0.) for p in a]
    z = (0., 0., 1.)
    n = (2/3, 1/3, 2/3)
    def inner(p, q):
        return sum(x*y for x, y in zip(p, q))
    def add(p, q):
        return tuple(x+y for x, y in zip(p, q))
    def mul(t, p):
        return tuple(t*x for x in p)
    def skew(p, q):
        return tuple(p[i-2]*q[i-1]-p[i-1]*q[i-2] for i in range(3))
    def gradients(c, s):
        d = [add(mul(c, p), mul(s, z)) for p in b]
        return [mul(2, add(mul(inner(q,n), p), mul(inner(p,n), q)))
                for p,q in zip(a,d)]
    def mixed(c, s):
        d = [add(mul(c,p), mul(s,z)) for p in b]
        return 2*sum(inner(v,a[1])*inner(v,d[1]) for v in (a[0],d[0]))
    for c,s in ((1.,0.),(.6,.8),(-.8,.6),(0.,1.)):
        q, dq = gradients(c,s), gradients(-s,c)
        assert max(map(abs,map(sum,zip(*q)))) < 1.e-13
        assert abs(mixed(c,s)-1.5*sqrt(3)*c*s*s) < 1.e-13
        # G has diagonal two and off-diagonal one, J=1, f_j=1 on j
        for j in range(3):
            response = add(mul(2,q[j]),add(q[j-1],q[j-2]))
            torque = inner(n,skew(add(a[j],q[j]),response))
            assert abs(torque-.5*inner(n,dq[j])) < 1.e-13
    # Changing a single mutual entry symmetrically spoils the identity.
    q = gradients(.6,.8)
    assert abs(inner(n,skew(add(a[0],q[0]),mul(.1,q[1])))) > 1.e-4
    assert mixed(1,0) == 0 and mixed(.6,.8) > .5
    print("three-axis angular identity and unequal-coupling rejection PASS")


test_three_axes()

print("PASS analytic-formula diagnostics only")
