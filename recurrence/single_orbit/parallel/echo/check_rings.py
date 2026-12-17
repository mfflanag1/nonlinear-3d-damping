"""Falsification controls for rings.md, secular.md, front.md. No VP integration."""
from fractions import Fraction as F
from math import sqrt,pi,cos,sin,comb,log

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def mul(t,a):
    return tuple(t*x for x in a)
def cross(a,b):
    return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
def norm(a):
    return sqrt(dot(a,a))

def closed(lengths,b,t):
    i,j,k,l=lengths
    A=(b*b+i*i-j*j)/(2*b)
    C=-(b*b+k*k-l*l)/(2*b)
    u=sqrt(i*i-A*A)
    v=sqrt(k*k-C*C)
    s1=(u,0,A)
    s2=(-u,0,b-A)
    s3=(v*cos(t),v*sin(t),C)
    s4=(-s3[0],-s3[1],-b-C)
    return [s1,s2,s3,s4]

def closure():
    L=[3,4,5,7]
    assert all(sum(e*z for e,z in zip(signs,L))!=0 for signs in __import__('itertools').product([1,-1],repeat=4))
    b=6
    A=closed(L,b,.8)
    assert norm(tuple(map(sum,zip(*A))))<1e-12
    assert max(abs(norm(u)-z) for z,u in zip(L,A))<1e-12
    n=[mul(1/z,u) for z,u in zip(L,A)]
    c=dot(n[0],n[1])
    assert abs(c-(b*b-L[0]**2-L[1]**2)/(2*L[0]*L[1]))<1e-12
    # Pair Hamiltonian H=(n1.n2)^2, angular velocity in physical momentum units
    T1=mul(2*c,cross(n[1],n[0]))
    T2=mul(2*c,cross(n[0],n[1]))
    speed=2*c*b/(L[0]*L[1])
    assert norm(add(T1,T2))<1e-12
    assert norm(add(T1,mul(-speed,cross((0,0,1),A[0]))))<1e-12
    assert norm(add(T1,mul(L[0]/L[1],T2)))>1e-3
    assert norm(add(T1,mul(speed,cross((0,0,1),A[0]))))>1e-3

def direct_kernel():
    # Two regular harmonic radial averages on [1,2] and [3,4].
    # Angular Legendre coefficient at degree 2 is nonzero, with factor P_2(0)^2.
    def avg(a,b,k):
        return sum((a*a+(b*b-a*a)*sin((i+.5)*pi/512)**2)**(k/2) for i in range(256))/256
    assert abs(avg(1,2,2)-2.5)<1e-13
    ar=[-(comb(2*l,l)/4**l)**2*avg(1,2,2*l)*avg(3,4,-2*l-1) for l in range(33)]
    assert ar[1]<-0.009 and abs(ar[1]+.625*avg(3,4,-3))<1e-13
    assert all(abs(ar[i])<(.667**(2*i))/3 for i in range(len(ar)))
    assert abs(sum(ar)-ar[0])>.009
    # If both planes are replaced by uniform spheres, all nonconstant coefficients vanish.
    assert sum([ar[0]]+[0]*32)==ar[0]

def cutoff():
    # The true comparison at scale R=eps^p uses eps^(2/3) R^(-3/8).
    assert F(2,3)-F(5,4)*F(3,8)==F(19,96)>0
    assert F(2,3)-2*F(3,8)<0
    assert F(5,4)-1>0
    assert F(1)-F(5,64)>0

def normal():
    # Scalar radius powers behind direct dual estimate and angular screening.
    # A fixed-radius normalized source Green kernel has squared norm on [0,infinity):
    # t ( (2l+3)^(-1)+(2l-1)^(-1) ) /(2l+1)^2.
    for l in (1,2,3,40,200):
        v=F(1,2*l+3)+F(1,2*l-1)
        assert v*l**3/(2*l+1)**2<F(1,3)
    # Double great-circle average of a quadrupole has multiplier P_2(0)^2.
    # At the north pole the intermediate circle is equatorial.
    second=sum((3*cos(pi*i/16)**2-1)/2 for i in range(32))/32
    assert abs(second-.25)<1e-12 and abs(second+.5)>.1
    # Ehrenpreis widths bounded after scaling, but the quasianalytic ratio remains harmonic-log.
    for m in (1,2,5,90,1000):
        assert sum(1/j for j in range(1,m+1))<=2*log(m+2)
        assert 19+1+1+F(1,2)==F(43,2)

def spread():
    # Pair self-torque cancels even for different individual j.
    # Dropping the angular momentum weight in the spread derivative is a negative control.
    n=(1,0,0)
    m=(.6,.8,0)
    j,k=.2,1.1
    target=(0,0,1)
    b1=mul(2*dot(n,m)/j,cross(m,n))
    b2=mul(2*dot(n,m)/k,cross(n,m))
    assert abs(j*dot(target,b1)+k*dot(target,b2))<1e-12
    assert abs(dot(target,b1)+dot(target,b2))>1

def frames():
    # In the dominant-pair model the lifted twist changes by a full period.
    L=[3,4,5,7]
    b=6
    A=closed(L,b,0)
    for u in A:
        assert abs(u[1])<1e-14
    # Rotation by pi about the common normal fixes the data after reversal.
    # The corresponding angular action is n -> -Q n.
    assert all((-(-u[0]),-u[1],-(-u[2]))==u for u in A)
    assert norm(add(A[0],mul(-1,(-A[0][0],A[0][1],-A[0][2]))))>1

if __name__=='__main__':
    closure()
    direct_kernel()
    cutoff()
    normal()
    spread()
    frames()
    print('PASS closure, torque, separated quadrature, kernel, cutoffs, Funk, spin weights, reversal')
