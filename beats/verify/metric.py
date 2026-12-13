"""Stress the proposed bounded symmetrizer, including small eigenvalues and kernel.
The example is a family of finite matrices obeying the two sign block hypotheses."""
import numpy as np
rng=np.random.default_rng(358)
op=lambda m:np.linalg.norm(m,2)
def orth(n):
    return np.linalg.qr(rng.normal(size=(n,n)))[0]
n=7
J=np.diag(np.r_[np.ones(n),-np.ones(n)])
U,V,Q=orth(n),orth(n),orth(n)
def test(l,power):
    # Each sign has one exact null direction and n-1 positive directions.
    t=np.r_[0.,np.geomspace(10.**(-power/2),1,n-1)]
    d=np.r_[t,t]
    rho=.69/(1+l)**2
    W=np.block([[U,np.zeros_like(V)],[np.zeros_like(U),V]])
    C=np.block([[np.eye(n),rho*Q],[rho*Q.T,np.eye(n)]])
    K=W@(d[:,None]*C*d[None,:])@W.T
    vals,B=np.linalg.eigh(K)
    active=vals>1.e-12
    assert active.sum()==2*n-2
    root=(B[:,active]*np.sqrt(vals[active]))@B[:,active].T
    eig,A=np.linalg.eigh(root@J@root)
    good=abs(eig)>1.e-12
    assert good.sum()==2*n-2
    T=(A[:,good].T@root)/np.sqrt(abs(eig[good]))[:,None]
    S=T.T@T+B[:,~active]@B[:,~active].T
    lo,hi=np.linalg.eigvalsh(S)[[0,-1]]
    defect=op(S@J@K-K@J@S)
    bare=op(J@K-K@J)
    limit=np.sqrt((1+rho)/(1-rho))
    print("l %2d span 1e%d S %.7f %.7f defect %.2g bare %.2g"%(l,power,lo,hi,defect,bare))
    assert lo>=1/limit-2e-7 and hi<=limit+2e-7
    assert defect<1.e-9 and defect<bare/10000
    assert op(S-np.eye(2*n))<2.5/(1+l)**2
for l in (0,2,4,10,28):
    for power in (3,7):
        test(l,power)
print("PASS signed symmetry, kernel, small positive eigenvalues and high-degree gain.")
