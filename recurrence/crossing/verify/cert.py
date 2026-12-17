"""Exact algebra and an independent integration for the resonant radius."""
import sympy as sp
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq


def certificate():
    v,x=sp.symbols("v x")
    B=30*(v+4)/(6*v**3+13*v**2+30*v+40)
    def test(N):
        return sp.factor(v*(B-1+v)*sp.diff(B,v)/B-(3-B-N*v))
    num,den=sp.fraction(test(sp.Rational(5,2)))
    P=sp.Poly(sp.cancel(num/v**2),v)
    print("barrier",P.all_coeffs())
    assert all(t>0 for t in sp.Poly(den,v).all_coeffs())
    assert min(P.all_coeffs()[:-2])>0
    assert P.nth(1)**2<4*P.nth(0)*P.nth(2)
    assert test(2).subs(v,sp.Rational(1,100))<0
    integrand=(3-B)/(v*(B-1+v))
    a,b=sp.fraction(sp.factor(integrand.subs(v,x/(1-x))/(1-x)**2))
    def witness(p):
        return sp.integrate(a*p,(x,0,1))**2/sp.integrate(a*b*p*p,(x,0,1))
    p=1+17*x-110*x*x+360*x**3-255*x**4
    value=witness(p)
    print("concentration certificate",value,"constant test",witness(1))
    assert value>sp.Rational(29,10)>witness(1)
    assert sum(sp.Rational(29,10)**i/sp.factorial(i) for i in range(9))>18


def star(k):
    def ev(t,y): return y[0]
    ev.terminal=True
    def rhs(r,y):return y[1],-3.*max(y[0],0.)**(k+1.5)-2*y[1]/r
    sol=solve_ivp(rhs,(1.e-8,2000.),[1.,-1.e-8],dense_output=True,events=ev,
                  method='DOP853',atol=2.e-14,rtol=3.e-13)
    R=sol.t_events[0][0]
    M=-R**2*sol.y[1,-1]
    def H(I):
        d=brentq(lambda r:sol.sol(r)[0]-(1-I),0.,R,xtol=2.e-14) if I<1 else R
        return quad(lambda u:4*d*u/np.sqrt(2*(sol.sol(d*(1-u*u))[0]-(1-I))),
                    0.,1.,epsabs=1.e-7,epsrel=1.e-7)[0]
    I=brentq(lambda x:H(x)-3*np.pi,.4,.999999,xtol=1.e-9)
    width=min(.0003,(1.-I)*.5)
    slope=(H(I+width)-H(I-width))/(2*width)
    print(f"k {k:.4f} R^3/M {R**3/M:.4f} H(1)/pi {H(1)/np.pi:.5f} "
          f"I0 {I:.7f} H' {slope:.4f}")
    assert H(1)>3*np.pi and R**3/M>18 and I+width<1. and slope>1.


if __name__=="__main__":
    certificate()
    for n in [1.0001,1.1,1.5,2.,3.25,3.49]:
        star(n)
    print("PASS exact envelope, strict surface inequality and numerical hot twist")
