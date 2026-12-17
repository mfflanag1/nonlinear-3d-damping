"""Exact checks for angular reduction and vacuum commutations in QUADRATIC.md."""
import sympy as s
x,y,z,a,b,c,p,q=s.symbols("x y z a b c p q")
r=s.Matrix([x,y,z])
v=s.Matrix(s.symbols("v:3"))
X=s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
u=s.Matrix([x*p,y*p,q])
h=z*p-q
G=a*p-c*z*h
A=s.diag(1,-1,0)
assert (a*A*u+c*X.T*A*X*u-s.Matrix([x*G,-y*G,c*(x*x-y*y)*h])).expand().is_zero_matrix
A=s.Matrix([[0,0,1],[0,0,0],[1,0,0]])
ex=s.eye(3)[:,0]
L=2*x*s.eye(3)-ex*r.T-r*ex.T
G=(a-b*z)*q
B=c*h-b*p
J=(a-b*z)*p+2*b*q
assert (a*A*u+c*X.T*A*X*u+b*L*u-s.Matrix([G+y*y*B,-x*y*B,x*J])).expand().is_zero_matrix
print("PASS azimuthal types one and two")
C=s.Matrix(3,3,s.symbols('c:9'))
K=X.T*(C+C.T)*X+L
assert s.expand(s.Matrix([v.dot(K*v)]).jacobian(r).dot(v))==0
# The surviving second derivative of K against a third derivative tensor.
assert ((K*v).jacobian(r)*v).jacobian(r).__mul__(v).expand().is_zero_matrix
bad=x*x*s.eye(3)
assert not ((bad*v).jacobian(r)*v).jacobian(r).__mul__(v).expand().is_zero_matrix
print("PASS biharmonic contraction with non-Killing control")
R=s.symbols('R')
A=s.diag(a,a,c)
e=s.eye(3)[:,1]
phi=e.dot((X.T*A*X)*e).subs({x:R,y:0})
assert s.expand(phi-a*z*z-c*R*R)==0
print("PASS angular eigenvalue")
