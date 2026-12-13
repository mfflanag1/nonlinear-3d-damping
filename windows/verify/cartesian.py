"""3D Cartesian variations over many radial returns. Compare an
integrated 6x6 fundamental matrix with the independently differentiated
one-period rotation, including tilt of the normal and the time correction."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from star import Star
norm=np.linalg.norm

def run(k):
    s=Star(k)
    r=np.linspace(.00001,1.4,24001)
    c=CubicSpline(np.r_[0.,r],np.r_[-4*np.pi*s.rho(0.)/3.,-s.mass(r)/r**3])
    def field(z):
        x,v=z[:3],z[3:]
        return np.r_[v,c(norm(x))*x]
    def rhs(t,y):
        x=y[:3]
        r=norm(x)
        J=y[6:].reshape(6,6)
        A=c(r)*np.eye(3)+c(r,1)/r*np.outer(x,x)
        return np.r_[field(y[:6]),J[3:].ravel(),(A@J[:3]).ravel()]
    def turn(t,y):
        return y[:3]@y[3:6]
    turn.direction=1
    # Deliberately oblique plane. Start at pericentre.
    X=np.array([1.,-1.,1.])/np.sqrt(3.)
    Y=np.array([1.,0.,-1.])/np.sqrt(2.)
    N=np.cross(X,Y)
    for rp,ra in [(.001,.45),(.032,.5),(.271,.272)]:
        e,l=s.constants(rp**2,ra**2)
        T=s.period(rp**2,ra**2,128)
        z=np.r_[rp*X,np.sqrt(l)/rp*Y]
        sol=solve_ivp(rhs,[0,16.3*T],np.r_[z,np.eye(6).ravel()],
                     events=turn,rtol=2.e-11,atol=5e-13,method="DOP853")
        times=sol.t_events[0]
        first=np.argmin(abs(times-T))
        p=sol.y_events[0][first]
        assert abs(times[first]/T-1)<2e-6
        # Differentiate period via a transverse apsis return, whose
        # time shifts for arbitrary starting phase must be subtracted.
        Z=p[:6]
        J=p[6:].reshape(6,6)
        grad=lambda z:np.r_[z[3:],z[:3]]
        dT=(grad(z)-grad(Z)@J)/(grad(Z)@field(Z))
        Jret=J+np.outer(field(Z),dT)
        ang=np.arctan2(Y@Z[:3],X@Z[:3])
        cross=lambda n,u:np.cross(n,u.reshape(2,3)).ravel()
        def rot(t,u):
            return np.cos(t)*u+np.sin(t)*cross(N,u)
        def mat(m,tilt=True,clock=True):
            F=field(rot(m*ang,z))
            ans=[]
            for j in range(6):
                h=np.eye(6)[:,j]
                dL=np.cross(h[:3],z[3:])+np.cross(z[:3],h[3:])
                dn=(dL-N*(N@dL))/np.sqrt(l)
                da=cross(N,Z)@(Jret@h-rot(ang,h))/(z@z)
                out=rot(m*ang,h)+m*da*cross(N,rot(m*ang,z))
                if tilt: out+=np.sin(m*ang)*cross(dn,z)
                if clock: out-=m*dT[j]*F
                ans.append(out)
            return np.array(ans).T
        j=first+15
        assert abs(times[j]/T-16)<1e-5
        ref=sol.y_events[0][j,6:].reshape(6,6)
        err=lambda a:norm(a-ref)/norm(ref)
        good=err(mat(16))
        no_tilt=err(mat(16,False))
        no_clock=err(mat(16,True,False))
        print("k %.2f rp %.3f 16 returns err %.2g no-tilt %.3g no-clock %.3g norm/m %.5g"%
              (k,rp,good,no_tilt,no_clock,norm(ref)/16))
        assert good<1e-5 and min(no_tilt,no_clock)>max(2e-5,good*25)
for k in [1.05,1.5,2.45]:
    run(k)
print("PASS Cartesian derivative, nearly radial and nearly circular, both controls.")
