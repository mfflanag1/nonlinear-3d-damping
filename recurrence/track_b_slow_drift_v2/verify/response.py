"""Analytic checks of the static response, (18)--(20) and the phase generator."""
import sympy as s

R = s.Rational
x,y,z = n = s.symbols("x y z", real=True)
normal = s.Matrix(n)
r2 = normal.dot(normal)
Q, Z, B = x*x-y*y, 3*z*z-r2, x*y*z
W4 = 35*z**4-30*r2*z*z+3*r2**2

def av(f):
    terms = s.Poly(f, n).terms()
    return s.expand(sum(c*s.prod(s.factorial2(t-1) for t in m)/s.factorial2(sum(m)+1)
                        for m,c in terms if all(t%2==0 for t in m)))

def grad(f):
    return s.Matrix([f.diff(t) for t in n])

def br(f,g):
    return s.expand(normal.dot(grad(f).cross(grad(g))))

# Normalize the great circle by its moments of cos(phi).
c = s.symbols("c")
for ell in range(21):
    P = s.legendre(ell,c)
    p = P.subs(c,0)
    def circle(scale):
        return sum(t*s.binomial(j,j//2)*(scale/4)**(j//2)
                   for (j,),t in s.Poly(P,c).terms() if not j%2)
    assert s.expand(circle(1-z*z)-p*P.subs(c,z)) == 0
    assert circle(s.S.One) == p*p   # Funk square, arcsine measure
    if ell%2:
        assert p == 0
    else:
        assert p == (-1)**(ell//2)*s.binomial(ell,ell//2)/2**ell
        assert s.legendre(ell+2,0) == -p*R(ell+1,ell+2)
p2, p4 = s.legendre(2,0), s.legendre(4,0)
assert (p2,p4,(p4/p2)**2) == (-R(1,2),R(3,8),R(9,16))

r,t = s.symbols("r t",positive=True)
for ell in (2,3,4,7):
    left = r**ell/((2*ell+1)*t**(ell+1))
    right = t**ell/((2*ell+1)*r**(ell+1))
    for f in (left,right):
        assert s.cancel((r*r*f.diff(r)).diff(r)-ell*(ell+1)*f) == 0
    assert (right-left).subs(r,t) == 0 and (r*r*(right-left).diff(r)).subs(r,t) == -1
    norm = s.integrate(t*right,(t,0,r))+s.integrate(t*left,(t,r,s.oo))
    assert s.cancel(norm-r/(2*ell+1)*(R(1,ell-1)+R(1,ell+2))) == 0
print("PASS Funk and double-circle laws through degree 20, 9/16, Green ODE, jump and integral")

# Constant action weights. The matrix example checks algebra only.
U = s.Matrix([[2,1],[1,2]])/3
S,W = s.diag(4,5),s.diag(2,3)
F = p2*U
D = S-W+F.T*F
K = F*(S-W).inv()*F.T
G = F*D.inv()*F.T
Gt = F*D.inv()*S*D.inv()*F.T
assert G == K*(s.eye(2)+K).inv()
top = s.ones(2,1)
lam = R(1,9)
assert G*top == lam*top and top+G*top/lam == 2*top
assert (U*(-D.inv()*F.T*top)) == 2*G*top
h = s.symbols("h",positive=True)
assert s.cancel(1-R(9,16)*(1+h)/(1+R(9,16)*h)-7/(16+9*h)) == 0

# Cartesian torque of Q on a great circle. E[X_i X_j] = (I-n n^t)_ij/2.
X = s.Matrix(s.symbols("X1:4"))
V = s.Matrix(s.symbols("v1:4"))
L = X.cross(V)
pb = lambda f,g: sum(f.diff(a)*g.diff(b)-f.diff(b)*g.diff(a) for a,b in zip(X,V))
assert s.expand(pb(L[0],L[1])-L[2]) == 0
tensor = (s.eye(3)-normal*normal.T)/2
diag = s.diag(1,-1,0)
torque = s.zeros(3,1)
for i in range(3):
    for j in range(3):
        torque -= 2*tensor[i,j]*s.eye(3)[:,i].cross(diag[:,j])
moment = 2*(y*torque[0]+x*torque[1])
assert av(Q*moment) == 0
assert 2*av(z*moment) == av(8*x*x*y*y) == R(8,15)
print("PASS exact rational Woodbury, principal response and reversed sign, torque 8/15")

# Traceless symmetric matrix and the labelwise law of the rotating bar.
a,b,c,d,e = s.symbols("a b c d e",real=True)
A = s.Matrix([[a,b,c],[b,d,e],[c,e,-a-d]])
Y = s.expand(normal.dot(A*normal))
tr2,tr3 = (A**2).trace(),(A**3).trace()
assert s.expand(av(Y**2)-2*tr2/15) == 0
assert s.expand(av(Y**3)-8*tr3/105) == 0
assert s.expand(av(Y*z*z)-2*A[2,2]/15) == 0
assert s.expand(av(Y**2*z*z)-(2*tr2+8*(A**2)[2,2])/105) == 0
assert s.expand(av(Y**4)-4*tr2**2/105) == 0
assert av(W4*Y) == 0
u,v,g,h,J,omega,mult = s.symbols("u v g h J omega mult", real=True)
wave = mult*(g*Y+omega*J*z)
H = -g*Y
assert s.expand(wave+mult*(H-omega*J*z)) == 0
assert s.expand(-omega*br(wave,z)+br(wave,H)/J) == 0
assert s.expand(av((u*Y+v*z)**3) - u**3*av(Y**3) - 3*u*v**2*av(Y*z*z)) == 0
assert s.expand(av((u*Y+v*z)**4).coeff(u,2).coeff(v,2)-6*av(Y**2*z*z)) == 0
assert s.factor(s.Matrix([[1,1,1],[a,b,c],[a*a,b*b,c*c]]).det()-(b-a)*(c-a)*(c-b)) == 0
print("PASS bar identity for any traceless quadratic, moments through degree four and Vandermonde")

assert br(Q,Z) == -24*B
assert br(B,Q) == 2*(2*x*x*y*y-x*x*z*z-y*y*z*z)
assert av(W4*br(B,Q)) == R(32,63) and av(W4*br(B,Z)) == 0
assert av(Z*br(B,Q)) == -R(8,35) and av(Q*br(B,Z)) == R(8,35)
dot = br(-h*Q-g*Z,u*Q+v*Z)/J
assert s.cancel(dot+24*B*(u*g-v*h)/J) == 0
assert s.cancel(av(W4*br(-h*Q-g*Z,dot))/J + R(256,21)*h*(u*g-v*h)/J**2) == 0
assert av(W4*br(-h*Q,J*c*B)/J) == R(32,63)*c*h

# Compare independent differentiation of the ordinary metric with (20).
u,v = s.eye(2)[:,0],s.eye(2)[:,1]
odd = s.Matrix([1,2])
state = u*Q+v*Z+odd*B
P = -(G*u)*Q-(G*v)*Z
velocity = s.Matrix([br(P[i],state[i]) for i in range(2)])
for response in (Gt,G):
    direct = av(velocity.dot(response*(u*Q+v*Z)))
    det = (response*u).multiply_elementwise(G*v)-(response*v).multiply_elementwise(G*u)
    assert direct == R(8,35)*odd.dot(det)
    assert (direct==0) == (response==G)
print("PASS -24, 32/63, -256/21, both signs of 8/35, ordinary metric derivative vs static law")

basis = [Q,2*x*y,2*x*z,2*y*z,Z/s.sqrt(3)]
gram = s.Matrix(5,5,lambda i,j: av(basis[i]*basis[j]))
assert gram == R(4,15)*s.eye(5)
rot = gram.inv()*s.Matrix(5,5,lambda i,j: av(-basis[i]*br(basis[j],z)))
assert rot.T == -rot
w = s.symbols("w")
assert rot.charpoly(w).as_expr() == s.expand(w*(w*w+1)*(w*w+4))
phi = s.symbols("phi", real=True)
bar = Q*s.cos(2*phi)+2*x*y*s.sin(2*phi)
assert s.expand(bar.diff(phi)+br(bar,z)) == 0
assert bar.subs(phi,phi+s.pi) == bar
assert s.integrate(bar,(phi,0,s.pi)) == 0 and s.trigsimp(av(bar**2)-av(Q**2)) == 0
print("PASS orthogonal phase evolution, frequencies 0, +/-1, +/-2, bar period and variance")
