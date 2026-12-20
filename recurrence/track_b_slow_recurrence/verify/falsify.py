"""Fast, single-interpreter checks of low-order ansatzes. No VP input."""
from fractions import Fraction as F
from math import cos, pi


def cross(a, b):
    return tuple(a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sample():
    n = (F(2,3), F(1,3), F(2,3))
    x,y,z = n
    return n, (2*x,-2*y,0), (0,0,6*z)


n, Q, Z = sample()
bg = dot(n,cross(Q,Z))
print('cross torque for even Q,Z at rational normal', bg)
assert bg == -24*n[0]*n[1]*n[2] and bg != 0
for coupling in (0, F(1,9), -F(1,7)):
    # G = [[2,c],[c,1]], two action labels here are only a toy
    residual = tuple(factor*coupling*bg for factor in (1,-1))
    print('mutual coupling',coupling, 'odd residual',*residual)
    assert (not any(residual)) == (coupling==0)
for angle in (0, pi/8, pi/4, pi/2):
    def tr_product(speed1,speed2):
        return round(2*cos(2*angle*(speed1-speed2)), 8)
    print('angle', round(angle,5),'trace products, equal vs opposite speeds',
          tr_product(1,1), tr_product(1,-1))
    assert tr_product(1,1) == 2
assert round(2*cos(4*pi/4),8)==-2
print('PASS illustrative falsifiers only')
