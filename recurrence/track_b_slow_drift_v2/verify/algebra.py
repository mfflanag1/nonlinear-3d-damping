"""Exact tests of the sphere algebra. Two shells here are a toy, not a VP discretization."""
import sympy as s

x, y, z = n = s.symbols("x y z", real=True)
def br(a,b):
    return s.expand(sum(t*(a.diff(u)*b.diff(v)-a.diff(v)*b.diff(u))
                        for t,u,v in (n,(y,z,x),(z,x,y))))

def av(a):
    val = 0
    for abc, c in s.Poly(s.expand(a),n).terms():
        if all(i%2==0 for i in abc):
            val += c*s.prod(s.factorial2(i-1) for i in abc)/s.factorial2(sum(abc)+1)
    return s.factor(val)

def check(label, expr, zero=True):
    q = s.factor(expr)
    print(label, q)
    assert (q==0) == zero, label

r2 = sum(t*t for t in n)
Q = x*x-y*y
Z = 3*z*z-r2
B = x*y*z
W = 35*z**4-30*r2*z*z+3*r2*r2
check("radial",br(r2,Q))
check("common axis",br(z**3+Z,Z))
check("misaligned axes",br(Z,3*x**2-r2),False)
check("same quadrupole",br(Q,Q))
check("canonical sign {x,z}+y",br(x,z)+y)
check("odd cubic x quad",br(B,Q),False)
check("degree four test",av(W*br(B,Q)),False)
check("odd linear x quad degree four",av(W*br(z,Q)))
check("off-axis dipole",br(z,Q),False)
omega, lam = s.symbols("omega lam")
H = -Q/lam
check("rotating residual",br(Q+lam*omega*z,H-omega*z))
check("wrong sign rotation",br(Q+lam*omega*z,H+omega*z),False)
# Compare a symmetric response and the same channels with mismatched coupling.
G = s.Matrix([[3,1],[1,2]])
a = s.Matrix([Q+z+2*B,2*x*y+3*z])
even = s.Matrix([Q,2*x*y])
h = -G*even
da = s.Matrix([br(h[i],a[i]) for i in range(2)])
dot = lambda u,v: av(u.dot(v))
check("quadratic Casimir",dot(a,da))
check("slow Hamiltonian",dot(h,da))
check("total angular momentum z",av(z*sum(da)))
check("single shell momentum z",av(z*da[0]),False)
check("field norm with wrong metric / 2",dot(-G*h,da),False)
check("broken reciprocity torque",av(z*(sum(da)+br(even[0],a[1]))),False)
check("drop divergence-free velocity",av((x**2)*(1-x**2)),False)
# Two even profiles with different axes. The mean field loses the odd tangent.
u, v = s.symbols('u v')
a1, a2 = u*Q, v*Z
h1, h2 = -3*a1-a2,-a1-2*a2
d1, d2 = br(h1,a1), br(h2,a2)
check("even pair odd tangent",d1,False)
check("odd invisible",d1+d1.xreplace({t:-t for t in n}))
check("even pair curvature test 1",av(W*br(h1,d1)),False)
check("even pair curvature test 2",av(W*br(h2,d2)),False)
print("PASS algebra (exact illustrative identities only)")
