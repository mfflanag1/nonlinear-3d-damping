"""Cubic Lane--Emden star, central units, squared turns.
All calculations here are numerical checks, not interval certificates.
"""
import numpy as np
from scipy.optimize import brentq,root

def series(order):
    y=np.zeros(order+1);y[0]=1.
    for j in range(1,order+1):
        z=y[:j]
        y[j]=-3*np.convolve(z,np.convolve(z,z))[j-1]/(2*j*(2*j+1))
    return y

coef=series(35)
deriv=np.arange(1,len(coef))*coef[1:]
def pot(s):return np.polynomial.polynomial.polyval(s,coef)
def acc(s):return 2*np.polynomial.polynomial.polyval(s,deriv)
def Q(x,y,z):
    S=x+y+z; P=x*y+(x+y)*z; R=x*y*z
    a,b,c=0.,0.,1.
    q=1.
    for t in coef[2:]:
        a,b,c=b,c,S*c-P*b+R*a
        q=q-2*t*c
    return q

w=(np.arange(56)+.5)*np.pi/56
def data(a,b):
    s=a+(b-a)*np.sin(w/2)**2
    q=Q(a,b,0.)
    g=Q(a,b,s)**(-.5)
    H=np.pi*np.mean((g-1/np.sqrt(q))/s)
    return np.pi*np.mean(g),H,np.sqrt(q*a*b)
def solve(b0,p,h,J):
    sig=2*np.pi*p/data(0,b0)[0]
    def fun(y):
        a,b=y
        T,H,j=data(abs(a),b)
        return a*b*Q(a,b,0)-J*J,sig*T-2*np.pi*p-2*h*J*H
    pt=root(fun,[J*J/b0,b0],tol=1.e-12)
    a,b=pt.x
    assert 0<a<b<.6 and np.max(abs(np.array(fun((a,b)))))<1.e-11
    return a,b,sig
def level(a,b,p,m):
    T,H,j=data(a,b)
    return (2*np.pi*p+m*j*H)/T

