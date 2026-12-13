"""Three-action test of the nonlinear plane equation. Uses direct angular collocation,
not the normal form. The two positive radial matrices below are a model, not
a numerical solution of the six-dimensional stellar equation."""
import numpy as np
from scipy.special import lpmv,roots_legendre
from scipy.integrate import solve_ivp
from math import factorial
lmax=5
z,w=roots_legendre(12)
theta=2*np.pi*np.arange(24)/24
w=np.repeat(w/(2*len(theta)),len(theta))
theta,z=[v.ravel() for v in np.meshgrid(theta,z)]
Y=[]; Z=[]; P=[]; ix=[]
for l in range(1,lmax+1):
    for m in range(-l,l+1):
        n=abs(m)
        v=lpmv(n,l,z)
        a=np.sqrt((2*l+1)*(2 if n else 1)*factorial(l-n)/factorial(l+n))
        trig=np.cos(n*theta) if m>=0 else np.sin(n*theta)
        Y.append(a*v*trig)
        Z.append(a*(l*z*v-(l+n)*lpmv(n,l-1,z))/(z*z-1)*trig)
        P.append(a*v*n*(-np.sin(n*theta) if m>=0 else np.cos(n*theta)))
        ix.append((l,m))
Y,Z,P=[np.array(v) for v in (Y,Z,P)]
proj=w[:,None]*Y.T
assert np.linalg.norm(Y@proj-np.eye(len(ix)))<1e-10
j=np.array([.8,1.1,np.sqrt(.8**2+1.1**2)])[:,None]
sign=np.array([1.,1.,-1.])[:,None]
assert abs(np.sum(j*j*sign))<1e-12
K2=np.array([[.66,.12,.032],[.12,.53,.054],[.032,.054,.103]])
K4=np.array([[.12,.008,.003],[.008,.09,.005],[.003,.005,.021]])
K=np.array([K2 if l==2 else K4 if l==4 else np.zeros((3,3)) for l,m in ix])
apply=lambda u: np.einsum('jab,bj->aj',K,u)
freq,E=np.linalg.eig(sign*K2)
order=np.argsort(freq)
assert freq[order[0]]<0 and freq[order[1]]>0
freq=freq[order[1:]]
E=E[:,order[1:]]
Pinv=np.linalg.pinv(K2@E)
assert np.linalg.norm(E.T@E-np.eye(2))>.001
c=ix.index((2,2)); s=ix.index((2,-2))
def waves_at(ang):
    b=np.zeros((3,len(ix)))
    b[:,c]=E@np.cos(2*ang)
    b[:,s]=E@np.sin(2*ang)
    return b
def bracket(u,v):
    return ((u@P)*(v@Z)-(u@Z)*(v@P))@proj/j
def rhs(t,vec):
    u=vec.reshape(3,-1)
    v=apply(u)
    return (-sign*((v@P)@proj)+bracket(u,v)).ravel()
# Opposite frequencies, with a sign-flip control in one slot.
a=np.zeros((3,len(ix)),complex)
a[:,c]=E[:,1]
a[:,s]=1j*E[:,1]
v=bracket(a,apply(a.conj()))
h=bracket(a.conj(),apply(a))
# The reverse coupling from a static odd vector to the resonant output survives.
o=np.zeros_like(a); o[:,ix.index((1,0))]=[1,0,0]
reverse=abs(np.vdot(a*sign,bracket(o,apply(a))))
print("opposite %.2g sign control %.6g reverse %.6g"%(np.linalg.norm(v+h),np.linalg.norm(v-h),reverse))
assert np.linalg.norm(v+h)<1e-11 and np.linalg.norm(v-h)>1 and reverse>.3
# Compute the cubic rotation corrections by an independent angular quadrature.
left=(sign*E).T
left=left/np.diag(left@E)[:,None]
assert np.linalg.norm(left@E-np.eye(2))<1.e-10
test=waves_at(np.array([0.,np.pi/4]))
src=bracket(test,apply(test))
def second(ang):
    return src*(1-np.cos(2*np.diff(ang)[0]))/(2*np.diff(freq)[0])
shifts=[]
for a in np.pi*np.arange(10)/10:
    for b in np.pi*np.arange(10)/10:
        ang=np.array([a,b])
        first=waves_at(ang)
        h=bracket(second(ang),apply(first))
        shifts.append((np.cos(2*ang)*(left@h[:,s])-np.sin(2*ang)*(left@h[:,c]))/2)
shift=np.mean(shifts,axis=0)
print("cubic shifts %.8f %.8f"%tuple(shift))
# Check that the zonal observable on each action has no variation through order three.
north=(j*sign).ravel()
def casimir(u):
    y=z[None,:]+(u@Y)/north[:,None]
    return ((y**2/2-y**4/4)@w)*north
def trial(d):
    ang=np.array([.4,.8])
    change=casimir(d*waves_at(ang)+d*d*second(ang))-casimir(d*waves_at(np.zeros(2)))
    bare=casimir(d*waves_at(ang))-casimir(d*waves_at(np.zeros(2)))
    return np.linalg.norm(change),np.linalg.norm(bare)
ratios=np.array(trial(.04))/trial(.02)
print("halving ratios, corrected %.5f bare %.5f"%tuple(ratios))
assert 14<ratios[0]<18 and 3.7<ratios[1]<4.3
def run(delta):
    speeds=freq+delta**2*shift
    period=np.pi/np.diff(speeds)[0]
    tmax=.09*delta**(-2)
    times=np.linspace(0,tmax,1251)
    init=delta*waves_at(np.zeros(2)).ravel()
    sol=solve_ivp(rhs,[0,tmax],init,method='DOP853',atol=2e-13,rtol=3e-11,t_eval=times)
    assert sol.success
    state=sol.y.T.reshape(len(times),3,-1)
    waves=np.stack([waves_at(t*speeds) for t in times])
    err=np.linalg.norm(state-delta*waves,axis=(1,2)).max()
    y0=np.zeros_like(state[0])
    y0[:,ix.index((1,0))]=(j*sign).ravel()/np.sqrt(3)
    mass=np.linalg.norm(state+y0[None,:,:],axis=2)
    conservation=np.max(np.abs(mass/mass[0]-1))
    cc=(state[:,:,c]+1j*state[:,:,s])@K2@Pinv.T/delta
    shape=(cc[:,0]*cc[:,1].conj()).real
    expected=np.cos(2*times*np.diff(speeds)[0])
    defect=max(abs(shape-expected))
    unshifted=max(abs(shape-np.cos(2*times*np.diff(freq)[0])))
    print("delta %.4f beats %.3f norm drift %.2g wave error %.5g shape error %.5g unshifted %.5g"%
          (delta,tmax/period,conservation,err,defect,unshifted))
    assert conservation<1.e-7 and min(shape)<-.7 and max(shape)>.9
    return err/delta,defect,unshifted
trials=[run(d) for d in (.04,.02,.01)]
assert trials[-1][0]<trials[0][0] and trials[-1][1]<trials[0][1]
assert trials[-1][1]<trials[-1][2]/2
print("PASS angular collocation, Casimir, opposite-frequency and corrected beat tests.")
