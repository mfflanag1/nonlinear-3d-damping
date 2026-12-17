"""Fixed-time radial chart, in central enthalpy units. Field derivative
is the actual launch derivative for the velocity-shifted star."""
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import make_interp_spline
from star import Star

class Chart:
    def __init__(self,k,shift=.043):
        self.k=k
        self.shift=shift
        st=Star(k)
        self.e0=st.e0
        g=np.linspace(0,54,18001)
        U,M,Q=st.values(np.sqrt(np.maximum(1.e-16,g)))
        self.U=make_interp_spline(g,U,k=5)
        self.D=self.U.derivative()
        self.DD=self.D.derivative()
        self.O=make_interp_spline(g,-.5*shift*Q,k=5)
        self.T=self.O.antiderivative()
    def potential(self,s,t=0.):
        return float(self.U(s)+t*self.T(s))
    def slope(self,s,t=0.):
        return float(self.D(s)+t*self.O(s))
    def orbit(self,a,c,f=.37,sign=1,t=0.):
        U=lambda s:self.potential(s,t)
        s=a+(c-a)*f
        ell=2*c*a*(U(c)-U(a))/(c-a)
        E=U(c)+ell/(2*c)
        return np.array([np.sqrt(s),sign*np.sqrt(2*(E-U(s))-ell/s),np.sqrt(ell/s)])
    def acts(self,z,t=0.):
        r,w,u=z
        s=r*r
        ell=s*u**2
        U=lambda s:self.potential(s,t)
        E=U(s)+.5*(w*w+u*u)
        test=lambda y:2*(E-U(y))*y-ell
        assert test(54)<0 and abs(w)>1e-9
        a=brentq(test,0,s,xtol=1e-15)
        c=brentq(test,s,54,xtol=1e-15)
        return a,c,E,ell
    def X(self,z,t=0.):
        a,c,E,ell=self.acts(z,t)
        r,w,u=z
        s=r*r
        # Use the secant and the geometric square, with no derivatives of turns.
        L=lambda x:2*x*self.slope(x,t)
        Y=lambda x:x*L(x)
        B=lambda x:2*x*self.potential(x,t)
        def dd(f):
            return ((f(c)-f(s))/(c-s)-(f(s)-f(a))/(s-a))/(c-a)
        q=dd(Y)/dd(B)
        b=(L(c)-L(a))/(2*(self.potential(c,t)-self.potential(a,t)))
        return np.array([r,w*q,u*b])
    def Dflow(self,z,t=0.):
        r,w,u=z
        return np.array([w,u*u/r-2*r*self.slope(r*r,t),-u*w/r])
    def delta(self,z):
        r,w,u=z
        return np.array([[0.,1.,0.],
           [-u*u/r**2-2*self.D(r*r)-4*r*r*self.DD(r*r),0.,2*u/r],
           [u*w/r**2,-u/r,-w/r]])
    def grad(self,z):
        r,w,u=z
        q=w-self.shift*r
        E=self.potential(r*r)+.5*(q*q+u*u)
        return -self.k*max(self.e0-E,0.)**(self.k-1)*np.array(
            [2*r*self.slope(r*r)-self.shift*q,q,u])
