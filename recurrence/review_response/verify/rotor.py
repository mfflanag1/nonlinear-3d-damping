"""Scattering by a time-dependent noncommuting quadrupole.
No transmitted speed is imposed. Compare to free data and the predicted error."""
import numpy as np
from scipy.integrate import solve_ivp,quad_vec
from scipy.spatial.transform import Rotation
A=np.array([[1.,-.3,.1],[-.3,.4,.8],[.1,.8,-1.4]])
B=np.array([[-.4,.7,.5],[.7,-.3,-.2],[.5,-.2,.7]])
def tide(s):
    return np.exp(-s*s/2)*(A*np.cos(.8*s)+B*np.sin(1.1*s))
g=Rotation.from_rotvec([.55,.28,.66]).as_matrix()
u,v,n=g.T
p=np.array([-2.3,-.7,-.05,0.,.07,.56,1.8,5.,12.,30.,60.])[:,None]
def pos(t):
    return np.cos(p*t)*u+np.sin(p*t)*v
def tau(s,q):
    return -np.cross(q,q@tide(s))
T=8.
def free(s):
    return tau(s,pos(s))
born=quad_vec(free,-T,T,epsabs=1.e-11)[0]
initial=np.c_[pos(-T),p*n]
def scatter(h):
    def rhs(s,z):
        q,P=np.split(z.reshape(-1,6),2,axis=1)
        return np.c_[np.cross(P,q),h*tau(s,q)].ravel()
    sol=solve_ivp(rhs,[-T,T],initial.ravel(),method="DOP853",rtol=2.e-10,atol=1.e-12)
    assert sol.success
    q,P=np.split(sol.y[:,-1].reshape(-1,6),2,axis=1)
    assert np.max(abs((q*P).sum(axis=1)))<1.e-6
    return q,P
errs=[]
for h in [.008,.004,.002]:
    q,P=scatter(h)
    d=P-p*n
    out=np.linalg.norm(P,axis=1)
    energy=(out**2-p[:,0]**2)/2
    predicted=h*p[:,0]*(born@n)
    errs.append(np.linalg.norm(energy-predicted))
    print("strength %.3g Born error %.3e rest kick %.3e transverse kick at p=60 %.3e"%
          (h,errs[-1],out[3],np.linalg.norm(d[-1]-n*(d[-1]@n))))
    assert np.linalg.norm(energy+predicted)>25*errs[-1]
    assert out[3]>.2*h and np.linalg.norm(d[-1]-n*(d[-1]@n))>.1*h
    assert np.max(abs(d-h*born))<30*h*h
assert np.all(np.abs(np.log2(np.array(errs[:-1])/errs[1:])-2)<.09)
# Torque mean across a circle stays transverse even at high speed.
grid=np.linspace(0,2*np.pi,129)[:-1,None]
q=np.cos(grid)*u+np.sin(grid)*v
mean=quad_vec(lambda s:tau(s,q).mean(axis=0),-T,T)[0]
assert abs(mean@n)<1.e-12 and np.linalg.norm(mean-born[-1])<1.e-9
print("PASS nontransparent pulse, nonzero transverse mean %.5f, wrong sign rejected"%np.linalg.norm(mean))
