"""Exact checks on the long-time derivative, central passage, and time powers."""
from fractions import Fraction as F

def need(value):
    if not value:
        raise ArithmeticError("passage comparison")

# A flow with frequency Omega=1+e+2l. If theta advances by the
# variable delay, the mixed derivative of cos(theta) at a full return
# carries the square of the number of revolutions only in phase shear.
# Represent cos near theta=0 by 1-theta^2/2. Compute by polarization.
for ages in (1,8,64,512):
    def second(v):
        angle,e,ell=v
        return -(angle+ages*(e+2*ell))**2
    def mixed(u,v):
        return F(second([x+y for x,y in zip(u,v)])-second(u)-second(v),2)
    y=(0,3,2)
    tangent=(2,0,0)
    other=(2,0,1)
    need(mixed(y,tangent)==-14*ages)
    need(mixed(y,other)==-14*ages*(ages+1))
    need(mixed(y,tangent)!=mixed(y,other))
print("PASS four return-time Hessians REJECT varying angular momentum on the tangent")

# A straight transverse passage r=R |t| on [-1,1]. The continuous
# integral of 1/max(r,R*2^-n) pays 2 log 2 per annulus
# in units of 1/R. Integrate a rational lower/upper step function.
for n in (1,4,8,16,32):
    annuli=[(F(1,2**j),F(1,2**(j-1))) for j in range(1,n+1)]
    low=2+2*sum((b-a)/b for a,b in annuli)
    high=2+2*sum((b-a)/a for a,b in annuli)
    need(low==2+n and high==2+2*n)
    need(low>2)
print("PASS five dyadic passages REJECT a constant central-passage bound")

# Compare the Cauchy--Schwarz cost for two nested times with exact
# monomial forcing B'=t^i, A'=t^j. Only dimensionless powers are used.
for i in range(5):
    for j in range(5):
        lhs=F(1,(i+1)*(i+j+2))**2
        cost=F(1,(2*i+1)*(2*j+1))
        need(lhs<=cost)
need(2*F(1,2)+1+F(1,2)==F(5,2))
need(F(1,2)+2==F(5,2) and 2+1>F(5,2))
print("PASS 25 ordered time integrals REJECT using the crude density for the same exponent")
