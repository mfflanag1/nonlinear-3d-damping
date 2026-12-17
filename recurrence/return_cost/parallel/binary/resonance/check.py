"""Independent checks on formulas and alternatives in the finite-orbit proof."""
from fractions import Fraction as F
from itertools import product
from math import (acos, atan2, comb, cos, gcd, pi, sin, sqrt)
import os

if os.getpriority(os.PRIO_PROCESS,0)<10:
    raise RuntimeError("run with nice -n 10")

def norm(x):
    return sqrt(dot(x,x))

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def cross(x,y):
    return tuple(x[i]*y[j]-x[j]*y[i] for i,j in ((1,2),(2,0),(0,1)))

def unit(x):
    return tuple(a/norm(x) for a in x)

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def scale(t,x):
    return tuple(t*a for a in x)

def angle(x,y,k):
    return atan2(dot(cross(x,y),k),dot(x,y))

# The two rational levels give no duplicate on the orbit except at closure.
def check_grid(h,q,N):
    T=F(1,N)
    psi=F(1,q)+h*T
    for j in range(1,q*N+1):
        if j*T%1==0 and j*psi%1==0:
            return True
        if (2*h*j*T)%1==0 and (j*psi-h*j*T)%1==0:
            return False
    raise AssertionError
for h,q,N in product([1,3,5],[5,7],[11,13]):
    assert gcd(N,2*h)==1 and check_grid(h,q,N)
assert not check_grid(1,5,2)
print("Circle grids isolate one node. An even second denominator can duplicate it.")
for N in [5,7,9,11]:
    assert all(F(j,N)%1!=F(1,2) for j in range(N))
assert F(3,6)==F(1,2)
print("Odd angular denominator avoids antipodal ellipse contacts.")

# Verify the node-angle differential from a moving plane, and the transverse cost.
u=unit((0.,0.,1.))
w=unit((0.5,0.8,-0.3))
k=unit((0.13,-0.23,1.))
dk=unit(cross(k,(1.,2.,0.5)))
def node(k,u):
    return unit(cross(k,u))
def alpha(k,u):
    return -dot(dk,node(k,u))/dot(k,cross(u,node(k,u)))
ratio=0.7
expected=(dot(k,w)-ratio)*alpha(k,w)-(dot(k,u)-1)*alpha(k,u)
def shift(t):
    K=unit(sub(k,scale(-t,dk)))
    return (angle(node(K,u),node(K,w),K)
            -ratio*angle(node(k,w),node(K,w),w)+angle(node(k,u),node(K,u),u))
assert abs((shift(1.e-6)-shift(-1.e-6))/2.e-6-expected)<2.e-8
B=cross(node(k,u),sub(u,k))
assert abs(dot(B,u)-dot(B,k))<1.e-15
assert abs(norm(cross(B,k))/abs(dot(B,k))-sqrt((1-dot(k,u))/(1+dot(k,u))))<1.e-13
print("Moving node differential and tangent half-angle torque ratio pass.")

# Direct projected balls compared to the curvature and work formulas.
for a,d,omega,v,z in [(0.14,0.16,2.,0.08,0.05),(0.1,0.2,1.3,0.,0.),
                        (0.16,0.14,1.,0.01,0.09)]:
    D=omega*omega*d-v*v/d+z*z/a
    def projected(s):
        x=d*cos(omega*s)
        y=v*sin(omega*s)/omega
        Z=z*sin(omega*s)/omega
        R=sqrt(x*x+y*y)
        b=R+sqrt(a*a-Z*Z)
        Y=(b*x/R-x,b*y/R-y,-Z)
        cp=(-omega*d*sin(omega*s),v*cos(omega*s),z*cos(omega*s))
        B=cross((x,y,Z),Y)
        assert abs(B[2])<1.e-14 and abs(norm(B)-b*abs(Z))<1.e-14
        return b,dot(cp,Y)
    h=0.0002
    b,A=projected(h)
    assert abs(2*(a+d-b)/h**2-D)<1.e-7 and abs(A/h+a*D)<1.e-7
    H=F(12)
    tau=-D/(H+D)
    assert abs(H*tau*tau+D*(1+tau)**2-1/(1/H+1/D))<1.e-13
print("Projected radii, time minima and energy/torque coefficients pass.")
gamma=0.2
def loss(d,s):
    return d*(1-cos(s*sqrt(gamma/d)))
assert loss(0.1,0.1)<loss(0.2,0.1)
print("With equal line curvatures the smaller displacement dominates.")

# Signed Abel normalization, one cancellation and an extra power of depth.
def kernel(m,j):
    return sum(F((-1)**i*comb(m,i)*2,2*i+2*j+1) for i in range(m+1))
for m in range(17):
    assert kernel(m,0)/(2*m+3)==kernel(m,1)
assert kernel(1,0)-F(5,4)*kernel(2,0)==0
assert kernel(1,1)-F(5,4)*kernel(2,1)!=0
print("Abel transform remainder gains one power, one signed reading can vanish.")

# The modified frequency grid preserves rational offsets and no repeated epoch.
for h in range(1,6):
    D=2*h*30
    m=1+19*D
    j=h*m+D
    assert gcd(m,j)==1 and j>h*m
    for x,y in product([F(0),F(1,3),F(1,5)],[F(1,2*h),F(1,3),F(0)]):
        assert (m*x-D*y)%1==x%1
    for ell in range(2*h):
        assert m*F(ell,2)-j*F(ell,2*h)==-D*F(ell,2*h)
        assert D*F(ell,2*h)%1==0
    q=11
    N=13
    T=F(1,N)
    y=(F(1,q)+j*T)/m
    assert (m*y-j*T)==F(1,q)
    for b in (1,2,3,4,5):
        assert all((F(a,N)-F(b,2*h))%1!=0 for a in range(1,N))
print("Modified rotating-angle grid preserves offsets and isolates crossing epochs.")

# Tilted torque vectors span the plane, in contrast to a repeated speed.
n=node(k,u)
omega=2.0
def torque(beta):
    return cross(n,sub(scale(omega,u),scale(beta,k)))
for beta in [2.001,2.002]:
    t=torque(beta)
    assert abs(dot(t,n))<1.e-12
    assert abs(omega*dot(u,t)-beta*dot(k,t))<1.e-12
assert norm(cross(torque(2.001),torque(2.002)))>1.e-5
assert norm(cross(torque(2.001),torque(2.001)))==0
print("Two distinct imposed speeds determine both circular derivative constraints.")

# Minimize the noncircular quadratic exactly.
for D,H,M,p,u,beta in product((F(3),F(7)),(F(17),),(F(4,3),),
                             (F(1,2),),(F(-3,2),F(1)),(F(13),F(101))):
    R=1/M+(beta-u)**2/D+(p-beta)**2/H
    tau=-(p-beta)/(H*R)
    s=-(beta-u)/(D*R)
    mismatch=1+(beta-u)*s+(p-beta)*tau
    assert mismatch==1/(M*R)
    assert H*tau+M*mismatch*(p-beta)==0
    assert D*s+M*mismatch*(beta-u)==0
    assert H*tau**2+D*s**2+M*mismatch**2==1/R
print("Ellipse competition minimum and both first variations pass exactly.")

# Large speed distinguishes gamma, then signed angular speed, then support width.
choices=[(1,0,1),(1,-1,2),(1,-1,1),(2,-2,1)]
def score(c,beta):
    D,u,M=c
    return 1/F(M)+(beta-u)**2/F(D)
assert max(choices,key=lambda x:score(x,100))==(1,-1,1)
print("Ordering of large-speed tied contacts passes the rational control.")
