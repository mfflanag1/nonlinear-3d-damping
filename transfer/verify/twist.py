"""Find pericenters from planar integration in a numerically integrated
Lane-Emden potential. No turning-point quadrature is used.
"""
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

def rates(Y,a,b):
    r=np.sqrt(a)
    j=np.sqrt(2*a*b*(Y(r)[0]-Y(np.sqrt(b))[0])/(b-a))
    def ode(t,z):
        x=z[:2]
        d=np.linalg.norm(x)
        return np.r_[z[2:],x*(Y(d)[1]/d)]
    def peri(t,z):return np.dot(z[:2],z[2:])
    peri.direction=1
    traj=solve_ivp(ode,[0,10],[r,0,0,j/r],events=peri,rtol=1e-12,
                   atol=1.e-14,method="DOP853",max_step=.15)
    T=traj.t_events[0][1]
    x=traj.y_events[0][1][:2]
    Delta=np.arctan2(x[1],x[0])%(2*np.pi)
    return np.array([T,Delta])

def run(k):
    Y=star(k)
    w2=1/3
    D=-(k+1.5)/120
    base=np.array([np.pi/np.sqrt(w2),np.pi])
    predicted=-base*D/w2
    A,C=predicted
    a,b=.5,1.
    # Derivatives of a+b and sqrt(ab) along the ray.
    J=np.array([[1.5*A,1.5*A],[C*np.sqrt(b/a)/2,C*np.sqrt(a/b)/2]])
    h=.04
    def diff(e):
        def f(a,b):return rates(Y,e*a,e*b)
        return np.stack([(f(a+h,b)-f(a-h,b)),(f(a,b+h)-f(a,b-h))],axis=1)/(2*h*e)
    j1,j2=diff(.04),diff(.004)
    e1,e2=[np.linalg.norm(q-J)/np.linalg.norm(J) for q in [j1,j2]]
    wrong=J.copy()
    wrong[1]=C
    control=np.linalg.norm(j2[1]-wrong[1])/np.linalg.norm(j2[1])
    print("k %.2f  det observed % .6e  predicted % .6e  errors %.3g %.3g  control %.3g"%
          (k,np.linalg.det(j2),np.linalg.det(J),e1,e2,control))
    assert e2<.01 and e2<.3*e1 and control>.5
    assert abs(np.linalg.det(j2)/np.linalg.det(J)-1)<.02
for k in [1.07,1.5,2.7,3.45]:run(k)
print("PASS two-frequency determinant by Cartesian orbit events and degenerate control.")
