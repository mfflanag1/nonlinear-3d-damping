"""Algebra and scaling checks for fast-transit arguments. No proof by numerics."""
from fractions import Fraction as F
from itertools import permutations, product
from math import sqrt
import os

if os.getpriority(os.PRIO_PROCESS, 0)<10:
    raise RuntimeError("run with nice -n 10")

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return tuple(a[j]*b[k]-a[k]*b[j] for j,k in [(1,2),(2,0),(0,1)])

def det(a,b,c):
    return dot(a,cross(b,c))

def norm(a):
    return sqrt(dot(a,a))

unit=[(1,0,0),(0,1,0),(0,0,1)]
axes=[cross(x,y) for x,y in permutations(unit,2)]
for x,y in product(unit,repeat=2):
    assert sum(dot(x,k)*dot(y,k) for k in axes)==2*dot(x,y)
print("Orthogonal-pair second moments agree with Id/3.")

# With u'(z)=(1-z)^m, the Abel transform at 1-d is d^(m+1/2) B(1/2,m+1).
# The remainder kernel z-b shifts the beta parameter and adds one power.
def beta_half(m):
    ans=F(2)
    for j in range(1,m+1):
        ans*=F(2*j,2*j+1)
    return ans

def polyintegral(m,p):
    from math import comb
    return sum(F((-1)**i*comb(m,i)*2,2*i+1+2*p) for i in range(m+1))

for m in range(17):
    assert beta_half(m)==polyintegral(m,0)
    assert beta_half(m)/(2*m+3)==polyintegral(m,1)
# A sign-changing input can cancel the diagonal Abel term at one b.
assert beta_half(1)-F(5,4)*beta_half(2)==0
assert polyintegral(1,1)-F(5,4)*polyintegral(2,1)!=0
print("Abel kernel powers 0..16 pass, including the extra depth factor.")
print("Sign-changing control cancels the leading term at one isolated depth.")

for j in range(1,9):
    r=10.0**(-j)
    u=1.7
    v=(u,0.,0.)
    def position(q):
        return (sqrt(r*r-(q/u)**2),0.,q/u)
    q=u*r/4
    h=u*r*1.e-5
    x=position(q)
    assert abs(norm(x)/r-1)<1.e-12
    assert abs(cross(x,v)[1]/q-1)<1.e-12
    dx=tuple((a-b)/(2*h) for a,b in zip(position(q+h),position(q-h)))
    assert abs(norm(dx)-4/(sqrt(15)*u))<1.e-9
    assert abs(norm(cross(x,unit[1]))/r-1)<1.e-12
print("Fixed-velocity derivative cost stays 4/(sqrt(15)*speed) down to R=1e-8.")
print("At fixed position the inverse tangential velocity derivative costs 1/R.")

for mu in (F(3,5),F(5,13),F(0)):
    w={F(3,5):F(4,5),F(5,13):F(12,13),F(0):F(1)}[mu]
    normals=[(-mu,w,0),(-mu,0,w),(-mu,-w,0)]
    for m in normals:
        assert dot(m,m)==1
        assert dot(m,unit[0])+mu==0
    assert bool(det(*normals))==bool(mu)
print("Stationary off-center radial tangencies span in positive width only.")
for a,b in [(5,5),(5,4),(5,0)]:
    # C=(a cos(t),b sin(t),0), angular slope fixed by contact velocity at t=0
    omega=(0,0,F(b,a))
    assert cross(omega,(a,0,0))==(0,b,0)
    assert bool(-a-cross(omega,(0,b,0))[0])==(a!=b)
print("A single normal variation misses an ellipse, adding time excludes it.")

def transferred(h,k):
    return sum(dot(row,cross(e,k)) for e,row in zip(unit,h))
H=[(3,2,7),(2,9,5),(7,5,4)]
for k in axes:
    assert transferred(H,k)==0
skew=[(0,1,0),(-1,0,0),(0,0,0)]
assert transferred(skew,unit[2])!=0
for triple in [(unit[0],unit[1],unit[2]),((1,2,3),(2,4,7),(0,1,0)),
               ((1,2,3),(2,4,6),(4,-1,0))]:
    a,b,c=triple
    assert det(cross(a,b),cross(b,c),cross(c,a))==det(a,b,c)**2
print("Spherical averaging cancels symmetric Hessians, fails for skew control.")
print("Three successive cross products have squared triple determinant.")

# Exact paired-graze variations, including a line and a circle.
p=F(1)
for a,d,omega,G0 in product([F(1,99),F(1,10001)],[F(1,50),F(1,1000)],
                            [F(1),F(2)],[F(-1,20),F(0),F(1,20)]):
    for q0 in (F(0),omega*d/2,omega*d):
        j=q0*q0+a*omega*omega*d
        S=p*p-a*G0
        def curvature(q):
            den=S-2*p*q+j
            T=(p*q-j)/den
            B=(S*j-p*p*q*q)/(a*den)
            assert B>0
            assert a*B==S*T*T-2*p*q*T*(T+1)+j*(T+1)**2
            return B
        q=-q0
        B=curvature(q)
        assert all(curvature(q0*l/4)>=B for l in range(-4,5))
        den=S-2*p*q+j
        T=(p*q-j)/den
        H=(G0*q-p*omega*omega*d)/den
        assert H<0 and abs(T)<=2*abs(H)
        assert a*H==p*T-q*(1+T)
        assert (p-q)*H-G0*T+omega*omega*d*(1+T)==0
        assert p*H-G0*T==-B
print("Paired-graze curvature, minimizing orientation, and normal variation pass.")
