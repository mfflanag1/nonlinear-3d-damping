"""Test the subtraction of pi and the full-axis tilt at a diameter.
Independently track two revolutions in physical Cartesian time and
compare the derivative of the one- and two-return rotation matrices."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
from star import Star,gauss
def run(k):
    s=Star(k)
    b=.49**2
    one=[]
    two=[]
    for rp in [.022,.0022,.00022]:
        a=rp**2
        E,l=s.constants(a,b)
        j=np.sqrt(l)
        z,q=gauss(90)
        phi=(1+z)*np.pi/2
        u=a+(b-a)*np.sin(phi/2)**2
        # Q(u) from the orbit equation. Q(0) from the divided difference.
        D=2*u*(E-s.U(np.sqrt(u)))-l
        Q=D/((u-a)*(b-u))
        Q0=2*(s.U(np.sqrt(b))-s.U(rp))/(b-a)
        h=np.pi/2*np.dot(q,(1/np.sqrt(Q)-1/np.sqrt(Q0))/u)
        def rhs(t,z):
            r=np.linalg.norm(z[:2])
            return np.r_[z[2:],-s.mass(r)/r**3*z[:2]]
        def apo(t,z):
            return np.dot(z[:2],z[2:])
        apo.direction=-1
        v=j/np.sqrt(b)
        ref=solve_ivp(rhs,[0,2.2*s.period(a,b)], [np.sqrt(b),0.,0.,v],
                     rtol=2e-12,atol=5e-14,method="DOP853",events=apo)
        x,y=ref.y_events[0][-1,:2]
        angle=np.arctan2(y,x)
        assert abs(angle)<np.pi/2
        ratio=angle/(2*j)
        err=abs(ratio/h-1)
        def tilt(n):
            step=v*2e-5
            def R(z):
                axis=np.array([0.,-z,v])/np.hypot(v,z)
                return Rotation.from_rotvec(n*(np.pi+angle/2)*axis).as_matrix()
            return np.linalg.norm((R(step)-R(-step))/(2*step),'fro')/np.sqrt(2)
        one.append(tilt(1))
        two.append(tilt(2))
        print("k %.2f rp %.5f H %.6f flight %.6f tilt %.3f double %.5f"%
              (k,rp,h,ratio,one[-1],two[-1]))
        assert err<1e-5
    assert one[-1]>70*one[0] and max(two)/min(two)<1.15 and min(two)>.1
for k in [1.05,1.5,2.45]:
    run(k)
print("PASS angle subtraction, bounded double return and divergent single tilt.")
