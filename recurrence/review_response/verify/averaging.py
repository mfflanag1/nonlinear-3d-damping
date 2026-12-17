"""A nearly radial stellar particle under a genuinely 3D imposed tide.
Compare the full trajectory to an averaged rotor and to a frozen plane."""
from flow import Star,np,solve,solve_ivp
from scipy.spatial.transform import Rotation
star=Star(1.45)
R=1.85
u,v,n=Rotation.from_rotvec([.55,.28,.66]).as_matrix().T
A=np.array([[1.,-.3,.1],[-.3,.4,.8],[.1,.8,-1.4]])
B=np.array([[-.4,.7,.5],[.7,-.3,-.2],[.5,-.2,.7]])
def tide(s):
    return .28*np.exp(-(s-2)**2)*(A*np.cos(.8*s)+B*np.sin(1.1*s))

def peri(j):
    def rhs(t,z):
        r=np.hypot(*z[:2])
        return [*z[2:4],*(-star.terms(r)[0]*z[:2]),r*r]
    def apo(t,z): return z[:2]@z[2:4]
    apo.direction=-1
    apo.terminal=True
    y=solve(rhs,[R,0,0,j/R,0],[.2])[0]
    sol=solve_ivp(rhs,[.2,50],y,method="DOP853",events=apo,rtol=1e-12,atol=1e-14)
    x,y,_,_,avg=sol.y[:,-1]
    assert sol.status==1 and abs(np.hypot(x,y)-R)<1e-8
    return np.arctan2(-y,-x)/sol.t[-1]/j,avg/sol.t[-1]
a,r2=peri(1.e-4)
assert abs(a-peri(2.e-4)[0])<1.e-6
print("apsidal slope %.7f mean square radius %.7f"%(a,r2))
def torque(s,x):
    b=tide(s)@x
    return np.array([b[1]*x[2]-b[2]*x[1],b[2]*x[0]-b[0]*x[2],b[0]*x[1]-b[1]*x[0]])
times=np.linspace(0,6,121)
for p in [0.,.38]:
    def sphere(s,z):
        return np.r_[a*np.cross(z[3:],z[:3]),r2*torque(s,z[:3])]
    approx=solve(sphere,np.r_[u,p*n],times)[:,3:]
    control=np.linalg.norm(approx[-1]-n*(approx[-1]@n))
    errors=[]
    for d in [.04,.02,.01,.005]:
        def rhs(t,z):
            x=z[:3]
            dy=np.empty(6)
            dy[:3]=z[3:]
            dy[3:]=-star.terms(np.linalg.norm(x))[0]*x-d*d*(tide(d*t)@x)
            return dy
        y=solve(rhs,np.r_[R*u,d*p/R*v],times/d,tol=3e-11)
        true=np.cross(y[:,:3],y[:,3:])/d
        errors.append(np.linalg.norm(true-approx,axis=1).max())
    print("incoming p %.2f max errors"%p,*(("%.3e"%v) for v in errors),
          "fixed-plane target error %.3e"%control)
    assert errors[-1]<.22*errors[0] and errors[-1]<.1*control
print("PASS through an initially exact diameter and a tilted tube, frozen normal rejected")
