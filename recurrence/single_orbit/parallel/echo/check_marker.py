"""Algebra checks and falsifying controls for symplectic, uniform, finite, exact."""
from fractions import Fraction as R

def det3(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))

# axes e1,e2,(3,4,0)/5, weights 1,2,3. Loss for tilt t.
# min x^2+2y^2+3(t+.6x+.8y)^2. At t=1 the residual equals 1/(1+3(.36+.32)).
a,b=R(3,5),R(4,5)
z=1/(1+3*(a*a+b*b/2))
x,y=-3*a*z,-3*b*z/2
assert 1+a*x+b*y==z
assert x*x+2*y*y+3*z*z==3*z>0
assert det3((1,0,0),(0,1,0),(a,b,1))==1
assert det3((1,0,0),(1,0,0),(a,b,1))==0

# Sublevel sandwich and reversed-order control.
assert all(p+R(1,8)<=q for p,q in ((R(1,4),R(3,8)),(-R(1,2),-R(3,8)),(R(3,8),R(1,2)),(-R(3,8),-R(1,4))))
assert -R(1,4)+R(1,8)>-R(3,8)

# Q''' coefficients for y^5 chi(log y).
coefs=[1]
for power in (5,4,3):
    old=coefs
    coefs=[power*x+y for x,y in zip(old+[0],[0]+old)]
assert coefs==[60,47,12,1]

# The radial kick has determinant one on velocities and preserves tangential components.
n=(a,b,0)
ell=(-4,3,0) # omega=e3, r=5
Id=[[int(i==j) for j in range(3)] for i in range(3)]
for s in (R(-1,9), R(1,7),R(2)):
    A=[[Id[i][j]-s*n[i]*ell[j] for j in range(3)] for i in range(3)]
    assert det3(*A)==1
    assert all(sum(ell[i]*A[i][j] for i in range(3))==ell[j] for j in range(3))
    assert det3(*[[Id[i][j]-s*n[i]*n[j] for j in range(3)] for i in range(3)])!=1

# Kinetic change of two opposite radial velocities.
for w in (R(0),R(3,2)):
    kick=R(1,11)
    assert ((w+kick)**2+(-w+kick)**2)/2-w*w==kick**2
    if w:
        assert (w+kick)**2-w*w!=kick**2

print("PASS tilt Hessian, action sandwich, reserve sign, radial shear and parity controls")
