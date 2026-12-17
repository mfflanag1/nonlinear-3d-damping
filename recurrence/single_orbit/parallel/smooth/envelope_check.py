"""Exact algebra checks for the extra ellipsoid modes."""
import sympy as s
x=s.Matrix(s.symbols("x:3"))
v=s.Matrix(s.symbols("v:3"))
b=s.Matrix(s.symbols("b:3"))
z=x.dot(b)
r2=x.dot(x)
h=x.dot(v)
u=v.dot(v)
C=s.Matrix(3,3,s.symbols("c:9"))
C=C+C.T
H=s.Matrix(3,3,s.symbols("h:9"))
H=H+H.T
def L(q):
    return s.Matrix([q]).jacobian(x).dot(v)
def curl(Y):
    J=Y.jacobian(x)
    return s.Matrix([J[2,1]-J[1,2],J[0,2]-J[2,0],J[1,0]-J[0,1]])
def zero(y):
    assert all(s.expand(i)==0 for i in y)
X=s.Matrix([[0,-x[2],x[1]],[x[2],0,-x[0]],[-x[1],x[0],0]])
K=2*z*s.eye(3)-x*b.T-b*x.T
g=s.Matrix(s.symbols('g:3'))
zero(curl(K*g)-3*b.cross(g))
zero(curl(K*H*x+X.T*C*X*g)-4*b.cross(H*x)-x.cross(H*b)-3*C*x.cross(g))
print('PASS central curvature and linear curl')
D=2*r2*z*h-r2**2*b.dot(v)
assert s.expand(L(L(D))-12*z*h*u)==0
assert s.expand(2*L(L(D))+L(-8*r2*z)*u)!=0
A=r2*v-2*h*x
P=A.dot(H*A)-r2*x.dot(H*x)*u
assert s.expand(L(P)-6*(h*x.dot(H*x)-r2*v.dot(H*x))*u)==0
print('PASS relative quartic obstruction and degree-four gauge')
for exps in ((0,2,-1,-3),(0,1,-2,-4),(1,0,3),(1,2,-3),
             (-3,0,2),(0,2,4),(-2,1,3)):
    m=s.Matrix([[s.ff(e,i) for e in exps] for i in range(len(exps))])
    assert m.det()!=0
    assert m[:-1,:].nullspace()
    print('jet',exps,'det',m.det())
r=s.symbols('r')
A,B,a,b,Q=s.symbols('A B A2 B2 Q')
Y=A*r**-2-5*B+(12*B+a)*r+b*r**3
def atone(p): return [s.diff(p,r,i).subs(r,1) for i in range(3)]
assert s.solve(atone(Y),(A,a,b),dict=True)==[{A:B,a:-7*B,b:-B}]
assert s.solve(atone(Y.subs(b,0)+Q*r**-4),(A,a,Q),dict=True)==[{A:10*B/3,a:-28*B/3,Q:-B}]
print('PASS radial identities for polar degrees zero and two')
