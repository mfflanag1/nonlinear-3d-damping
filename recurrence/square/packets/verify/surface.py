"""Lane-Emden turns through the surface. Compare the root-removed
Jacobian with finite differences. Measure elapsed time on Cartesian orbits."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
def solve_star(k):
    n=k+1.5
    h=1.e-5
    def rhs(r,Y):
        y,m=Y
        return [-m/r**2,r*r*max(y,0.)**n]
    sol=solve_ivp(rhs,(h,300),[1.-h*h/6,h**3/3],method='DOP853',
                  atol=2e-15,rtol=5e-14,dense_output=True)
    assert sol.success
    return sol.sol

for k in [2.32,2.6,3.1,3.35]:
    star=solve_star(k)
    surface=brentq(lambda x:star(x)[0],1,280)
    def pair(u,a):
        A=a*a*u
        y,Y=star(np.sqrt([A,u]))[0]
        j2=2*A*u*(y-Y)/(u-A)
        return np.array([j2/(2*u)-Y,j2])
    def jac(u,a):
        E,j2=pair(u,a)
        v=np.sqrt(np.array([a*a*u,u]))
        y,m=star(v)
        deriv=2*(E+y)-m/v
        QA,QB=deriv*np.array([1.,-1.])/(u*(1-a*a))
        assert QA>0 and QB>0
        return a*(1-a*a)*u*u*QA*QB
    def freq(u,a):
        r0=a*np.sqrt(u)
        def rhs(t,Y):
            x=Y[:2]
            r=np.linalg.norm(x)
            return np.r_[Y[2:],(-star(r)[1]/r**3)*x]
        def turn(t,Y):
            return np.dot(Y[:2],Y[2:])
        turn.terminal=True
        turn.direction=-1
        sol=solve_ivp(rhs,(0,5000),[r0,0.,0.,np.sqrt(pair(u,a)[1])/r0],
              method='DOP853',events=turn,atol=4.e-13,rtol=4.e-12)
        assert sol.status==1 and abs(np.linalg.norm(sol.y[:2,-1])/np.sqrt(u)-1)<1e-7
        return np.pi/(2*sol.t[-1])
    rel=[]
    bad=[]
    slopes=[]
    for a in [.035,.4,.9,.98]:
        edge=brentq(lambda u:pair(u,a)[0],.03,surface**2)
        for u in [.05,edge*.7,edge,edge*(1.+1e-4)]:
            du,da=u*1.e-5,a*1.e-5
            p=(pair(u+du,a)-pair(u-du,a))/(2*du)
            q=(pair(u,a+da)-pair(u,a-da))/(2*da)
            measured=abs(np.linalg.det(np.stack((p,q))))
            assert p[0]>0
            rel.append(abs(measured/jac(u,a)-1))
            bad.append(abs(jac(u,a)/(1-a*a)/measured-1))
        f=np.array([freq(edge*v,a) for v in [.999,1,1.001]])
        slopes.extend(-np.diff(f)/(.001*f[1]))
    print("k %.2f radius %.4f Jacobian error %.2e missing-factor max %.2g slope %.5f to %.5f"%
          (k,surface,max(rel),max(bad),min(slopes),max(slopes)))
    assert max(rel)<4e-5 and max(bad)>20 and min(slopes)>.15
print("PASS 64 stellar Jacobians, 48 physical half-periods, both sides of the vacuum")
