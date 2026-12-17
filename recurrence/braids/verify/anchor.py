"""Compare the selected-point cumulative identity against direct frequency sums.
Rank cells have continuous uniform ranks. Conditional action includes multiple
atoms. The action marginal is a uniform lattice, taken below the vacuum cutoff.
"""
import numpy as np
rng = np.random.default_rng(52021)
n = 96
copies = 4
s = (np.arange(n)+.5)/n
weights = np.array([.1,.2,.3,.4])
x = (np.arange(n)+.5)/n
# Four permutations. Conditional law given a rank cell, normalized by weights.
a = np.stack([rng.permutation(n) for _ in weights],axis=1)
cond = np.zeros((n,n))
for i,w in enumerate(weights):
    cond[np.arange(n),a[:,i]]+=w
assert np.max(abs(cond.sum(axis=0)-1))<1.e-13
u = np.cumsum(cond,axis=1)[:,:-1]
m = (np.cumsum(u,axis=0)-.5*u)/n
D = s[:,None]-m
# A genuinely nonmonotone perturbation. Use full pairwise max at time zero.
om = 2.-x+.09*np.sin(18*x)
kernel = om[np.maximum.outer(np.arange(n),np.arange(n))]
mc = cond@kernel
both = mc@cond.T
mix = (np.tri(n)-.5*np.eye(n))/n
for mode in ('circle','same','outer','varying'):
    y = dict(circle=np.zeros(n,dtype=int),same=a[:,2],outer=np.full(n,n-1),
             varying=rng.integers(n,size=n))[mode]
    e = (y[:,None]<=np.arange(n-1)).astype(float)
    layer = np.stack((e*D, s[:,None]*e*(1-u),m*(u-e)))
    assert np.min(layer.sum(axis=0))>-1e-13
    A = mc[:,y].T
    direct = np.array([np.mean(s*om[y]-(mix*A).sum(axis=1)),
                       np.mean(s*(om[y]-np.diag(A))),
                       np.mean((mix*(both-A)).sum(axis=1))])
    integrated = layer.mean(axis=1)@(om[:-1]-om[1:])
    assert np.max(abs(direct-integrated))<2.e-14
    bad = np.sum(integrated*np.array([1.,1.,-1.]))
    print(f"{mode:8} direct={direct.sum():.7f} layers={integrated.sum():.7f} reversed_arc={bad:.7f}")
    if mode in ('circle','outer'):
        assert abs(bad-direct.sum())>.01
print("PASS all three comparisons, including concentrated selectors. Reversing the arc sign fails.")
