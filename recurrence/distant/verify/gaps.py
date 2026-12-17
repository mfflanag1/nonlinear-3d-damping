"""Mechanical action layer formula for occupied, empty and escaped cells.
Compute two continuous integrals by event splitting, then compare with
direct point and pair sums, including two wrong vacuum normalizations.
"""
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(129)
n=81
l=21
s=(np.arange(n)+.5)/n
cut=l/n
Q=12.
X=np.sort((rng.choice(np.arange(2,270),size=n,replace=False)+1.)/n)
X[-7:]=np.inf
X[:l]=X[:l][rng.permutation(l)]
X[l:]=X[l:][rng.permutation(n-l)]
X[[3,7,11,35,39,52]]=X[[35,39,52,3,7,11]]
def Om(x):return (1+x)**-3
def mech(x):return x*Om(x)+.5*(1+x)**-2
def weight(x):return 3*(1+x)**-4
c=np.minimum(X,Q)
ch=Om(np.maximum.outer(c,c))
events=np.unique(np.r_[0,c,Q])
for case in range(2):
    phi=(.5*(1+cut)-s)*(s>cut) if case==0 else (1.*(s<cut)-cut)
    assert abs(phi.sum())<1e-13
    direct=np.mean(phi*(mech(c)-np.mean(ch,axis=1)))
    totals=np.zeros(3)
    for a,b in zip(events[:-1],events[1:]):
        p=(X<.5*(a+b))/n
        m=p.sum()
        M=p[:l].sum()
        N=p[l:].sum()
        B=np.sum(p[l:]*(s[l:]-cut))-N**2/2
        wrong=N*(1-cut-N)/2 if case==0 else M*(1-cut-N)
        right=wrong-B if case==0 else wrong-(cut-M)*N
        assert abs(p@phi-right)<1.e-14
        w=quad(weight,a,b)[0]
        v=quad(lambda x:x*weight(x),a,b)[0]
        totals+=[right*(v-m*w),wrong*(v-m*w),right*v]
    bad=np.min(abs(totals[1:]-direct))
    print(f"weight={case+1} direct={direct:.7f} layer error={abs(totals[0]-direct):.3g} best wrong={bad:.4g}")
    assert abs(totals[0]-direct)<3.e-14 and bad>1.e-6
print("PASS both missing-area weights. Dropping the inversion or the occupied term fails.")
