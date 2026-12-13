"""Uncompensated real quadrature versus the complex matched phase.
Synthetic nonconstant analytic phases make contour errors visible.
"""
import numpy as np
from scipy.special import roots_legendre
phi,weight=roots_legendre(350)
u=(phi+1)*np.pi/4
def L(u,z):return 1.+.8*u-.6*z+.3*u*z+.7*z*z
def P(u,z):return np.exp(.4*u-.2*z)*(1.+u*z)
def real(x,z,k):
    y=x+(z-x)*np.cos(u)**2
    f=P(y,z)*np.cosh(k*np.sqrt(z-x)*np.cos(u)*L(y,x))
    f*=np.cos(k*np.sqrt(z-x)*np.sin(u)*L(y,z))
    return np.pi*(weight@f)/2
def circle(x,z,k,R):
    d=z-x
    w=R*np.exp(2j*np.pi*np.arange(512)/512)
    y=x+.25*(d*w+1/w)**2
    q=.5*(d*w*(L(y,x)+L(y,z))+(L(y,x)-L(y,z))/w)
    return np.pi*np.mean(P(y,z)*np.exp(k*q))
for x in (.06,.17):
    for k,d in ((8.,.03),(38.,.006),(108.,.001),(300.,.0001)):
        a=real(x,x+d,k)
        b=circle(x,x+d,k,2.3)
        c=circle(x,x+d,k,3.7)
        assert abs(a-b)<2.e-9 and abs(b-c)<5.e-11
        print('x %.2f freq %5d direct % .9f matched % .9f'%(x,k,a,b.real))
# Use the contour at increasing frequency with fixed k*d.
# Compare two radii. An unpaired local phase would grow as exp(c sqrt(k)).
for k in (100,1000,10000,100000):
    x=.12
    d=1./k
    b=circle(x,x+d,k,2.)
    c=circle(x,x+d,k,4.)
    assert abs(b-c)<3.e-9 and abs(b)<20
    print('scaled freq %6d real matched %.8f'%(k,b.real))
print("PASS matched contour, angular normalization and scaled high frequency.")
