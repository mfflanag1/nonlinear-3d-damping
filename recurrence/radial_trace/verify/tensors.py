"""Cartesian verification of the pressure, third moment and step invariant."""
import sympy as s

X=s.symbols('x:3',real=True)
r=s.sqrt(sum(t*t for t in X))
n=[t/r for t in X]
H,A,C=(s.Function(f)(r) for f in ('H','A','C'))
R=s.symbols('R',positive=True)
def dr(f):
    return f.subs(r,R).diff(R).subs(R,r)
def delta(i,j):
    return int(i==j)
def div2(i,c):
    def S(j):
        return H*delta(i,j)+c*r*dr(H)*(delta(i,j)-n[i]*n[j])
    return s.simplify(sum(S(j).diff(X[j]) for j in range(3)))
for i in range(3):
    assert div2(i,s.Rational(1,2))==0
    assert div2(i,1)!=0
def T(i,j,k):
    return A*n[i]*n[j]*n[k]+C*(n[i]*delta(j,k)+n[j]*delta(i,k)+n[k]*delta(i,j))
for i in range(3):
    for j in range(i,3):
        direct=sum(T(i,j,k).diff(X[k]) for k in range(3))
        tangent=dr(C)+4*C/r
        trace=dr(A)+5*dr(C)+2*(A+5*C)/r
        formula=tangent*delta(i,j)+(trace-3*tangent)*n[i]*n[j]
        assert s.simplify(direct-formula)==0
assert s.simplify(sum(T(i,i,0) for i in range(3))-(A+5*C)*n[0])==0
B=R**4*(2-R)**5*(R-1)**5
integral=lambda f:s.integrate(f,(R,1,2))
assert integral(R**4*(B+R*B.diff(R)/2))/integral(R**4*B)==-s.Rational(3,2)
assert integral(R**2*(3*B+R*B.diff(R)))==0
print("three pressure rows, six symmetric divergence entries, trace, fourth moment and half-factor control OK")
p,q,h,a,b=s.symbols('P Q h lambda kappa')
def form(p,q,sign):
    return b*q*q+a*p*p+sign*h*a*b*p*q
pn=p-h*b*q
qn=q+h*a*pn
def defect(sign):
    return s.expand(form(pn,qn,sign)-form(p,q,sign))
assert defect(-1)==0 and defect(1)!=0 and defect(0)!=0
print("PASS exact Cartesian closure and discrete clock invariant with sign and omission controls")
