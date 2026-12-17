"""Compare a weakly forced orbit with an unforced one. Project each
observed state onto the orbit of equal energy and recover its normalized
phase by quadrature, independently of the physical time integration."""
from osc import Model
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
m=Model(1.5,.01)
z,q=leggauss(32)
c=7.
print("a      epsilon     work_err    equal_phase     fixed_time    ratio")
for a in (0.,.42,2.):
    e=m.Eder(a,c)[0]
    ell=2*e*a-m.B(a)
    p=m.period(a,c,True)[0]
    def integrate(t,eps):
        def rhs(t,y):
            s,u,E=y
            A=eps*(1+.14*np.cos(2*np.pi*t/p+.5))/(1+.12*s)
            return [2*u,2*E-m.P(s).item()+s*A,u*A]
        sol=solve_ivp(rhs,(0,t[-1]),[c,0.,e],t_eval=t,
                      method="DOP853",rtol=4e-12,atol=4e-14)
        assert sol.success
        return sol.y
    T=np.linspace(0,p,1201)
    frozen=CubicSpline(T,integrate(T,0.)[:2],axis=1)
    for eps in (4e-4,1e-4,2.5e-5):
        T1=(np.arange(155)*.177+.087)*p
        s,u,E=integrate(T1,eps)
        work=np.max(abs(2*E*s-m.B(s)-u**2-ell))
        assert work<1e-7
        A=np.zeros_like(s)
        C=np.zeros_like(s)
        for i,h in enumerate(E):
            f=lambda x:2*h*x-m.B(x)-ell
            A[i]=brentq(f,0.,(a+c)/2.)
            C[i]=brentq(f,(a+c)/2.,22.)
        def leg(phi):
            g=.5*phi[:,None]*(z+1)
            S=A[:,None]+(C-A)[:,None]*np.sin(g/2)**2
            rate=(2*E[:,None]*S-m.B(S)-ell)/((S-A[:,None])*(C[:,None]-S))
            return .5*phi*np.sum(q/np.sqrt(rate),axis=1)
        theta=2*np.arcsin(np.sqrt(np.clip((s-A)/(C-A),0,1)))
        y=leg(theta)/leg(0*s+np.pi)
        angle=np.where(u>0,y-1,1-y)*.5
        def compare(clock):
            x,b=frozen(p*(clock%1))
            return np.sqrt(np.mean((np.sqrt(s)-np.sqrt(abs(x)))**2+(u-b)**2))
        match=compare(angle)
        bad=compare(T1/p)
        print(f"{a:.3f} {eps:.2e} {work:.2e} {match:.7f} {bad:.7f} {bad/match:.1f}")
        assert match<130*eps and bad>8*match
print("PASS true phase reduces secular error in the forced model, including a diameter")
