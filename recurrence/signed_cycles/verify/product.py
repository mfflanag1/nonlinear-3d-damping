"""Signed products on a single trapped rectangle. Project by an integral kernel
in two scaled variables, retaining both angular bands. This is a compression
to one initial square, not the full trace identity of the manuscript.
"""
import numpy as np
from scipy.special import roots_legendre
from itertools import permutations
def project(M,delta,pref):
    q,p=M@delta
    fq=(np.sinc(q/np.pi)-.35*np.sinc(.35*q/np.pi))/.65
    return pref*(fq*np.sinc(p/np.pi)).reshape(pref.shape)
def run(n,force):
    x,w=roots_legendre(n)
    g=np.array(np.meshgrid(.5*x,.5*x)).reshape(2,-1)
    delta=(g[:,:,None]-g[:,None,:]).reshape(2,-1)
    weights=np.sqrt(.25*np.outer(w,w).ravel())
    pref=np.outer(weights,weights)
    step=.34
    S=np.array([[1.,step],[0.,1.]])
    K=np.array([[1.,0.],[-force*step,1.]])
    mat=S@K
    vec=[]
    for i in range(5):
        J=0.
        for j in [0,2,4]:
            U=np.linalg.matrix_power(mat,15*i+j)
            J=J+project(U,delta,pref)/3.
        vec.append(J)
    Z=np.sum(np.linalg.eigvalsh(sum(vec)/len(vec))**5)
    terms=[np.trace(np.linalg.multi_dot([vec[x] for x in (0,)+perm])) for perm in permutations((1,2,3,4))]
    return np.array([Z,np.mean(terms),min(terms),max(terms)])
for force in [0.,1.]:
    a=run(10,force)
    b=run(15,force)
    print("force",force,"moment and distinct mean min max",np.round(b,8),"refine %.2g"%max(abs(a-b)))
    assert max(abs(a-b))<1.e-4
    if force==0: free=b
    else: trapped=b
assert free[1]<trapped[1]*.05 and trapped[2]>.6 and free[3]-free[2]>.00001
print("PASS signed fivefold product, both angular signs and vanishing-force control")
