"""Test the hidden even quadrupole on one Lane-Emden star, then isolate the log kernel."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from numpy.polynomial import Chebyshev as Cheb
from math import pi, sqrt


def gauss(n,a,b):
    x,w=roots_legendre(n)
    return (a+b)/2+x*(b-a)/2,w*(b-a)/2

def star(k):
    N=k+1.5
    def eq(r,y):return [y[1],-2*y[1]/r-max(y[0],0.)**N]
    def stop(r,y):return y[0]
    stop.terminal=True
    e=1.e-6
    sol=solve_ivp(eq,(e,150),[1-e*e/6,-e/3],method="DOP853",events=stop,
                  atol=2.e-15,rtol=2.e-13,dense_output=True)
    R=sol.t_events[0][0]
    grid=np.linspace(0,R,32001)
    vals=sol.sol(np.maximum(grid,e))[0]
    vals[0]=1.
    return R,CubicSpline(grid,vals)


R,Y=star((1+sqrt(6))/2)
def inv(y):
    return brentq(lambda r:1-Y(r)-y,0,R,xtol=1.e-14)**2
lo,hi=.32,.73
# Chebyshev interpolation of r(y)^2, Y=1-y. A finite-smoothness bump
# is sufficient for this diagnostic and has exact polynomial derivatives.
rad=Cheb.interpolate(np.vectorize(inv),32,domain=(lo,hi))
assert max(abs(rad(y)-inv(y)) for y in np.linspace(lo,hi,81))<5.e-10
t=Cheb([0,1],domain=(lo,hi))
J=(1-t*t)**9
f3=(J*rad).deriv(3)
f4=J.deriv(4)
xi,w=gauss(64,0,1)
def ab(E):
    a=np.sqrt(np.maximum(0,lo-E))
    width=np.sqrt(np.maximum(0,hi-E))-a
    z=a[:,None]+xi*width[:,None]
    q=z*z+E[:,None]
    # c2/c1=4 from the angular measures. The velocity integral below
    # is evaluated directly, without using either fractional identity.
    return 8/sqrt(pi)*width*(f3(q)@w),2/sqrt(pi)*width*(f4(q)@w)
assert abs(ab(np.array([.22]))[0][0])>.01
cosang,wang=gauss(10,-1,1)
for y in (.05,.22,.34,.41,.58,.67):
    rr=inv(y)
    cuts=[0.,sqrt(2*(hi-y))]
    if y<lo:cuts.insert(1,sqrt(2*(lo-y)))
    total=np.zeros(2)
    for l,u in zip(cuts,cuts[1:]):
        vel,weight=gauss(164,l,u)
        A,B=ab(y+vel*vel/2)
        jj=rr*vel[:,None]**2*(1-cosang**2)
        total+=2*pi*np.array([weight@(vel**2*A*(jj@wang)),weight@(vel**2*B*(jj**2@wang))])
    scale=max(1.,max(abs(total)))
    print("y=%.2f density terms %+.8e %+.8e scaled cancellation %.2e"%(y,*total,abs(sum(total))/scale))
    assert abs(sum(total))/scale<2.e-7
    if y==.41:assert abs(total[0]+.99*total[1])/scale>.009
# Integrate the pure leading model in v=log(j/tau), including the small-j region.
z,wz=gauss(18,-1,1)
def value(n):
    v,w=gauss(36,0,1)
    v=(np.arange(-14,n)[:,None]+v).ravel()
    w=np.tile(w,n+14)
    arg=np.exp(-v[:,None])*z
    # Avoid loss of digits by evaluating cos(a)-1 as -2*sin(a/2)^2.
    f=arg**2/2-2*np.sin(arg/2)**2
    return (w*np.exp(4*v))@(f@((1-z*z)*z*z*wz/4))
seq=[value(i) for i in (2,4,6,8)]
slope=np.diff(seq)/2
print('log slopes relative to prediction',*[round(v,10) for v in slope*(63*24)])
assert abs(slope[-1]*63*24-1)<2.e-6
assert abs(slope[-1]*35*24-1)>.4
print("PASS direct velocity cancellation, mismatch control and fourth-order logarithm.")
