"""Test matched density, first moment, energy and vacuum slack for k=3/2."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import beta,roots_legendre

pi=np.pi
k=1.5
N=k+1.5
rc=3/(4*pi)
A=rc/(4*pi*np.sqrt(2)*beta(1.5,k+1))
def rhs(t,p):
    return p[1],3*max(1-p[0],0.)**N-2*p[1]/t
def edge(t,p):
    return 1-p[0]
edge.terminal=True
sol=solve_ivp(rhs,[1.e-8,8.],[.5e-16,1.e-8],rtol=3.e-14,atol=1.e-15,
              method="DOP853",dense_output=True,events=edge)
R=sol.t_events[0][0]
Tstar=quad(lambda r:4*pi*r**2*rc*max(1-sol.sol(r)[0],0.)**(N+1)
           *1.5/(N+1),0.,R,epsabs=1.e-13)[0]
v,w=roots_legendre(96)


def rule(l,r):
    return l+(r-l)*(1+v)/2.,w*(r-l)/2.


def trial(b):
    a=b/4
    eta=b/3
    # Split both radius and angle at the support of the translated defect.
    parts=[0.,eta-a,eta+a,b,2*b]
    integ=np.zeros(5)
    rows=[]
    for l,r in zip(parts,parts[1:]):
        xs,ws=rule(l,r)
        for x,wx in zip(xs,ws):
            low=np.clip((x*x+eta*eta-a*a)/(2*eta*x),-1.,1.)
            W,dW=sol.sol(x)
            old=rc*(1-W)**N
            t=np.clip((x-b)/b,0.,1.)
            chi=1-t**4*(35-84*t+70*t**2-20*t**3)
            dchi=-140*t**3*(1-t)**3/b
            ddchi=-420*t*t*(1-t)**2*(1-2*t)/b**2
            u=x*x/2-W
            du=x-dW
            cored=old+chi*(rc-old)+((ddchi+2*dchi/x)*u+2*dchi*du)/(4*pi)
            for left,right in ((-1.,low),(low,1.)):
                if right==left: continue
                mu,wmu=rule(left,right)
                vol=2*pi*wx*x*x*wmu
                h=(x*x+eta*eta-2*x*eta*mu)/a**2
                q=np.maximum(1-h,0.)
                # y(r)=amp*(1-r^2/a^2)^6 inside the small sphere.
                amp=.009*b**4
                new=cored+amp*q**4*(-36*q+120*h)/(4*pi*a**2)
                assert min(new)>0
                grad=chi*du+u*dchi
                dp=-12*amp*q**5/a**2
                cross=grad+dp*(x-eta*mu)
                g2=2*dW*cross+cross**2+dp**2*eta**2*(1.-mu**2)
                B=(new/rc)**(1/N)
                dT=1.5*(new*B-old*(1-W))/(N+1)
                val=[new-old,x*mu*(new-old),dT,g2/(8*pi),.5*((W+chi*u+amp*q**6)*new-W*old)]
                integ+=np.array([vol@r0 for r0 in val])
                rows.append((new[-1],B[-1]))
    m,m1,dt,dfield,dpot=integ
    assert abs(m)+abs(m1)<5.e-13 and abs(dfield+dpot)<5.e-13
    lam=np.sqrt((Tstar+dfield)/(Tstar+dt))
    assert abs(dt-dfield)>1.e-10
    d0=d2=wrong=reserve=0.
    for rho,B in rows[::23]:
        # Integrate the rescaled law in speed, independently of the density formula.
        def speed(v):
            return 4*pi*v*v*A*max(B-.5*(v/lam)**2,0.)**k/lam**3
        vmax=np.sqrt(2*B)*lam
        val=quad(speed,0.,vmax,epsabs=1.e-12,epsrel=1.e-12)[0]
        energy=quad(lambda v:.5*v*v*speed(v),0.,vmax,epsabs=1.e-12,epsrel=1.e-12)[0]
        d0=max(d0,abs(val-rho))
        d2=max(d2,abs(energy-lam**2*1.5*rho*B/(N+1)))
        for v0 in (.31*vmax,1.1*vmax):
            f=speed(v0)/(4*pi*v0**2)
            E=.5*v0*v0+lam**2*(1-B)
            Q=lam**2*(1-(lam**3*f/A)**(1/k))
            slack=max(E-lam**2,0.)
            reserve=max(reserve,abs(E-Q-slack)+slack*f)
            wrong=max(wrong,abs(E-Q+slack))
    assert max(d0,d2,reserve)<1.e-11 and wrong>.1
    print(f"b {b:.2f}, mass and first moment error {abs(m)+abs(m1):.1e}, "
          f"field vs potential energy error {abs(dfield+dpot):.1e}")
    print(f"lambda-1 {lam-1:.3e}, unscaled energy miss {abs(dt-dfield):.2e}, "
          f"velocity moment errors {max(d0,d2):.1e}, slack error {reserve:.1e}, "
          f"reversed slack {wrong:.3f}")


if __name__=="__main__":
    for b in (.24,.14):
        trial(b)
    print("PASS matched polytrope data, restored energy and occupied/vacuum split")
