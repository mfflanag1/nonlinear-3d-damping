"""Exact powers in the two scales, speed bin, momentum bin and time weight."""
from fractions import Fraction as F
from itertools import product

# Monomials are represented by exponents in d,A,B,s,g. Unit factors omitted.
class M(tuple):
    def __new__(cls,*xyz): return super().__new__(cls,map(F,xyz))
    def __mul__(self,t): return M(*(a+b for a,b in zip(self,t)))
    def __truediv__(self,t): return M(*(a-b for a,b in zip(self,t)))
    def __pow__(self,r): return M(*(a*r for a in self))
d,A,B,s,g=[M(*(i==j for i in range(5))) for j in range(5)]
half=F(1,2)
v=s/d
Fv=d**F(5,2)*s**half*g
delta=d*B/A
D0=d/A
scaled=A**F(-5,2)*Fv
U0=A**(-1)*delta**(-half)*scaled
U1=A**(-1)*delta**(-1)*scaled
large=v**half*U1*U0**half
mid=v**F(1,4)*U1*(delta**(-1)*scaled)**half
terminal=delta**F(1,4)*v**half*scaled
assert large==M(2,-4,F(-5,4),F(5,4),F(3,2))
assert mid==M(2,F(-13,4),F(-3,2),1,F(3,2))
assert (large/U0)**2==M(0,-2,F(-3,2),F(3,2),1)
assert mid/U0==M(0,F(-1,4),-1,half,half)
assert terminal/U0==delta**F(1,4)*(s*A*B)**half
# Test the sharpest exponents over the whole rectangle excluding the separately
# charged M^C losses. The terminal series uses a first moment.
for a,b in product([F(0),F(9,50)],[F(0),F(27,100)]):
    gap=1+b-a
    assert gap/16>F(1,25)
    assert terminal[0]+a*terminal[1]+b*terminal[2]>=2+F(1,6)-F(5,2)*a
    print("bin",a,b,"middle gain",gap/16,"terminal over d^2 A^-5/2",gap/4)
assert A**2*B**2*v*U0/D0==s**F(3,2)*B**F(3,2)*g
for term in (large,large*(large/U0),large*(mid/U0)**half,
             mid*d**F(1,25),d**F(2*6+1,6)*s*A**F(-5,2)*g):
    row=A**2*B**2*(v*term/D0)**half
    assert row[1]>=0 and row[2]>=0 and row[4]<=1
    assert row[3]>=F(9,8) or (row[3]>=1 and row[0]>=F(1,50))
    print("field row d A B s g",*row)
# Verify that the inequalities for choosing exponents are compatible, even for
# deliberately large illustrative losses. These are not estimates of constants.
for rho,C in [(F(1,101),16),(F(1,400),1000),(F(1,2000),10**5)]:
    eps=rho/100
    p=eps/(4*C)
    nu=p/4
    gam=nu/(100*C)
    beta=p/(32*rho)
    K=F(-3,4)
    eta=F(1,32)
    low=1-2*eta+K+half-K/2
    derivative=F(3,2)+K/2
    tail=-F(3,2)*K
    assert low==F(17,16) and derivative==tail==F(9,8)
    assert F(3,2)-F(9,25)-F(5,2)*rho>half+F(1,25)
    assert F(27,50)-half-rho/2>F(1,50)
    assert rho*(1-beta)>nu and beta<eta
    per=min(rho/4,p/2,F(1,25))-C*gam
    proj=min(rho*(min(low,derivative,tail)-1),F(1,50),F(1,25)-rho)-C*(p+gam)
    out=min((p-nu)/2,nu/4,F(1,250))-C*gam
    remaining=min(min(per,proj)-4*beta*rho,out,gam)
    assert remaining>0 and C*(p+gam)<eps
    wrong=half+half-1
    wrong_group=(p-rho)/2
    assert wrong==0 and wrong_group<0
    print("rho",rho,"trial loss",C,"positive residual",remaining,
          "quadratic shortcut",wrong,"no grouping",wrong_group)
# Full z range: B can now grow to M/A. Charge powers of M separately.
# The factor A^2 in front of the angle change is the small bin twist.
first=A**2*B/d*A**2*v*U0
direct=A**2*B/d*v**half*scaled
assert first==M(0,1,half,F(3,2),1)
assert direct==M(1,-half,1,1,1)
assert (1-2*F(9,50))/16==F(1,25)
for term in (large,large*(large/U0),large*(mid/U0)**half,
             mid*d**F(1,25),d**F(9,4)*s*A**(-3)*g):
    row=A**4*B**2/d*A**2*v*term
    assert row[1]>=row[2]>=0 and row[4]<=2
    assert row[3]>=F(9,4) or (row[3]>=2 and row[0]>=F(1,25))
    print("observable row d A B s g",*row)
# Normalize by K^(-1/2) before budgeting angular derivatives.
worst=min(first[3]-eta-F(3,8),F(9,8)-eta/2)
assert worst-1==F(3,32)
missing_weight=first[3]-eta-F(3,4)-1
full_drift=first[3]-1-1
assert missing_weight<0 and full_drift<0
print("sector mean surplus",worst-1,"unweighted",missing_weight,"full transverse width",full_drift)
print("PASS path, field, delayed source and observable powers, with four failed shortcuts")
