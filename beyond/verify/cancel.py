"""Use an exactly oscillatory Hamiltonian transport model with all modes retained.
Test the commutation mechanism in a non-diagonal interaction matrix."""
import numpy as np
from scipy.linalg import eigh,block_diag,expm
rng=np.random.default_rng(815)
J=np.array([[0.,-1.],[1.,0.]])
D=block_diag(*(j*J for j in range(1,9)))
X=block_diag(*(j**2*J for j in range(1,9)))
M=rng.normal(size=(16,16))
P=-.58*(M.T@M)/np.linalg.norm(M,2)**2
eig,R=eigh(np.eye(16)+P)
S=(R*np.sqrt(eig))@R.T
A=-D@(np.eye(16)+P)
f,V=eigh(1j*S@D@S)
H=np.linalg.solve(S,V)
assert np.linalg.norm(A@H-H*(1j*f))<2e-12
Y=X.copy()
Y[[0,5]]=Y[[5,0]]
Y[:,[0,5]]=Y[:,[5,0]]
def terms(W):
    return np.array([(h.T@W@P@h.conj()).real for h in H.T])
assert np.linalg.norm(D@X-X@D)==0
for step in (1.,.013,.0001):
    xf=(expm(step*X)-expm(-step*X))/(2*step)
    wrong=(expm(step*Y)-expm(-step*Y))/(2*step)
    err=max(abs(terms(xf)))
    control=max(abs(terms(wrong)))
    print("step %.5g pairs residual %.3g noncommuting control %.6g"%(step,err,control))
    assert err<1e-9 and control>1e-3
z=rng.normal(size=16)
a=np.linalg.solve(H,z)
kernel=np.outer(a,a)*(H.T@X@P@H)
ws=f[:,None]+f[None,:]
def average(T):
    return abs(np.sum(kernel*np.sinc(T*ws/2/np.pi)*np.exp(.5j*T*ws)))
for T in (1,100,10000):
    print("T %d mean %.8g"%(T,average(T)))
assert average(10000)<.005*average(1)
print("PASS paired atoms, mixed-state time averages and skew noncommuting control.")
