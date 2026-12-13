"""Return derivative on a fixed (E,L) tangent space via Cartesian integration.
No polar orbital formulas are used in the integration or event time.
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



from scipy.linalg import null_space, block_diag
def cross(x):
    a,b,c=x
    return np.array([[0.,-c,b],[c,0.,-a],[-b,a,0.]])

def run(k):
    R,Y=star(k)
    r0=1.7
    def rhs(t,z):
        x=z[:3]
        r=np.linalg.norm(x)
        if r<2.e-3:
            q=-1./3+(k+1.5)*r*r/30
            h=q*np.eye(3)+(k+1.5)*np.outer(x,x)/15
        else:
            q=Y(r,1)/r
            h=q*np.eye(3)+(-3*q-Y(r)**(k+1.5))*np.outer(x,x)/r**2
        A=z[6:].reshape(6,6)
        return np.r_[z[3:6],q*x,A[3:].ravel(),(h@A[:3]).ravel()]
    def event(t,z):return z[:3]@z[3:6]
    event.direction=-1
    event.terminal=True
    hs=[]
    for j in [0.,1.e-5,1.e-3,.22,.7]:
        x=np.array([r0,0.,0.])
        v=np.array([0.,j/r0,0.])
        assert j*j < -Y(r0,1)*r0**3
        data=np.r_[x,v,np.eye(6).ravel()]
        start=solve_ivp(rhs,(0.,.02),data,method="DOP853",rtol=1.e-10,atol=2.e-14)
        result=solve_ivp(rhs,(.02,60.),start.y[:,-1],events=event,method="DOP853",
                         rtol=1.e-10,atol=2.e-12,max_step=.1)
        assert len(result.t_events[0])==1
        final=result.y_events[0][0]
        matrix=final[6:].reshape(6,6)
        angle=np.arctan2(-final[1],-final[0])
        s,c=np.sin(angle),np.cos(angle)
        A=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        predicted=-block_diag(A,A)
        dI=np.vstack([np.r_[-Y(r0,1)*x/r0,v],np.hstack([-cross(v),cross(x)])])
        tang=null_space(dI)
        diff=np.linalg.norm((matrix-predicted)@tang)
        free=np.linalg.norm(matrix-predicted)
        err=np.linalg.norm(final[:6]-predicted@data[:6])
        assert err<2.e-8 and diff<2.e-7 and free>.1
        if j>0:
            hs.append(angle/j)
            assert 0<angle<pi
        print("k %.5f j %.2g rank %d T %.7f H %s  point %.2e tangent %.2e full %.3g"%
              (k,j,6-tang.shape[1],result.t[-1],("%.7f"%(angle/j)) if j else "radial",err,diff,free))
    assert abs(hs[0]/hs[1]-1)<1.e-4
for k in (1.2,1.5,2.5,3.4):run(k)
print("PASS radial and eccentric returns, fixed-action tangents and full-shear control.")
