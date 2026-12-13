"""Test label-dependent stopping on signed increments with large excursions.
Compare a direct maximum, stopped dual pairings, and an endpoint-only control.
Check the exponents using rational arithmetic.
"""
import numpy as np
from fractions import Fraction as Q

rng=np.random.default_rng(18611)
for m in [5,8,11]:
    T=2**m
    n=197
    raw=rng.normal(size=(n,T))
    raw-=raw.mean(axis=1,keepdims=True)
    raw[0]=0
    raw[1]=.125
    raw[2]=-.125
    prefix=np.pad(np.cumsum(raw,axis=1),((0,0),(1,0)))
    idx=np.argmax(np.abs(prefix),axis=1)
    peak=np.max(np.abs(prefix),axis=1).mean()
    sign=np.sign(prefix[np.arange(n),idx])
    total=0.
    maxmult=0
    for size in 2**np.arange(m+1):
        # A block of this length is chosen when its parent is incomplete
        # and the label has passed the parent's first (left) child.
        starts=np.arange(0,T,2*size)
        mask=((idx[:,None]>=starts+size)&(idx[:,None]<starts+2*size))
        maxmult=max(maxmult,mask.sum(axis=1).max())
        block=raw.reshape(n,T//size,size).sum(axis=2)[:,::2]
        total+=np.sum(block*mask*sign[:,None])/n
    endpoint=np.abs(prefix[:,-1]).mean()
    print("T %4d direct %.7f dual %.7f endpoint %.6f distinct stops %d"%
          (T,peak,total,endpoint,len(np.unique(idx))))
    assert maxmult==1 and abs(peak-total)<1e-10 and endpoint<peak/2
for p in [Q(11,6),Q(37,20),Q(2)]:
    k=2*p/11
    M=H=2*k
    rates=[(k-H)/2,k+2*H-p,-k/2,M-p,-M/4]
    maximal=2-p+max(rates)
    print("p",p,"maximal weighted exponent",maximal,"all rates",*[str(a) for a in rates])
    assert H<=1 and max(rates)==-p/11 and (maximal<0)==(p>Q(11,6))
print("PASS stopped signed sums, endpoint control and exact exponents.")
