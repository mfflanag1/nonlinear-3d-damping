"""Exact controls for the static budget, holonomy, velocity loss and top band."""
import sympy as s

def convexity():
    h, k, scale, y = s.symbols("h k scale y", positive=True)
    f = scale*h**k
    w = f.diff(h)
    prime = (y/scale)**(1/k)
    assert s.simplify(prime.subs(y,f) - h) == 0
    assert s.simplify(prime.diff(y).subs(y,f)*w - 1) == 0
    assert s.simplify(w/f - k/h) == 0
    assert s.simplify((scale*h**(k+1)/(k+1)).diff(h,2)-w) == 0
    print("PASS interior convexity, reciprocal weight, relative launch and dual curvature")

def budget():
    # Three invariant and two complementary directions, rational lift.
    J = s.Matrix([[1,0],[2,1],[1,-1],[2,2],[-1,1]])/5
    N = s.diag(0,0,0,1,1)
    C = s.eye(2)-J.T*N*J
    a = s.Matrix([2,-1,1,0,0])
    v = -C.inv()*J.T*a
    q = a-N*J*v
    energy = lambda u: u.dot(u)-(J.T*u).dot(J.T*u)
    exact = a.dot(a)-v.dot(C*v)
    assert v+J.T*q == s.zeros(2,1)
    assert energy(q) == exact
    x,y = s.symbols("x y", real=True)
    r = s.Matrix([0,0,0,x,y])
    assert s.expand(energy(q+r)-exact-energy(r)) == 0
    assert s.expand(energy(r)-(17*x*x+23*y*y)/25) == 0
    assert exact != a.dot(a)-v.dot(v)
    assert energy(q+a) != exact+energy(a)
    print("PASS static identity, arbitrary complementary pair and coercivity; bare and off-slice rejected")

def primitive():
    # D applied to the moving integral is its boundary jump, by Leibniz.
    t,T = s.symbols("t T", positive=True)
    f = s.Function("f")
    tau = s.symbols("tau")
    z = s.symbols("z", nonzero=True)
    jump = s.diff(s.Integral(f(tau),(tau,t,t+T)),t)
    assert s.cancel(jump.subs(f(t+T),z*f(t))/(z-1)-f(t)) == 0
    # For the zero mode, integrate by parts in the moving first moment.
    u = s.symbols("u", real=True)
    shifted = s.Integral((u-t)*f(u),(u,t,t+T))/T
    deriv = s.diff(shifted,t).subs(f(t+T),f(t))
    assert s.simplify(deriv - f(t) + s.Integral(f(u),(u,t,t+T))/T) == 0
    bad = s.diff(shifted,t).subs(f(t+T),z*f(t))
    assert s.simplify(bad-deriv - (z-1)*f(t)) == 0
    assert s.simplify(bad-deriv) != 0
    print("PASS moving primitive and periodic first moment; wrong period-only inverse rejected")

def velocity():
    h,r,u = s.symbols("h r u", positive=True)
    J = r*u
    actual = s.integrate((r/J)**2*u,(u,h/r,1))
    bad = s.integrate(u/J**2,(u,h/r,1))
    assert s.simplify(actual-s.log(r/h)) == 0
    assert s.simplify(bad-actual/r**2) == 0
    assert s.limit(bad.subs(h,r/2),r,0,dir="+") == s.oo
    print("PASS cylindrical integral log(r/h); dropping |x| gives an extra r^-2")

def band():
    # Radial, dipole, two top directions and a lower even component.
    G = s.diag(12,0,6,6,1)/10
    v = s.Matrix([2,1,5,10,3])/5
    lam = G[2,2]
    raw = lam*(v.dot(v)-v[1]**2)-v.dot(G*v)
    corrected = raw+G[0,0]*v[0]**2
    assert corrected == lam*v[0]**2+(lam-G[4,4])*v[4]**2
    assert raw < (lam-G[4,4])*v[4]**2
    alt = s.Matrix([0,0,1,0,1])
    ref = s.Matrix([0,s.sqrt(s.Rational(5,6)),s.sqrt(s.Rational(7,6)),0,0])
    assert alt.dot(G*alt) == ref.dot(G*ref) and alt.dot(alt) == ref.dot(ref)
    assert alt[1] != ref[1]
    print("PASS top-space deficit; radial and dipole omissions rejected")

convexity()
budget()
primitive()
velocity()
band()
