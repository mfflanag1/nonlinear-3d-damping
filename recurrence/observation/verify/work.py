"""Signed work from a measured force. Check the shell minimization numerically,
the threshold with exact powers, and the time derivative for a breathing source.
The source satisfies continuity alone, not Vlasov--Poisson.
"""
import numpy as np
from fractions import Fraction as F

# Minimize the two costs on a grid without using the proposed optimizer.
r=2.**(-np.arange(180.))[:,None]
h=2.**(-np.arange(3.,218.,.5))[None,:]
for q in (2, 4, 6, 8, 1000000):
    threshold=max(F(4,3),F(5,4)+F(1,2*q))
    samples=[]
    for power in (40,80,120,160):
        b=2.**(-power)
        low=b*r**(-.5-1/q)*h**(-.5)
        high=r**2*h**1.5
        cost=np.minimum(r[:,0]**2,(low+high).min(axis=1)).sum()
        samples.append(cost/b**(1/float(threshold)))
    print("q",q,"threshold",threshold,"normalized shell sums",*(f"{z:.3f}" for z in samples))
    if q==6:
        assert samples[-1]>3*samples[0] # discarding the logarithm
    else:
        assert samples[-1]<1.8*samples[1]
    if q==2:
        # Applying the uniform-in-time threshold to rms inputs is invalid here.
        assert samples[-1]*2**(160*(.75-1/float(threshold)))>5000

# An exact transported Gaussian source and a path crossing the center.
t=np.linspace(-.11,.11,40001)
z=1.12*np.sin(6*t+.1)
w=6.72*np.cos(6*t+.1)*np.sign(z)
R=abs(z)
size=1+.15*np.sin(5*t-.3)
ds=.75*np.cos(5*t-.3)
# Unit normalized density exp(-r^2/s^2)/(pi^(3/2)s^3).
from scipy.special import erf
def field(r):
    y=r/size
    mass=erf(y)-2*y*np.exp(-y*y)/np.sqrt(np.pi)
    return -mass/r**2
def U(r):
    return -erf(r/size)/r
def current(r):
    return r*ds*np.exp(-(r/size)**2)/(np.pi**1.5*size**4)
edge=.48
valid=R<edge
power=np.trapezoid(field(R)*w*valid,t)
# V = U(edge)-U(r) truncated to the ball. Use independent current quadrature.
V=np.where(valid,U(edge)-U(R),0.)
zz,ww=np.polynomial.legendre.leggauss(40)
x=.5*(edge+R)+.5*(edge-R)*zz[:,None]
inside=2*np.pi*np.dot(ww,current(x))*(edge-R)*valid
predicted=V[-1]-V[0]+np.trapezoid(inside,t)
wrong=V[-1]-V[0]-np.trapezoid(inside,t)
print(f"work {power:.5f} current {predicted:.5f} wrong sign {wrong:.5f}")
assert abs(predicted-power) < .001 and abs(wrong-power)>.005
# An early pulse can pay the entire L4 cost on a backward window.
# Use a two-valued trace with an exactly optimized constant template.
def normalized_l4(n1, n0, height, length):
    z = height*n1**(1/3)/(n1**(1/3)+n0**(1/3))
    return ((n1*(height-z)**4+n0*z**4)/length)**.25
for A in (2**12,2**24,2**36):
    past=normalized_l4(1,1.5*A-1,1/A,A)
    future=normalized_l4(0,A,1/A,A)
    print(f"A={A} backward scaled={past*A**(11/8):.3f} post-stop scaled={future*A**(11/8):.3f}")
    assert past*A**(11/8)>1 and future==0.
    for last in (A+1,2*A-1,2*A,2*A+1,3*A,17*A):
        N=A
        while N<last:
            left,right=max(A,N//2),min(2*N,last)
            assert A<=left<=N<right<=last
            if 2*N<last:
                upcoming=(max(A,N),min(4*N,last))
                assert min(right,upcoming[1])-max(left,upcoming[0])==N
            N*=2
print("PASS shell powers, signed current, first-exit overlaps and earlier pulse exclusion")
