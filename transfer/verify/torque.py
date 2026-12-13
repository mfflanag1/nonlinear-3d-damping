"""Check cancellation of a nonspherical spatial gradient on a two-angle
torus by averaging rotated Cartesian orbits. Test a transverse component
and a nongradient for comparison."""
import numpy as np
from scipy.integrate import solve_ivp

def star(k):
    power=k+1.5
    a=1.e-7
    def eq(r,y):
        return [y[1],-2*y[1]/r-y[0]**power]
    sol=solve_ivp(eq,[a,2.5],[1-a*a/6,-a/3],rtol=3.e-14,atol=2.e-16,
                  dense_output=True,method='DOP853',max_step=.012)
    assert sol.success
    return sol.sol


def run(k):
    Y=star(k)
    n=np.array([1.,.7,-.2])
    n/=np.linalg.norm(n)
    u=np.cross(n,[0.,0.,1.])
    u/=np.linalg.norm(u)
    w=np.cross(n,u)
    r,R=.53,1.73
    j=np.sqrt(2*r**2*R**2*(Y(r)[0]-Y(R)[0])/(R**2-r**2))
    def ode(t,z):
        x=z[:3]
        d=np.linalg.norm(x)
        return np.r_[z[3:],x*Y(d)[1]/d]
    def peri(t,z):return np.dot(z[:3],z[3:])
    peri.direction=1
    sol=solve_ivp(ode,[0,18],np.r_[r*u,(j/r)*w],events=peri,
                  dense_output=True,max_step=.07,method="DOP853",
                  rtol=1.e-13,atol=1.e-15)
    T=sol.t_events[0][1]
    x,v=sol.sol(T*np.arange(512)/512).T.reshape(512,2,3).transpose(1,0,2)
    a=2*np.pi*np.arange(128)[:,None,None]/128
    def rot(q):
        return (np.cos(a)*q+np.sin(a)*np.cross(n,q)).reshape(-1,3)
    X,V=rot(x),rot(v)
    # grad W with W=.5 x.Ax + sin(x.d)
    A=np.array([[1.,.3,.1],[.3,2.,.4],[.1,.4,-1.]])
    d=np.array([.4,-1.,1.8])
    grad=X@A+np.cos(X@d)[:,None]*d
    work=np.mean(np.sum(V*grad,axis=1))
    torque=np.mean(np.cross(X,grad),axis=0)
    axial=torque@n
    wrong=np.cross(n,X)
    badwork=np.mean(np.sum(wrong*V,axis=1))
    badaxis=np.mean(np.cross(X,wrong),axis=0)@n
    print("k %.2f work %.2e axial %.2e |torque| %.4f controls %.4f %.4f"%
          (k,work,axial,np.linalg.norm(torque),badwork,badaxis))
    assert max(abs(work),abs(axial))<2e-10
    assert min(abs(badwork),abs(badaxis),np.linalg.norm(torque))>.02
for k in [1.07,1.5,2.7,3.45]:run(k)
print("PASS gradient work and axial cancellation, transverse and curl controls.")
