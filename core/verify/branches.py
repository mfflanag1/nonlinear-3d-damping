"""Local inverse on the flat inner region and the original outer branch.
Integrate the recovered two-power DF in speed and pitch angle, independently
of the Volterra formula. No assertion on the transition cutoff is inferred.
"""



import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre,beta
from scipy.optimize import brentq
from scipy.special import eval_jacobi
pi=np.pi

def gauss(n,a,b):
    x,w=roots_legendre(n)
    return (a+b)/2+x*(b-a)/2,w*(b-a)/2

def star(k):
    N=k+1.5
    def eq(r,y):return [y[1],-2*y[1]/r-max(y[0],0.)**N]
    def stop(r,y):return y[0]
    stop.terminal=True
    e=1.e-6
    sol=solve_ivp(eq,(e,350),[1-e*e/6,-e/3],method="DOP853",events=stop,
                  atol=2.e-15,rtol=2.e-13,dense_output=True)
    R=sol.t_events[0][0]
    grid=R*(np.linspace(0,1,32001)**1.8)
    vals=sol.sol(np.maximum(grid,e))[0]
    vals[grid<e]=1-grid[grid<e]**2/6
    vals[0]=1.
    return R,CubicSpline(grid,vals)



from scipy.special import roots_jacobi
from numpy.polynomial import Chebyshev, Polynomial
from math import factorial
def run(k):
    R,Y=star(k)
    power=k+1.5
    ec=float(Y(1.5))
    center=1-ec
    def branches(s):
        # inner y=1-ec-r^2/6. Outer branch uses the actual star.
        inner=.5*(center+np.sqrt(center**2-s/3))
        root=brentq(lambda r:2*r*r*(Y(r)-ec)-s,1.32,1.5,xtol=2.e-14)
        outer=s/(2*root**2)
        # Avoid cancellation using u=s/(2*inner).
        D=-np.expm1(power*np.log1p(-s/(12*inner)))/(4*pi)
        return inner,outer,D
    S=.0008
    xs=(1+np.cos((np.arange(12)+.5)*pi/12))/2
    table=np.array([branches(S*x) for x in xs])
    ym,yp,D=table.T
    p9=D/(ym**8*(ym-yp))
    p8=-yp*p9
    def invert(n,target):
        coeff=Chebyshev.fit(xs,target,11,domain=[0,1]).convert(kind=Polynomial).coef
        kappa=2*pi*np.sqrt(2)*beta(.5,n-.5)
        return Polynomial([c*factorial(n+j)/(kappa*factorial(n-1)*factorial(j))
                           for j,c in enumerate(coeff)])
    hs={8:invert(8,p8),9:invert(9,p9)}
    mu,wm=gauss(24,-1,1)
    def integrate(s,y,n):
        # t=|v|^2/(2y), mu=radial direction cosine.
        u,w=roots_jacobi(24,n-1.5,.5)
        w=w/2**n
        t=(1+u)/2
        ell=s*t[:,None]*(1-mu**2)
        return 2*pi*np.sqrt(2)*y**n*(w@hs[n](ell/S)@wm)
    err=[]; outer=[]; wrong=[]
    for z in [.17,.44,.73,.96]:
        s=z*S
        y1,y2,goal=branches(s)
        a,b=[integrate(s,y1,n) for n in (8,9)]
        c,d=[integrate(s,y2,n) for n in (8,9)]
        err.append(abs((a+b)/goal-1))
        outer.append(abs(c+d)/max(abs(c),abs(d)))
        wrong.append(abs((a/8+b/9)/goal-1))
        assert abs(d)>0 and abs(c)>0
    print("k %.4f outer R %.4f  inner %.2e  outer cancellation %.2e  wrong factors %.3g"%
          (k,R,max(err),max(outer),min(wrong)))
    assert max(err)<1.e-8 and max(outer)<1.e-8 and min(wrong)>.5
for k in (1.06,1.5,2.64,3.37):run(k)
print("PASS velocity quadrature on two inverse branches and wrong-normalization control.")
