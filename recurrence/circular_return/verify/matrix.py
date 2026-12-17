"""Dissipative multiple shifts with noncommuting real and imaginary parts."""
import numpy as np
from scipy.linalg import null_space
from numpy.linalg import norm, solve, eigvalsh

rng=np.random.default_rng(1988)
# Two linear channels B, three strongly mixed second-shift modes U,
# one damped second mode H, another shift F and a complement Q.
m=8
g=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
rot,_=np.linalg.qr(g[2:5,2:5])
T=np.eye(m,dtype=complex)
T[2:5,2:5]=rot
def compress(M,keep):
    n=M.shape[0]
    L=np.eye(n,dtype=complex)[:,keep]
    drop=np.delete(np.arange(n),keep)
    L[drop]=-solve(M[np.ix_(drop,drop)],M[np.ix_(drop,keep)])
    return (M@L)[keep],L

def form(e):
    A=np.diag([0.,0.,0.,0.,0.,.5*e**2,e,1.])
    A=A.astype(complex)
    A[0,2]=(.72+1.15j)*e**2
    A[1,2]=(.51-.36j)*e**2
    A[0,5]=e**2
    A[1,6]=.13j*e**1.5
    A[0,4]=.82*e**2.5
    A[2,5]=.9*e**2.5
    A[2:5,6:8]=g[2:5,6:8]*[e**2,e**2]
    A=A+np.triu(A,1).conj().T
    R=np.diag([e**1.5,2*e**1.5,0.,e**2.5,0.,e**2,0.,.1])+np.eye(m)*e**3
    return T.conj().T@(A-1j*R)@T

inv=[]
for p in (9,13,17,21):
    e=2.**(-p)
    M=form(e)
    S,L=compress(M,[2,3,4])
    _,Lm=compress(M.conj().T,[2,3,4])
    assert norm(L.conj().T@M@L-S)<1e-9*norm(S)
    assert norm(Lm.conj().T@M@Lm-S)<1e-9*norm(S)
    f=g[:,1]
    x=solve(M,f)
    assert norm(S@x[2:5]-Lm.conj().T@f)<1.e-6
    # Recover the surviving line by eliminating the second jet and B couplings.
    C=M[:2,2:5]/e**2
    J=rot[1,:]
    n=null_space(np.vstack([C[0],J]))[:,0]
    # One finite-epsilon B entry differs by O(sqrt(e)).
    assert norm(C@n)<2*np.sqrt(e)
    W=(S.conj().T-S)/(2j)
    lo,middle,top=eigvalsh(W)
    print('e 2^-%d  normalized dissipation %.6f %.6f %.6f  residual %.6f' %
          (p,lo/e**3,middle/e**2.5,top/e**2.5,norm(S@n)/e**3))
    assert lo>=.999*e**3 and norm(S@n)<30*e**3
    assert norm(S@rot[0,:].conj())>.3*e**2.5
    assert norm(S@rot[1,:].conj())>.5*e**2.5
    inv.append((lo,middle,top))
    # Dropping B elimination loses one source of damping.
    bad,_=compress(M[2:,2:],[0,1,2])
    blind=rot[0,:].conj()
    assert abs(np.vdot(blind,(bad-S)@blind).imag)>.3*e**2.5
assert max(abs(np.log2(np.array(inv[-2])/inv[-1])/4-[3,2.5,2.5]))<.02
print('PASS two-sided Schur lifts and mixed dark space, omitted feedback rejected')
