"""Measure the frequency Hessian using physical radial oscillations.
Energy, angular advance and radial action are obtained from the trajectory."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def star(k):
    n=k+1.5
    def rhs(r,u):
        y,m=u
        return [-m/r**2,r**2*max(y,0.)**n]
    h=1.e-5
    sol=solve_ivp(rhs,(h,600),[1-h*h/6,h**3/3],dense_output=True,
        rtol=4e-14,atol=1.e-15,method="DOP853")
    assert sol.success
    return sol.sol,brentq(lambda r:sol.sol(r)[0],1,580)

def experiment(f,R,n):
    y,mass=f(R)
    S=R**3*y**n/mass
    T=n*mass/R/y
    assert T>3-S
    def field(r):return f(R*r)[1]/mass
    def rhs(t,U):
        r,v,phi,act=U
        return [v,1/r**3-field(r)/r**2,1/r**2,v*v/np.pi]
    def apo(t,U):return U[1]
    apo.terminal=True
    apo.direction=-1
    def data(e):
        sol=solve_ivp(rhs,(0,10),[1-e,0.,0.,0.],rtol=8.e-14,atol=1e-15,
                      events=apo,method="DOP853",max_step=.045)
        assert sol.status==1 and sol.y[0,-1]>1
        return sol.y[-1,-1],np.array([np.pi,sol.y[2,-1]])/sol.t[-1]
    # Quadratic interpolation at radial action zero from nonzero amplitudes.
    I,F=zip(*(data(u) for u in [.024,.017,.009]))
    I,F=np.array(I),np.array(F)
    der=np.linalg.solve(np.column_stack((I*0+1,I,I**2)),F)[1]
    def circles(r):
        y,m=f(R*r)
        return np.array([np.sqrt(r*m/mass),np.sqrt((R**3*y**n+m/r**3)/mass),
                         np.sqrt(m/mass/r**3)])
    d=circles(1+.00005)-circles(1-.00005)
    second=d[1:]/d[0]
    actual=np.linalg.det(np.stack([der,second]))
    q=1+S
    t=T/(3-S)
    scale=S*(3-S)**2/24/q**3
    expected=scale*(4+S*(3*S+11)*t-(2*S**2+15*S+9-3*(3-S)*(S+1)/n)*t**2)
    wrong=expected+scale*3*(3-S)*(S+1)*t**2/n
    return [abs(actual/expected-1),abs(der[1]-second[0]),
            expected,abs((actual-wrong)/expected),T/(3-S)]
for k in [1.03,1.5,2.2,2.9,3.25]:
    f,surface=star(k)
    a=np.array([experiment(f,r*surface,k+1.5) for r in [.11,.32,.65,.91]])
    print("k %.2f relative err %.3g mixed err %.3g max det %.4g wrong min %.3g t min %.4f"%
          (k,max(a[:,0]),max(a[:,1]),max(a[:,2]),min(a[:,3]),min(a[:,4])))
    assert max(a[:,0])<.002 and max(a[:,1])<1.e-4
    assert max(a[:,2])<0 and min(a[:,3])>.01 and min(a[:,4])>1
print("PASS 60 noncircular trajectories, two mixed derivatives and altered density jet")
