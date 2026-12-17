"""Finite dimensional test of the empirical covariance argument. No spectral data for VP."""
import numpy as np
rng=np.random.default_rng(39)
n=3
freq=np.array([.39,.91,1.36])
M=rng.normal(size=(2*n,2*n))
M+=4*np.eye(2*n)
metric=M.T@M
# Work in nonorthogonal phase coordinates, with a sensor on the second oscillator.
def rotation(t):
    a=t*freq
    c,s=np.diag(np.cos(a)),np.diag(np.sin(a))
    return np.block([[c,-s],[s,c]])
U=np.linalg.solve(M,rotation(.93)@M)
assert np.linalg.norm(U.T@metric@U-metric)<1.e-12
reading=M[1]
rho=np.array([.4,1.,.66])
for T in [1,512,8192]:
    t=np.arange(0,T,.05)
    angle=t[:,None]*freq+np.array([.7,-1.,.1])
    states=np.c_[np.cos(angle)*rho,np.sin(angle)*rho]@np.linalg.inv(M).T
    def error(C):
        return np.linalg.norm(U@C-C@U)/np.linalg.norm(C)
    C=states.T@states/len(t)
    op=C@metric
    var=np.mean((states@reading)**2)
    comm=error(op)
    wrong=error(C)
    s,V=np.linalg.eigh(M@C@M.T)
    recovered=np.linalg.solve(M,V[:,-2:])
    weight=np.linalg.norm(reading@recovered)**2
    print(f'window {T:4d} commutator {comm:.3g} wrong metric {wrong:.3g} variance {var:.6f} recovered weight {weight:.6f}')
    if T==1:
        assert comm>.1
    if T==8192:
        assert comm<.002 and wrong>.1 and abs(var-.5)<.0005
        assert np.max(abs(s[-2:]-.5))<.0005 and abs(weight-1)<.0001
# Compare a continuous, uniformly spread frequency band and a visible pure frequency.
# Take midpoint quadrature on [0,1] at a mesh fine enough to avoid discrete revivals.
u=(np.arange(4096)+.5)/4096
for T in (32,1024):
    values=np.array([np.cos(np.outer(np.arange(i,i+32,.5),u)).mean(axis=1)
                     for i in range(0,T,32)]).ravel()
    t=np.arange(0,T,.5)
    assert np.max(abs(values-np.sinc(t/np.pi)))<4.e-6
    band=np.mean(values**2)
    mixed=np.mean((values+np.cos(1.94*t))**2)
    print(f'band window {T:d} continuous {band:.6f} with atom {mixed:.6f}')
    if T==1024:
        assert band<.003 and mixed>.49
print('PASS energy covariance and visible subspace, short window and wrong metric fail')
