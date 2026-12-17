"""Brute force a finite distinct-center arrangement across scales and suffix contact selection."""
import numpy as np
from bisect import bisect_left
def intervals(levels,L):
    n=2.**levels
    allcenters=[]; keep=[]; skipped=[]
    for i in range(levels-2,-1,-1):
        r=2.**i
        for c in np.arange(r/2,n,r):
            allcenters.append((c,r))
            pos=bisect_left(keep,(c,0))
            if any(abs(v-c)<=4*(r+s)/L**4 for v,s in keep[max(0,pos-1):pos+1]):
                skipped.append((c,r))
            else:
                keep.insert(pos,(c,r))
    assert len(skipped)>0
    assert all(b-a>4*(u+v)/L**4 for (a,u),(b,v) in zip(keep,keep[1:]))
    return np.array(allcenters),set(keep),np.array(skipped),n

L=8.
centers,allowed,skipped,n=intervals(14,L)
# Use explicit geometry for the closest permissible center from the middle third.
prng=np.random.default_rng(1593)
v=prng.uniform(0,n-1024,1200)
for c,r in centers:
    v=v[abs(v-c)>2*r/L**2]
assert len(v)>220
cnt=0
for P in np.geomspace(16.,1024.,78):
    r=2.**np.floor(np.log2(P/16))
    for s in v:
        c=(np.floor((s+P/2)/r)+.5)*r
        assert P/3<=c-s<=2*P/3
        assert (c,r) in allowed
        assert .64*r/L**4 > P*L**(-7)
        cnt+=1
# A point just before an old large center is deliberately removed from the common set.
# A naive allocation that keeps all centers fails the no-overlap test.
small=skipped[skipped[:,1]==1]
assert len(small)>0
counter=False
for c0,r0 in centers[centers[:,1]>=2**11]:
    s0=c0-8
    if s0>0 and s0+16<n:
        middle=[(c,1.) in allowed for c in np.arange(s0+5.5,s0+10.75)]
        if not any(middle):
            counter=True
            break
assert counter
print("calendar candidates",len(centers),"removed overlaps",len(skipped),"starts",len(v),
      "valid pairs",cnt,"unfiltered start fails",counter)
# A tilted primitive of the slice measurements, signed with large cancellations.
T=np.arange(477)
laws=np.array([.023+np.sin(T*.7+b)+.32*np.cos(T*(.38+b/40)) for b in range(11)])
alpha=.01
primitive=np.c_[np.zeros(len(laws)),np.cumsum(laws-alpha,axis=1)]
contact=primitive-np.minimum.accumulate(primitive[:,::-1],axis=1)[:,::-1]<1.e-12
count=0
naive=0
for r in range(len(laws)):
    for i in range(len(T)):
        avgs=np.cumsum(laws[r,i:])/np.arange(1,len(T)+1-i)
        if contact[r,i]:
            assert avgs.min()>=alpha-1.e-12
            count+=1
        elif laws[r,i]>alpha and avgs.min()<0:
            naive+=1
assert count>25 and naive>300
print("suffix contacts",count,"positive readings with a negative prefix",naive)
print("PASS all-scale calendar, contact set, overlap and endpoint controls")
