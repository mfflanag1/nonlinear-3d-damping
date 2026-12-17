"""Compare a true section of the forced two-wave Hamiltonian to the
first variation. Shoot from both sides of the pole without using the
predicted Melnikov amplitude to set the initial conditions.
"""
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from numpy import cos,sin,sqrt,cosh,sinh,pi,arccosh
import numpy as np


def run(a,nu):
    k=sqrt(a*a-1)
    L=10/k
    def section(mu,delta,sign,tail=L):
        # Solve in Cartesian coordinates on the sphere.
        def ode(t,V):
            x,y,z=V
            c=2*mu*cos(nu*t+delta)
            s=2*mu*sin(nu*t+delta)
            Hx=(-a+c)*x-s*y
            Hy=(a-c)*y-s*x
            return [Hy*z+y,-x-Hx*z,Hx*y-Hy*x]
        def point(fac):
            u=2*k*k/(a*a+a*cosh(2*k*tail))
            x=fac*sqrt(u*(1+1/a-u/2))
            y=-sign*fac*sqrt(u*(1-1/a-u/2))
            z=sqrt(1-x*x-y*y)
            sol=solve_ivp(ode,(sign*tail,0.),[x,y,z],
                          method="DOP853",rtol=2.e-12,atol=3.e-15)
            assert sol.success
            return sol.y[:,-1]
        s=brentq(lambda fac:point(fac)[1],.73,1.28,xtol=2.e-12)
        x,y,z=point(s)
        assert abs(y)<1.e-9 and x>.6 and abs(x*x+y*y+z*z-1)<1.e-9
        return -z-a*(x*x-y*y)/2
    def jump(mu,d,tail=L):
        return section(mu,d,-1,tail)-section(mu,d,1,tail)
    U=2*pi/a*sin(nu*arccosh(a)/(2*k))/sinh(pi*nu/(2*k))
    V=quad(lambda t:4*k*k*cos(nu*t)/(a*a+a*cosh(2*k*t)),0,24/k,
           epsabs=1.e-13,epsrel=2.e-13)[0]
    assert abs(U-V)<2.e-12
    A=-nu*(2+nu)/a*U
    print(f"a {a} nu {nu} integral {U:.9f} slope {A:.9f}")
    errs=[]
    for mu in [.005,.001]:
        d=.31
        val=jump(mu,d)/(mu*sin(d))
        print(f"  mu {mu} section quotient {val:.8f} relative error {abs(1-val/A):.3e}")
        errs.append(abs(1-val/A))
    assert errs[-1]<.02 and errs[-1]<.4*errs[0]
    assert abs(val+nu*(2-nu)/a*U)>.4
    # Zero phase is a crossing. Check both slopes and sensitivity to the pole cutoff.
    small=.001
    left=jump(small,-.05)/small
    right=jump(small,.05)/small
    assert left>0>right and abs(left+right)<2.e-7
    assert abs(jump(small,0.))<1.e-11
    assert abs(jump(0.,.31))<1.e-11
    assert abs(jump(small,.05,1.2*L)/small-right)<1.e-6
    print(f"  opposite sides {left:+.6f} {right:+.6f}")
    assert abs((right-left)/.1/A-1)<.025


if __name__=="__main__":
    for a,nu in [(2.,2.05),(1.65,2.47)]:
        run(a,nu)
    print("PASS independent shooting from both tails, zero forcing and reversed frequency controls")
