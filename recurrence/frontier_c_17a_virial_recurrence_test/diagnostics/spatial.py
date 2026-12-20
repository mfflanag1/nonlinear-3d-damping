"""Exact independent cell calculation via a signed Newton field."""
from fractions import Fraction as F

def integral(coeff, lo, hi):
    return sum(c * (hi**i - lo**i)/i for i,c in enumerate(coeff, 1))

def mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out

def need(value):
    if not value:
        raise ArithmeticError("local moment control")

# On [0,1], enclosed signed mass r^3(1-r^2), zero outside.
field = [0,1,0,-1]
source = mul(field, [0,0,3,0,-5])
z2 = [0,0]+mul(field,field)
total = F(0)
for i in range(8):
    x,y = F(i,8),F(i+1,8)
    # a = r - r^2/y on the cell, and (1/x - 1/y)r^2 to its left.
    inside = integral(mul([0,1,-1/y], source),x,y)
    left = (1/x - 1/y)*integral([0,0]+source,0,x) if x else F(0)
    expected = integral(z2,x,y)/2
    need(inside + left == expected > 0)
    if x:
        need(inside != expected)
    total += expected
need(total == F(4,315))
print("PASS eight spatial moments, sum",total,"REJECT omitting the inner primitive")
# Moving test W=(1,t), coordinate C=(t^3,t^2). Compare increments
# with a direct integral of dC against W and test translation invariance.
for a in [F(0), F(7,5), F(5)]:
    b=a+F(1,8)
    endpoint=(b**3-a**3)+b*(b*b-a*a)
    corr=integral([-a*a,0,1],a,b)
    need(endpoint-corr == 5*(b**3-a**3)/3 != endpoint)
print("PASS moving-test integration by parts REJECT endpoint alone")
# Losing sign at two endpoints is harmless only on an intervening continuous path.
v=[F(1),F(1,2),F(0),F(-1,2),F(-1)]
need(max(v)-min(v)==2*(max(map(abs,v))-min(map(abs,v))))
need(abs(v[0])==abs(v[-1]) and v[0]!=v[-1])
print("PASS factor two attained on a segment REJECT disconnected signed endpoints")

# For linear segments the integral of |v v'| is an endpoint expression
# after splitting at zero. Check the optimal coefficient on a signed mesh.
sharp=False
for i in range(-12,13):
    for j in range(-12,13):
        a,b=F(i,5),F(j,5)
        area=(abs(b*b-a*a) if a*b>=0 else a*a+b*b)/2
        need((a-b)**2<=4*area)
        sharp |= (a-b)**2>3*area
need(sharp)
# The monotone model P=-t^-3, G=t^-2 attains the 1/age length scale.
for t in [1,2,7,18,81]:
    start,end=F(t),F(2*t)
    change=1/start**3-1/end**3
    squared=F(1,3)*(1/start**3-1/end**3)
    length=1/start-1/end
    need(change==3*squared and length*start==F(1,2))
    need(length!=squared)
print("PASS 625 signed segments and five length scales REJECT factor three and squared integrand")
