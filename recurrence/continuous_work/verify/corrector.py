"""Orbit average and primitive on true Lane-Emden orbits, including near-circular pairs."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from star import Star

q,weight=roots_legendre(112)
def run(star,ratio):
    R=np.linspace(1.e-6,3.,48001)
    S=R*R
    pot,m,_=star.values(R)
    U=CubicSpline(S,pot)
    F=CubicSpline(S,m/R**3)
    rplus=1.8
    a,b=(ratio*rplus)**2,rplus**2
    ell=2*a*b*(U(b)-U(a))/(b-a)
    E=U(b)+.5*ell/b
    def rhs(t,Z):
        x,y,p,v=Z
        S=x*x+y*y
        return p,v,-F(S)*x,-F(S)*y
    # Direct crossing of the line Y.V = 0 at the next apocenter
    def event(t,Z):
        return Z[0]*Z[2]+Z[1]*Z[3]
    event.direction=-1
    sol=solve_ivp(rhs,[0,32.],[rplus,0.,0.,np.sqrt(ell)/rplus],
                  rtol=5.e-13,atol=1e-14,method="DOP853",events=event,
                  dense_output=True,max_step=.036)
    T=sol.t_events[0][1]
    # Independent period from the radial integral, turning radii known
    v=np.pi*(1+q)/2.
    z=a+(b-a)*np.sin(v*.5)**2
    y=2*z*(E-U(z))-ell
    Tp=np.pi*(b-a)/4*np.dot(weight,np.sin(v)/np.sqrt(y))
    def test(t):
        x,y,p,v=sol.sol(t)
        return np.sin(.8*(x*x+y*y))+.35*(x*p+y*v)
    def avg(t,period):
        return .5*np.dot(weight,test(t+.5*period*(1+q)))
    def primitive(t,period):
        d=.5*period*(1+q)
        return .5*np.dot(weight,d*test(t+d))
    t=.17*T
    h=1e-4
    def residual(period):
        diff=(primitive(t+h,period)-primitive(t-h,period))/(2*h)
        return abs(diff-test(t)+avg(t,period))
    good,bad=residual(Tp),residual(.8*Tp)
    print(f'k={star.n-1.5:.2f} ratio={ratio:.4f} period diff={abs(T-Tp):.2e} residual={good:.2e} short-period control={bad:.2e}')
    assert abs(T-Tp)<1.e-5 and good<1e-6 and bad>2e-5
    assert abs(avg(0,T)-avg(t,T))<1e-9
for k in (1.05,1.5,3.42):
    star=Star(k)
    for ratio in (.0001,.3,.99):
        run(star,ratio)
print("PASS 9 angular primitive and radial period checks with incorrect-period controls")
