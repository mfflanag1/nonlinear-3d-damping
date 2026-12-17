"""Check the two shooting derivatives and the regular center in Section 3.4."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_jacobi, roots_legendre
from scipy.optimize import root
from shoot import D, Si, target

z,w=roots_legendre(40)
z,w=(z+1)/2,w/2
u,h=roots_legendre(60)
u,h=(u+1)/2,h/2


def model(k):
    t,g=roots_jacobi(64,k,.5)
    gap=(1-t)/2
    beta=.001
    base=g@np.exp(-beta/gap)

    def shoot(q,tau=0.,L=.08):
        C,mu=q

        def source(x,y):
            # Primary G(E) proportional to (1-E)^k exp(-beta/(1-E)).
            # The physical radius is x. The field in outer units is C+D*y.
            rem=np.maximum(1.-y,1.e-20)
            den=(np.exp(-beta/(rem[...,None]*gap))@g)/base
            val=3*mu**2*rem**(k+1.5)*den
            if tau:
                c=np.maximum(Si-2*(C+D*y),1.e-20)
                fac=np.exp(-Si/(c[...,None]*(1-u*u)))@(u*u*h)
                val+=tau*(4*np.pi)**2*c**1.5*fac/(1-(x/D)**2/Si)/D**3
            return val

        r=np.linspace(0,L,65)
        x=r[:,None]*z
        y=np.zeros_like(r)
        for _ in range(24):
            ynew=r*r*(source(x,CubicSpline(r,y)(x))@((z-z*z)*w))
            dist=np.max(abs(y-ynew))
            y=ynew
            if dist<1.e-15:
                break
        assert dist<1.e-15 and y[0]==0
        m=L**3*(source(L*z,CubicSpline(r,y)(L*z))@(w*z*z))
        def rhs(x,Y):
            return [Y[1]/x**2,x*x*source(x,Y[0])]
        sol=solve_ivp(rhs,[L,D/2],[y[-1],m],method="DOP853",atol=8.e-14,rtol=2.e-12)
        assert sol.success and sol.y[0,-1]>1. and np.all(sol.y[1]>0)
        return np.array([C+D*sol.y[0,-1],sol.y[1,-1]])
    return shoot


for k in (1.35,2.35):
    F=model(k)
    # The raw smooth primary has mass m, before unit normalization.
    m=F([0.,1.])[1]
    mu=m/target[1]
    q=np.array([target[0]-F([0.,mu])[0],mu])
    assert max(abs(F(q)-target))<1.e-8
    expected=np.array([[1.,2*m/mu**2],[0.,-m/mu**2]])
    def col(e):
        return (F(q-2*e)-8*F(q-e)+8*F(q+e)-F(q+2*e))/(12*max(e))
    measured=np.stack([col(e) for e in np.diag([.01,.001])],axis=1)
    err=np.max(abs(measured-expected))
    assert err<2.e-6 and abs(measured[0,1])>.2
    tau=.001
    def goal(t):
        return target+t*np.array([.2,-.1])
    def fit(t):
        r=root(lambda p:F(p,t)-goal(t),q,tol=5.e-12)
        assert max(abs(r.fun))<1.e-8
        return r.x
    p=fit(tau)
    shift=max(abs(F(p,tau,L=.045)-goal(tau)))
    assert shift<2.e-8
    # Derive a branch tangent from symmetric forcing at fixed parameters.
    dt=.00005
    b=(goal(dt)-goal(-dt)-F(q,dt)+F(q,-dt))/(2*dt)
    tangent=np.linalg.solve(expected,b)
    observed=(fit(dt)-fit(-dt))/(2*dt)
    control=b/expected.diagonal()
    diff=max(abs(tangent-observed))
    miss=abs(control[0]-observed[0])
    assert diff<.0001 and miss>.1
    print(f"k={k:.2f}, raw mass {m:.6f}, max Jacobian error {err:.2e}, "
          f"off-diagonal {measured[0,1]:.6f}")
    print(f"changed launch radius residual {shift:.2e}, tangent error {diff:.2e}, "
          f"diagonal-only tangent error {miss:.3f}")
print("PASS smooth central law, integral launch, full matching matrix and branch response")
