"""Check cancellation on coupled stable Hamiltonian systems, not a Vlasov discretization."""
import numpy as np
from scipy.linalg import block_diag,schur,norm
rng=np.random.default_rng(91357)
J=np.array([[0.,-1.],[1.,0.]])
for tiny in [1.e-1,1.e-3,1.e-5]:
    freq=[0.,tiny,.7,.7,1.3,2.]
    p=np.diag(np.repeat([1.4,.65,1.7,1.7,.4,.92],2))
    n=len(p)
    I=np.eye(n)
    D=block_diag(*[f*J for f in freq])
    P=np.diag([1.,1.]+[0.]*(n-2))
    X=block_diag(*[f*J for f in rng.normal(size=len(freq))])
    # Mix a pair of equally fast planes. Commutes with D and p.
    X[4:6,6:8]=np.eye(2)
    X[6:8,4:6]=-np.eye(2)
    assert norm(X@D-D@X)<1.e-13 and norm(p@X-X@p)<1.e-13
    R=rng.normal(size=(n,n))
    U=-(R.T@R)
    U*=.45/norm(U,2)
    A=-D@(I+p@U)
    # Build actual oscillating pairs by conjugating the energy form to identity.
    H=np.linalg.inv(p)+U
    S=np.linalg.cholesky(H).T
    O=S@A@np.linalg.inv(S)
    assert norm(O+O.T)<1.e-13
    tri,Q=schur(O,output="real")
    fast=[]
    j=0
    while j<n:
        if j+1<n and abs(tri[j+1,j])>1.e-10:
            fast.append(np.linalg.solve(S,Q[:,j:j+2]))
            j+=2
        else:j+=1
    assert len(fast)==5
    q=P@rng.normal(size=n)
    h=np.linalg.solve(I+(I-P)@p@U,q)
    C=np.outer(h,h)
    for pair in fast:
        C+=rng.uniform(.2,2)*pair@pair.T
    assert norm(C@P-np.outer(h,q))<3.e-9
    assert norm(A@C+C@A.T)<2.e-12
    pred=q@X@U@h
    measured=np.trace(X@U@C)
    assert abs(pred)>1.e-5 and abs(measured-pred)<2.e-10
    # Check cancellation on individual absolute-frequency bands separately.
    bands=[]
    for f in sorted(set(freq)-{0.}):
        chi=np.diag(np.repeat(np.array(freq)==f,2))
        bands.append(abs(np.trace(chi@X@U@C)))
    assert max(bands)<3.e-10
    wrong=X.copy()
    wrong[8,10]+=1;wrong[10,8]-=1
    noncomm=abs(np.trace((I-P)@wrong@U@C))
    unsteady=abs(np.trace((I-P)@X@U@(C+np.outer(fast[0][:,0],fast[0][:,0]))))
    assert min(noncomm,unsteady)>1.e-6
    print("small=%.0e   slow=%+.8e   worst band=%.2e   controls=%.3e %.3e"%
           (tiny,pred,max(bands),noncomm,unsteady))
print("PASS stationary covariance, spectral bands, noncommutation and nonstationary controls.")
