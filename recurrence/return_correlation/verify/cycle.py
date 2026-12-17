"""Finite-slice analogue. Construct transport, projections and cycle independently.
The free integer shears are exact torus maps. No particle interpretation for the folded control.
"""
import numpy as np

n=17
grid=np.arange(n)
c,t=np.meshgrid(grid,grid,indexing="ij")
x,th=c.ravel(),t.ravel()
chi=.7+.3*np.cos(2*np.pi*x/n)
# Symmetric Fourier rectangle with zero angular mode excluded.
m=np.arange(-2,3)
j=np.array([-4,-3,3,4])
vectors=np.array([np.exp(2j*np.pi*(a*x+b*th)/n)/n for a in m for b in j])
P=vectors.conj().T@vectors
assert np.linalg.norm(P@P-P)<1.e-12
def check(times,kick,weight):
    # Form the normal operator and an independent pair kernel.
    A=np.zeros(P.shape,complex)
    K=np.zeros(P.shape)
    for s,q in zip(times,weight):
        d=(x+kick*(s//2)*((th+x*(s//2))**2))%n
        g=(th+x*(s//2)+d*(s-s//2))%n
        perm=d*n+g
        assert len(set(perm))==n*n
        op=(P*chi)[ :,perm]
        A+=q*(op.conj().T@op)
        dx=d[:,None]-d[None,:]
        dy=g[:,None]-g[None,:]
        u=np.sum(np.cos(2*np.pi*dx[:,:,None]*m/n),axis=2)
        v=np.sum(np.cos(2*np.pi*dy[:,:,None]*j/n),axis=2)
        K+=q*chi[perm,None]*chi[None,perm]*u*v/n**2
    assert np.max(abs(A-K))<2.e-14
    eig=np.linalg.eigvalsh(A)
    truth=np.sum(eig**5)
    # Close five links in configuration space. Compare entrywise absolute kernels.
    def cycle(M):
        M2=M@M
        return np.sum((M2@M2)*M.T)
    signed=cycle(K)
    lost=cycle(abs(K))
    assert abs(truth-signed)<2.e-12
    assert truth<=1.00000001*eig[-1]**4*eig.sum()
    assert abs(eig.sum()-len(m)*len(j)*np.mean(chi**2))<1.e-11
    print("times",len(times),"fold",kick,"lambda %.6f trace5 %.8f abs-cycle %.7f rank>.3 %d"%
          (eig[-1],signed,lost,(eig>.3).sum()))
    assert lost>1.12*signed
    return eig[-1],truth
uniform=lambda n:np.ones(n)/n
focus=check([0],0,uniform(1))
free=check(range(n),0,uniform(n))
bent=check(range(n),1,uniform(n))
# Averaging several horizons differs from replacing them by the maximum.
mix=check(range(n),0,.5*uniform(n)+.5*np.r_[uniform(4),np.zeros(n-4)])
# Over a complete period all 17 shifted x-frequencies are equally represented.
expected=len(j)*(len(m)/n)**5*np.sum((.7+.3*np.cos(2*np.pi*grid/n))**10)
assert abs(free[1]-expected)<1.e-12 and abs(free[0]-len(m)/n)<1.e-12
assert free[1]<focus[1]*.02 and mix[1]>free[1] and mix[0]>.3>free[0]
# A single top eigenvalue cannot witness macroscopic rank.
def same_norm(G):
    return np.max(G),np.sum(np.array(G)**5)
a1,a5=same_norm([.61]*23)
b1,b5=same_norm([.61]+[.03]*22)
assert a1==b1 and a5>22*b5
print("PASS independent fivefold integral, mixing lengths, signs and rank control")
