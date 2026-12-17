"""Adversarial finite action allocation. Minimize each selected point cost
over a continuum discretization including the unstable small-action region.
"""
import numpy as np
rng=np.random.default_rng(711)
n=280
x=(np.arange(n)+.5)/n
d=.014
w=(1+x)**-4-4.5*np.exp(-x/d)
nu=(1+x)**-4
ratios=[]
negative=[]
for _ in range(120):
    s=rng.uniform(.3,.96)
    z=rng.uniform(0,1.3,2)
    p=.37*(z[0]<x)+.63*(z[1]<x)
    # Uniform area marginal constraint via masking and clipping to total s.
    fill=rng.random(n)<rng.uniform(.2,1)
    M=np.minimum(s,np.cumsum(fill)/n-fill*.5/n)
    D=s-M
    # a is zero left of the selected point and one to the right.
    R0=M*p
    R1=D*(2-p)
    def values(W):
        return np.cumsum(np.r_[0,W*R0])+np.cumsum(np.r_[0,(W*R1)[::-1]])[::-1]
    v=values(nu)
    cost=values(w)
    mask=v>1.e-10
    assert not np.any(cost[~mask]<-1.e-12)
    ratios.append((cost[mask]/v[mask]).min())
# If all levels are included, a small disk fully below the changes
# of sign has genuine negative signed cost.
s=.011
M=np.minimum(s,x)
p=1.*(x>.008)
R=(s-M)*(2-p)
negative.append(w@R/n)
print(f"selector trials={len(ratios)*(n+1)} min high ratio={min(ratios):.5f} low counterexample={negative[0]:.6g}")
assert min(ratios)>.12 and negative[0]<-.00001
print("PASS selector charge. Applying positivity to all ranks fails.")
