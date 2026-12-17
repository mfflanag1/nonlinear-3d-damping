"""Exact and elementary tests of the local shell rigidity calculations."""
import os
if os.getpriority(os.PRIO_PROCESS, 0) < 10:
    raise SystemExit("requires niceness 10")

from fractions import Fraction as F
from math import sqrt, cos, pi, fsum


def conic(a,b,k,kind):
    # Kepler has P=k(u-a)(b-u), harmonic P=k(u^2-a^2)(b^2-u^2)/u^2.
    def potential_piece(u):
        if kind=="kepler":
            return k*(u-a)*(b-u)
        if kind=="harmonic":
            return k*(u*u-a*a)*(b*b-u*u)/(u*u)
        return k*(u-a)*(b-u)*(1+u/8)
    if kind=="harmonic":
        da,db=2*k*(b*b-a*a)/a,-2*k*(b*b-a*a)/b
    else:
        da,db=k*(b-a),-k*(b-a)
        if kind=="control":
            da*=1+a/8
            db*=1+b/8
    at_a=2*a*(b*b-a*a)/da
    at_b=-2*b*(b*b-a*a)/db
    beta=(at_b-at_a)/(b*b-a*a)
    alpha=at_a-a*a*beta
    errors=[]
    for j in range(1,20):
        u=a+(b-a)*F(j,20)
        P=potential_piece(u)
        phi=((u*u-a*a)*(u*u-b*b)+(alpha+beta*u*u)*P)/(P*P)
        errors.append(phi-(1/k**2-beta/k))
    return max(map(abs,errors))

for case in ["kepler","harmonic","control"]:
    err=conic(F(3,4), F(5,4), F(2,3), case)
    print(case, "conic residual", float(err))
    assert (err==0)==(case!="control")


def leg(A,D,u):
    s=sqrt(A+D*u*u)/u
    L=1/(u*(A+D*u*u)**1.5)
    k=(s+D/s)/(2*A*A)
    # k0=0.
    d=complex(D)**0.5/(A*A)
    pm=(k-d)**(-0.5)
    pp=(k+d)**(-0.5)
    expected=(pm+(1 if A>0 else -1)*pp)/2
    return abs(sqrt(2/L)-expected)

errors=[leg(A,D,u) for A,D in [(2,0),(1,1),(2,-0.2),(-1,4)] for u in (0.8,1,1.4)]
print("circular period identities",max(errors))
assert max(errors)<1.e-11


def meridian():
    # Smooth, nonconstant b takes more than two values. The centered
    # fourth moment is then strictly larger than the squared variance here.
    x=[cos(2*pi*i/1000) for i in range(1000)]
    variance=fsum(t*t for t in x)/len(x)
    test=fsum((t*t-variance)**2 for t in x)/len(x)
    assert abs(test-0.125)<1.e-12
    print("continuous angular obstruction",test)

meridian()


def check_prolate(x,y):
    # c=1, d=2. Test eigenvectors as well as the trace condition.
    R=sqrt((x*x-1)*(1-y*y))
    z=1+x*y
    K=((z*z-2*z,-R*(z-1)),(-R*(z-1),R*R))
    ex=(x*(1-y*y)/R,y)
    ey=(-y*(x*x-1)/R,x)
    errors=[]
    for vec,lam in [(ex,y*y-1),(ey,x*x-1)]:
        for i in range(2):
            errors.append(abs(sum(K[i][j]*vec[j] for j in range(2))-lam*vec[i]))
    return max(errors)

eigen_err=max(check_prolate(x,y) for x in [1.1,2,5] for y in [-0.99,-0.5,0.2,0.89])
print("prolate tensor residual",eigen_err)
assert eigen_err<1.e-10


def check_parabolic(x,y):
    R=sqrt(x*y)
    z=(x-y)/2
    K=((z,-R/2),(-R/2,0))
    errors=[]
    for vec,lam in [((y/(2*R),0.5),-y/2),((x/(2*R),-0.5),x/2)]:
        for i in range(2):
            errors.append(abs(sum(K[i][j]*vec[j] for j in range(2))-lam*vec[i]))
    return max(errors)

p_err=max(check_parabolic(x,y) for x in [1,3,10] for y in [0.01,0.5,4])
print("parabolic tensor residual",p_err)
assert p_err<1.e-10
