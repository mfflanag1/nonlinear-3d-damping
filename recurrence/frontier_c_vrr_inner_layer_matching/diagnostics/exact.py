"""Algebraic cross-checks. All expectations use Haar rotations via S^3."""
from fractions import Fraction as F
from math import prod

checked = 0

def pair(name, actual, expected, corrupt):
    global checked
    if actual != expected or actual == corrupt:
        raise ArithmeticError((name, actual, expected, corrupt))
    print(f"{name}: {actual}   rejected {corrupt}")
    checked += 1


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))

def mv(a,v):
    return tuple(dot(row,v) for row in a)

def mul(c,v):
    return tuple(c*x for x in v)

def adj(a):
    return tuple(cross(a[i-2],a[i-1]) for i in range(3))

a=((2,-1,3),(-1,-5,2),(3,2,3))
e=mul(F(1,7),(2,-3,6))
y=cross(e,(1,4,3))
alpha=F(11,7)
de=mul(alpha,cross(y,e))
dy=mul(-2,cross(e,mv(a,e)))
dpot=2*dot(de,mv(a,e))
dkin=alpha*dot(y,dy)
pair("frozen energy derivative",dkin+dpot,0,dkin-dpot)
dspin=2*dot(dy,mv(a,y))
dcof=4*dot(de,mv(adj(a),e))/alpha
pair("second integral derivative",dspin-dcof,0,dspin+dcof)
pair("incidence derivative",dot(dy,e)+dot(y,de),0,dot(de,de))
w=dot(e,mv(a,e))
c=dot(e,mv(adj(a),e))
z=dot(y,mv(a,y))/dot(y,y)
k=alpha*dot(y,y)/2+w
d=alpha*(dot(y,mv(a,y))-2*c/alpha)/(2*k)
pair("overlap tail",k*(z-d),c+z*w,c-z*w)

# Polynomial coordinates of two columns of a quaternion rotation.
# This avoids the paper's conditional averages on perpendicular circles.
class Poly(dict):
    def __add__(self,b):
        out=Poly(self)
        for i,c in poly(b).items():
            out[i]=out.get(i,0)+c
            if not out[i]:
                del out[i]
        return out
    __radd__=__add__
    def __neg__(self):
        return self*(-1)
    def __sub__(self,b):
        return self+(-b)
    def __rsub__(self,b):
        return (-self)+b
    def __mul__(self,b):
        out=Poly()
        for (i,j,k,l),v in self.items():
            for (x,y,z,w),u in poly(b).items():
                key=(i+x,j+y,k+z,l+w)
                out[key]=out.get(key,0)+v*u
        return Poly((i,v) for i,v in out.items() if v)
    __rmul__=__mul__

def poly(b):
    return b if isinstance(b,Poly) else Poly({(0,0,0,0):b})

def mean(p):
    total=F()
    for index,c in p.items():
        if any(i%2 for i in index):
            continue
        total+=c*F(prod(prod(range(1,i,2)) for i in index),
                   prod(range(4,4+sum(index),2)))
    return total

u,x,y,z=[Poly({tuple(int(i==j) for i in range(4)):1}) for j in range(4)]
e=(u*u+x*x-y*y-z*z,2*(x*y+u*z),2*(x*z-u*y))
n=(2*(x*y-u*z),u*u-x*x+y*y-z*z,2*(y*z+u*x))
a=(4,-7,3)
da=(2,1,-3)
def quad(d,v):
    return sum(j*(r*r) for j,r in zip(d,v))
W=quad(a,e)
W1=quad(da,e)
N=quad(a,n)
N1=quad(da,n)
C=quad(tuple(a[i-1]*a[i-2] for i in range(3)),e)
C1=quad(tuple(a[i-1]*da[i-2]+da[i-1]*a[i-2] for i in range(3)),e)
Q=C+N*W
Q1=C1+N1*W+N*W1
s2,d2,d3=dot(a,a),2*dot(a,da),3*dot(tuple(i*i for i in a),da)
pair("S3-frame incidence",mean(dot(n,e)*dot(n,e)),0,F(1,3))
pair("tail mass",mean(Q)/2,-F(7*s2,60),-F(s2,12))
pair("current constant",mean((-N-2*W)*W1)/2,-F(d2,20),F(d2,20))
pair("current inverse energy",mean(Q*W1)/2,F(d3,63),F(d3,21))
first=mean(N*Q1+Q*(N1+2*W1))/2
pair("second test 1/k",first,-F(13*d3,630),-F(11*d3,210))
second=-mean(N*(30*Q+7*s2)*W1+Q*(30*Q1+7*d2))/60
pair("second test 1/k^2",second,-F(89*s2*d2,6300),-F(89*s2*d2,12600))
# Integrate the planar disk after the rotation projection.
kc,b=F(11,3),F(7,4)
factor=mean((1-e[2]*e[2])*(kc-b*e[0]*e[0])*(kc-b*e[0]*e[0]))/(2*alpha**2)
pred=(2*kc**2/3-8*kc*b/15+6*b**2/35)/(2*alpha**2)
pair("tagged axial disk moment",factor,pred,pred*2)
for tilt in [0,1,2]:
    # Initial and final decorrelated opposite components with the same variance.
    # Piecewise-linear primitive loss 1/2 E[(Z1-Z0)^2] plus the tilt covariance.
    work=(factor+factor)/2+tilt*(0-factor)
    pair(f"prepared work tilt {tilt}",work,(1-tilt)*pred,(2-tilt)*pred)
# Small-amplitude polar oscillator. D = alpha*a*beta_dot*q*p_theta/(2*omega_c^2).
q,pt,adot,wc=F(2,9),F(-3,8),F(7,6),F(8,5)
j=(alpha*pt**2+wc**2*q**2/alpha)/(2*wc)
c=alpha*adot/(2*wc**2)
advective=c*(alpha*pt**2-wc**2*q**2/alpha)
pair("polar derivative",advective,-adot*(q**2-alpha*j/wc),-adot*q**2)
# For unit circular coordinates C,S, average C^2 S^2 = 1/8.
pair("polar primitive variance",4*c*c*j*j/F(8),alpha**2*adot**2*j*j/(8*wc**4),c*c*j*j)
# Test the separated rational resolvent directly with a tangent momentum.
basis=(F(-3),F(1),F(2))
pos=mul(F(1,7),(2,-3,6))
ang=cross(pos,(5,11,-4))
mom=cross(ang,pos)
av=F(9,11)
energy=av*dot(mom,mom)+quad(basis,pos)
const=av*quad(basis,ang)-quad(tuple(basis[i-2]*basis[i-1] for i in range(3)),pos)
def resolvent(x,y,z):
    return sum(a*b/(z-j) for a,b,j in zip(x,y,basis))
def characteristic(z):
    return (resolvent(pos,pos,z)*(1+av*resolvent(mom,mom,z))
            -av*resolvent(pos,mom,z)**2)*prod(z-j for j in basis)
for val in (F(2,3),F(5,2),F(-8)):
    pair("separation at "+str(val),characteristic(val),
         val**2+energy*val-const,val**2+energy*val+const)
# Check the two independent projected moments to first order in inverse energy.
# In fixed angular coordinates d=N-Q/K. The order 1/K addition is P(N).
P=(F(13,32)*N*N+F(s2,16))
P1=(F(13,16)*N*N1+F(d2,16))
pair("action correction cancels mass defect",mean(Q1+2*P1),0,mean(Q1))
pair("action correction cancels second test",first+mean(N*P1),0,first)
pair("nonzero action directional slope",mean(P*W1),-F(13*d3,2520),0)
# Moment of the zonal quadrupole and the variance loop at a radial mean.
zonal=e[2]*e[2]-F(1,3)
pair("moving-window angular moment",mean(zonal*zonal*zonal),F(16,945),F(2,15))
rad1=(1,0,2)
rad2=(1,1,-2)
bias=F(5,4)
# Coefficient of -sin(t) times the radial variance, integrated in units of pi.
loop=-2*bias*(dot(rad2,rad2)/F(3)-(sum(rad2)/F(3))**2)
pair("radial variance loop",loop,-4*bias,4*bias)
print(f"PASS exact | {checked} rational comparisons, {checked} failing controls")
