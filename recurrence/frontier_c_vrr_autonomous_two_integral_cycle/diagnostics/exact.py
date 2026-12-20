"""Rational checks. An incorrect alternative must fail the same equality."""
import sys

if sys.argv[1:] not in ([],["--negative"]):
    raise SystemExit(2)
mutate = bool(sys.argv[1:])

from fractions import Fraction as Q
from math import factorial
from itertools import product

count = 0
def check(label, actual, expected, false_value):
    global count
    if actual != expected or false_value == expected:
        raise RuntimeError((label, actual, expected, false_value))
    print("PASS", label, "| rejected", false_value)
    count += 1

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def scale(c,v):
    return tuple(c*x for x in v)

def cross(a,b):
    return tuple(a[j]*b[k]-a[k]*b[j] for j,k in [(1,2),(2,0),(0,1)])

def had(a,b):
    return tuple(x*y for x,y in zip(a,b))

def quad(a,v):
    return dot(v,had(a,v))

def br(t,v,x):
    return dot(x,cross(scale(2,had(t,x)),scale(2,had(v,x))))

def adj(a):
    x,y,z=a
    return (y*z,x*z,x*y)

def pair(v):
    x,y,z=v
    return (x*y,y*z,z*x)

e=scale(Q(1,3),(1,2,2))
n=scale(Q(1,3),(2,1,-2))
w=cross(e,n)
a=(-4,1,3)
s2=dot(a,a)
c=Q(2,5)
Y=scale(5,n)
mom=cross(Y,e)
W=quad(a,e)
C=c*quad(a,Y)-quad(adj(a),e)
K=c*dot(Y,Y)+W
check("frame", (dot(n,e),dot(n,n),dot(e,e)), (0,1,1), (1,1,1))
de=scale(2*c,cross(Y,e))
dY=scale(-2,cross(e,had(a,e)))
d1=2*c*dot(had(a,Y),dY)
d2=2*dot(had(adj(a),e),de)
check("conserved C",d1+d2 if mutate else d1-d2,0,d1+d2)
check("conserved K",c*dot(Y,dY)+dot(had(a,e),de),0,c*dot(Y,dY))
z=Q(7)
def resol(x,y):
    return sum(p*q/(z-l) for p,q,l in zip(x,y,a))
lhs=resol(e,e)*(1+c*resol(mom,mom))-c*resol(e,mom)**2
den=(z-a[0])*(z-a[1])*(z-a[2])
check("separated numerator",lhs*den,z*z+K*z-C,z*z+K*z+C)
F=e[1]**2+c*(Y[2]**2/(a[1]-a[0])-Y[0]**2/(a[2]-a[1]))
check("middle pole",a[1]**2+K*a[1]-C,(a[1]-a[0])*(a[1]-a[2])*F,F)
# Compute the Laurent coefficient by squaring the formal series recursively.
# At order t^j after extracting sqrt(K)/z the coefficient is a polynomial
# with z exponents <= j. Input square = (1-d/z+t*z)/(1-S2/2/z²-det/z³).
def residue(d):
    R={}
    for i in range(3):
        for j in range(i,i-6,-1):
            target={(0,0):1,(0,-1):-d,(1,1):1}.get((i,j),0)
            def square(k):
                return sum(v*R.get((i-m,k-l),0) for (m,l),v in R.items())
            if (i,j)==(0,0):
                R[i,j]=Q(1)
                continue
            R[i,j]=(target-square(j)+Q(s2,2)*square(j+2)
                     +a[0]*a[1]*a[2]*square(j+3))/Q(2)
    return R[1,0],R[2,0]

r1,r2=residue(C/K)
check("residue order one",r1,C/K/4,C/K/2)
check("square of fast action",-2*r2-r1*r1,13*(C/K)**2/32+Q(s2,16),-2*r2)
# Circle moments in an arbitrary rational oriented plane.
def circle(i,j):
    if i%2 or j%2:
        return 0
    m,k=i//2,j//2
    return Q(factorial(i)*factorial(j),4**(m+k)*factorial(m)*factorial(k)*factorial(m+k))
terms=[(2,0,quad(a,n)),(1,1,2*dot(had(a,n),w)),(0,2,quad(a,w))]
avg=sum(circle(i,j)*v for i,j,v in terms)
avg2=sum(circle(i+k,j+l)*v*u for (i,j,v),(k,l,u) in product(terms,repeat=2))
check("conditional mean",avg,-W/2,W/2)
check("conditional fourth moment",avg2,(3*W**2+2*s2-4*dot(had(a,e),had(a,e)))/8,avg**2)
tail=(quad(adj(a),e)+W*avg)/2+13*avg2/32+Q(s2,16)
check("logarithmic density",256*tail,-25*W**2+76*quad(had(a,a),e)-22*s2,
      256*tail-13*8*avg2)
check("integrated mass", -25*Q(2,15)+76*Q(1,3)-22, 0, -25*Q(2,15)+76*Q(1,3))
# Fourth azimuthal Fourier projection on a great circle tests the top degree.
# Recover the fourth cosine coefficient from axis and diagonal values.
def trace_at(frac):
    x=frac*a[0]+(1-frac)*a[1]
    y=frac*a[0]**2+(1-frac)*a[1]**2
    return (76*y-25*x**2-22*s2)/Q(256)
check("sectoral coefficient", (trace_at(1)+trace_at(0)-2*trace_at(Q(1,2)))/4,
      -25*Q(1,256)*((a[0]-a[1])*Q(1,2))**2/2, -Q(1,4))
t=(1,-1,0)
v=(-1,-1,2)
det=dot((1,1,1),cross(t,v))
check("first diagonal bracket",br(t,v,e),4*det*e[0]*e[1]*e[2],-br(t,v,e))
grad=(e[1]*e[2],e[2]*e[0],e[0]*e[1])
check("second diagonal bracket",dot(e,cross(grad,scale(2,had(v,e)))),
      2*dot((v[0]-v[1],v[1]-v[2],v[2]-v[0]),pair(had(e,e))),0)
check("patch acceleration",4*det*dot(e,cross(grad,scale(Q(2,9),had(v,e)))),
      -16*e[2]**2*quad(t,e),-8*e[2]**2*quad(t,e))
check("quartic modulo quadratics",W**2-quad(had(a,a),e),
      -dot(tuple((a[i]-a[j])**2 for i,j in [(0,1),(1,2),(2,0)]),pair(had(e,e))),W**2)
X,Z=Q(2,3),Q(7,5)
check("separable completion",(X+Z)*((X-Z)**2+X*Z),X**3+Z**3,(X+Z)*(X-Z)**2)
check("degree four Funk factor",Q(3,8),(35*0**4-30*0**2+3)/Q(8),Q(9,64))
# A separate skew Newton pairing for a non-diagonal finite Gram matrix.
M=((3,1),(1,4))
u=(Q(1,2),Q(1,7))
v=(Q(2,3),-1)
def G(x):
    return tuple(-dot(row,x) for row in M)
d=tuple(y-x for x,y in zip(u,v))
av=tuple((x+y)/2 for x,y in zip(u,v))
work=dot(av,G(d))
check("cycle endpoint sign",work,(dot(v,G(v))-dot(u,G(u)))/2,-work)
print("PASS exact |",count,"rational comparisons and",count,"failing controls")
