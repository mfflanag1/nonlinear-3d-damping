"""Compare a Cartesian orbit with the action-cycle and turn Jacobian formulas.
Use the frozen Lane-Emden integrator only for the potential and nodal data."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'fast'/'verify'))
from turns import Star
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
import numpy as np

z,weights=leggauss(100)
def measure(star,a,R):
    j,E=star.turns(a,R)
    assert E<0
    def rhs(t,z):
        x,v=z[:2],z[2:4]
        r=np.linalg.norm(x)
        return np.r_[v,-star.mass(r)*x/r**3,v@v,j/r**2]
    def outer(t,z):
        return np.dot(z[:2],z[2:4])
    outer.direction=-1
    outer.terminal=True
    sol=solve_ivp(rhs,(0,90),[a*R,0,0,j/(a*R),0,0],method="DOP853",
                  events=outer,rtol=6e-13,atol=2e-14)
    assert sol.status==1
    half=sol.y[:,-1]
    angle=2*half[5]
    period=2*sol.t[-1]
    # Radial action from an independent one-dimensional integral.
    th=(z+1)*np.pi/2
    r=R*(1+a-(1-a)*np.cos(th))/2
    vr=np.sqrt(2*(E+star.y(r)[0])-j*j/r**2)
    cyc=np.pi*R*(1-a)*weights@(vr*np.sin(th))/2
    err=abs((2*half[4]-j*angle)/cyc-1)
    bad=abs((2*half[4]-j*np.pi)/cyc-1)
    # Vary both turns independently rather than differentiating an implicit root.
    A,B=(a*R)**2,R**2
    def actions(X,Y):
        b,e=star.turns(np.sqrt(X/Y),np.sqrt(Y))
        return np.array([e,b*b])
    def der(dX,dY):
        return (actions(A+dX,B+dY)-actions(A-dX,B-dY))/(2*(dX+dY))
    jac=np.linalg.det(np.column_stack([der(1e-5*A,0),der(0,1e-5*B)]))
    def factor(r,other):
        return (2*(E+star.y(r)[0])+r*star.y(r)[1])/(other-r*r)
    formula=.5*(A-B)*factor(a*R,B)*factor(R,A)
    assert jac<0 and formula<0
    return np.array([err,bad,abs(jac/formula-1),abs(2*jac/formula-1),np.pi/period,angle])
for k in [1.05,2.,3.4]:
    star=Star(k)
    data=[]
    for a,R in [(.09,1.5),(.45,1.8),(.84,2.2)]:
        val=measure(star,a,R)
        h=3.e-4
        slope=(measure(star,a,R+h)-measure(star,a,R-h))/(2*h)
        data.append(np.r_[val[:4],slope[-2:]])
    p=np.array(data)
    print("k=%.2f  cycle err %.3e, pi control %.3e, jac err %.3e, doubled %.3e, max nu' %.3e, min Delta' %.3e" %
          (k,p[:,0].max(),p[:,1].min(),p[:,2].max(),p[:,3].min(),p[:,4].max(),p[:,5].min()))
    assert np.all(p[:,0]<1e-8) and np.all(p[:,1]>1e-3)
    assert np.all(p[:,2]<2e-6) and np.all(p[:,3]>.9)
    assert np.all(p[:,4]<-1e-4) and np.all(p[:,5]>1e-4)
print("PASS Cartesian cycle, turning Jacobian and dilation signs on nine stellar orbits")
