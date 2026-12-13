"""Compute inverse-turn jets by formal substitution in a bookkeeping variable."""
import sympy as S
z,l,m,J,A=S.symbols('z l m J A')
# lambda, mu are the nonlinear turn coefficients.
def power(v,k):return S.expand(1+k*(v-1)+k*(k-1)*(v-1)**2/2).series(z,0,3).removeO().expand()
def cut(v):return v.expand().series(z,0,3).removeO().expand()
v=S.Integer(1)
for _ in range(2):
    v=1-cut(l*z*power(v,A+1)+m*z*z*power(v,2*A+1))
assert cut(v+l*z*power(v,A+1)+m*z*z*power(v,2*A+1))==1
jac=cut(v+A*z*v.diff(z))
print('X/x',v)
print('inverse slope',jac)
a,b,d=S.symbols('a b d')
f=cut(jac*(a*power(v,J)+b*z*power(v,J+A)+d*z*z))
B1,B2=f.coeff(z),f.coeff(z,2)
assert S.expand(B1-b+(J+A+1)*l*a)==0
assert S.expand(B2-d+(J+2*A+1)*l*b-a*(J+2*A+1)*((J+2*A+2)*l*l/2-m))==0
diff=S.factor(B2.coeff(l,2).coeff(a)+(2*A+1)*B1.coeff(l).coeff(a))
print('unweighted gap',diff)
assert S.expand(diff-J*(J+1)/2)==0
# The harmonic test is accounted for, not excluded.
# dP/ds has weighted coefficients -(alpha+1)c1 and -(2alpha+1)c2.
D=S.symbols('D')
sub={a:0,b:-(1+A)*D*l,d:-(1+2*A)*D*m,J:0}
rat=jac.coeff(z,2)/jac.coeff(z)
assert S.simplify((B2-B1*rat).subs(sub))==0
# Pole test using rational arithmetic for the first 200 positive indices.
for r in range(2,202):
    at=S.Rational(1 if r%2 else 2,2*(r+1))
    arg=r*at+S.Rational(r-1,2)
    assert (arg+at)%1==S.Rational(1,2)
    assert all((2*t).is_integer is False for t in (arg,at,2*at))
print("PASS composition, polynomial gap, surviving test and pole witnesses.")
