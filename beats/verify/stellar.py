"""Dynamics with a stellar response sampled at nine actions. Uses q divided by
the patch weight and by j. All three groups retain their own velocities.
A truncated equation for planes, with no claim of a VP simulation."""
from spectrum import grid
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
blocks,D,sig=grid(1.5,30,model=True)
sign=sig[:,None]
dim=len(sig)
assert abs(sum(sig*D**2))<1.e-12*sum(D**2)
j=np.ones((dim,1))
# D_i = sqrt(action weight) * angular momentum. The equation is now for u_i/j_i.
def physical(K):
    return K*D[None,:]/D[:,None]
K=np.array([physical(blocks[l]) if l in blocks else np.zeros((dim,dim)) for l,m in ix])
apply=lambda u: np.einsum('jab,bj->aj',K,u)
K2=physical(blocks[2])
freq,E=np.linalg.eig(sign*blocks[2])
a=np.argsort(freq.real)[-2:]
freq=freq[a].real
E=E[:,a].real/D[:,None]
E/=np.max(abs(E),axis=0)
assert np.linalg.norm(sign*K2@E-E*freq)<1.e-9
print('wave condition %.4g'%np.linalg.cond(K2@E))
Pinv=np.linalg.pinv(K2@E)
c=ix.index((2,2)); s=ix.index((2,-2))
def waves_at(ang):
    b=np.zeros((dim,len(ix)))
    b[:,c]=E@np.cos(2*ang)
    b[:,s]=E@np.sin(2*ang)
    return b
def bracket(u,v):
    return ((u@P)*(v@Z)-(u@Z)*(v@P))@proj/j
def rhs(t,vec):
    u=vec.reshape(dim,-1)
    v=apply(u)
    return (-sign*((v@P)@proj)+bracket(u,v)).ravel()
# Compute the cubic rotation corrections by an independent angular quadrature.
left=(D[:,None]**2*sign*E).T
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
def run(delta):
    speeds=freq+delta**2*shift
    period=np.pi/np.diff(speeds)[0]
    tmax=2.1*delta**(-2)
    times=np.linspace(0,tmax,1251)
    init=delta*waves_at(np.zeros(2)).ravel()
    sol=solve_ivp(rhs,[0,tmax],init,method='DOP853',atol=1e-12,rtol=2e-10,t_eval=times)
    assert sol.success
    state=sol.y.T.reshape(len(times),dim,-1)
    waves=np.stack([waves_at(t*speeds) for t in times])
    err=np.linalg.norm(state-delta*waves,axis=(1,2)).max()
    y0=np.zeros_like(state[0])
    y0[:,ix.index((1,0))]=(j*sign).ravel()/np.sqrt(3)
    mass=np.linalg.norm(state+y0[None,:,:],axis=2)
    conservation=np.max(np.abs(mass/mass[0]-1))
    cc=(state[:,:,c]+1j*state[:,:,s])@K2.T@Pinv.T/delta
    assert max(abs(cc[0]-1))<1.e-10
    wrong=(state[0,:,c]@K2@Pinv.T)/delta
    assert max(abs(wrong-1))>1.
    shape=(cc[:,0]*cc[:,1].conj()).real
    expected=np.cos(2*times*np.diff(speeds)[0])
    defect=max(abs(shape-expected))
    unshifted=max(abs(shape-np.cos(2*times*np.diff(freq)[0])))
    print("delta %.4f beats %.3f norm drift %.2g wave error %.5g shape error %.5g unshifted %.5g"%
          (delta,tmax/period,conservation,err,defect,unshifted))
    assert conservation<1.e-7 and min(shape)<-.7 and max(shape)>.9
    return err/delta,defect,unshifted
trials=[run(d) for d in (.018,.012,.008)]
assert trials[-1][0]<trials[0][0] and trials[-1][1]<trials[0][1]
assert trials[-1][1]<trials[-1][2]/2
print("PASS coupled stellar plane evolution with nine action samples.")
