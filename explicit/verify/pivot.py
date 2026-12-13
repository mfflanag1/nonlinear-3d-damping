"""Separate truncated series computation and exact eliminations."""
import sympy as s
a,l,z,g,m,n,o=s.symbols('alpha lambda z gamma m n o')
def mul(x,y):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(5)]
def power(x,u):
    # X times derivative of X^u equals u X^u times derivative of X.
    v=[s.Integer(1)]
    for i in range(1,5):
        v.append(s.expand(sum((j*(u+1)-i)*x[j]*v[i-j] for j in range(1,i+1))/i))
    return v
zero=s.Integer(0)
x=[s.Integer(1)]+[zero]*4
for i in range(1,5):
    x[i]=s.expand(-l*sum([1,m,n,o][j-1]*power(x,1+j*a)[i-j] for j in range(1,i+1)))
dx=[(1+i*a)*x[i] for i in range(5)]
def coeff(t,i):
    return (-1)**i*s.prod(t+i*a+h for h in range(1,i+1))/s.factorial(i)
for i,w in enumerate(mul(dx,power(x,g))):
    assert s.simplify(s.expand(w).coeff(l,i)-coeff(g,i))==0
    assert s.degree(w,l)==i
for i in range(2,5):
    assert s.simplify(s.expand(dx[i]).coeff(l,i)/(-1-a)-coeff(0,i)/(-1-a))==0
print("PASS direct inversion through degree four including independent higher stellar coefficients")
r,A,B,C,P1,P2,P3=s.symbols('r A B C P1 P2 P3')
seq=power([1,-A,B,C,0],r)
rhs=power([1,-A,B,C,0],r+2)
det=s.det(s.Matrix([[1,0,1],[seq[2],1,P2],[seq[3],rhs[1],P3]]))
assert s.expand(det-(P3+(r+2)*A*P2-3*r*A*B-r*C-r*(r-1)*(r+4)*A**3/3))==0
assert s.expand(det-(P3+(r+2)*A*P2-3*r*A*B-r*C-r*(r-1)*(r+2)*A**3/3))!=0
H1,H2,H3,T1,T2,T3=s.symbols('H1 H2 H3 T1 T2 T3')
J=s.expand(det.subs({P3:-H3*T3*g**3/6,P2:H2*T2*g**2/2}))
K=2*(1-1/r)*(1+4/r)+(18*B/A**2+6*C/A**3)/r**2
target=H3*T3-3*(1+2/r)*H1*H2*T1*T2+H1**3*T1**3*K
assert s.simplify((-6*J/g**3-target).subs(g,r*A/(H1*T1)))==0
print("PASS row determinant, wrong cubic control, and normalized trigonometric comparison")
