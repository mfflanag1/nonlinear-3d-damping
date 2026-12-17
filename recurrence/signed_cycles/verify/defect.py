"""A finite conservative transport with signed phase changes at jumps.
Compare the maximal fully passive subpopulation against a flow LP.
Also test the total jump cost and the failure of checks on single joins.
"""
import numpy as np
from scipy.optimize import linprog,OptimizeWarning
from warnings import filterwarnings
filterwarnings('ignore',message='Unrecognized options detected.*threads.*',category=OptimizeWarning)
from scipy.sparse import lil_matrix
rng=np.random.default_rng(4692)
r=8
w=6
m=r*w
n=13
U=rng.uniform(.8,1.2,m)
snap=[U]
perm=[]
jump=0.
for i in range(n):
    p=rng.permutation(m)
    perm.append(p)
    free=snap[-1][p]
    g=free.reshape(r,w).copy()
    # swap two velocities of equal kinetic energy in one spatial cell.
    j=i%r
    g[j,0],g[j,-1]=g[j,-1],g[j,0]
    snap.append(g.ravel())
    assert np.allclose(g.sum(1),free.reshape(r,w).sum(1))
    jump+=sum(abs(snap[-1]-free))
snap=np.array(snap)
# Direct minimization along the labels.
mapping=np.arange(m)
keep=snap[0].copy()
for i,p in enumerate(perm):
    mapping=mapping[p]
    keep[mapping]=np.minimum(keep[mapping],snap[i+1])
# Independently solve for a subpopulation, keeping all snapshots as variables.
A=lil_matrix((m*n,m*(n+1)))
for i,p in enumerate(perm):
    for j in range(m):
        A[i*m+j,(i+1)*m+j]=1
        A[i*m+j,i*m+p[j]]=-1
c=np.zeros(A.shape[1])
c[:m]=-1
q=linprog(c,A_eq=A.tocsr(),b_eq=np.zeros(m*n),
          bounds=np.column_stack([np.zeros(snap.size),snap.ravel()]),
          method="highs",options={"presolve":True,"threads":1})
loss=sum(snap[0])-sum(keep)
print("sum jumps %.8f passive mass %.8f convex optimum %.8f loss %.8f"%(jump,sum(keep),-q.fun,loss))
assert q.success and abs(sum(keep)+q.fun)<1.e-9 and .02<loss<=jump/2+1.e-10
# Pointwise minimum at fixed grid sites loses mass relative to the optimum.
bad=np.min(snap,axis=0)
wrong=0.
for i,p in enumerate(perm):
    bad=bad[p]
    wrong=max(wrong,np.max(bad-snap[i+1]))
assert sum(keep)-sum(bad)>1.
endpoint=snap[0].copy()
endpoint[mapping]=np.minimum(endpoint[mapping],snap[-1])
assert sum(endpoint)>sum(keep)+.01
# Count the same transported deficit once on each block, not once per reading.
print("fixed-site mass loss vs optimum %.8f  endpoints exceed optimum %.8f"%(sum(keep)-sum(bad),sum(endpoint)-sum(keep)))
for k in [5,8,12]:
    d=2.**(-k)
    N=2**(2*k)
    # Distinct altered labels lie in d^3-volume at each of N jumps.
    largest=d**3
    total=N*largest
    assert total==d and largest<.01*total
    # Dyadic geometric tail for the rolling pulse schedule.
    masses=np.array([2.**(-i/2)*d for i in range(36)])
    assert 3.4<masses.sum()/d<3.42
    print("d %.8f cumulative / largest %.0f multiscale / d %.7f"%(d,total/largest,masses.sum()/d))
print("PASS passive mass by independent transport LP, mismatch and accumulation controls")
