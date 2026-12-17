"""Stress nonmonotone occupancy in the quantile/median inequality, with holes.
Piecewise uniform joint laws of (rank,action) allow strong conditional mixing.
No dynamics assumed. We minimize the integrand over all binary anchor choices.
"""
import numpy as np
rng = np.random.default_rng(7245321)

def test(joint, ds, dx):
    n,m = joint.shape
    assert np.allclose(joint.sum(1),ds) and joint.sum(0).max()<dx+1e-11
    A = ds*n
    x = dx*np.arange(1,m+1)
    s = ds*(np.arange(n)+.5)
    P = np.cumsum(joint,axis=1)/ds
    M = (np.cumsum(P,axis=0)-.5*P)*ds
    D = s[:,None]-M
    pop = np.sum(P,axis=0)*ds
    h = x-pop
    U = h*pop*(A-pop)
    B = np.sum(P*D,axis=0)*ds
    # Each term is affine on a rank cell with p held fixed.
    cost = np.minimum(M*P,D*(2-P))
    R = np.sum(cost,axis=0)*ds
    choose = (M*P>D*(2-P)).astype(float)
    signed = choose*D+s[:,None]*choose*(1-P)+M*(P-choose)
    assert np.max(abs(signed-cost)) < 1e-12
    assert np.all(cost+1e-12 >= P*np.minimum(M,D))
    assert np.allclose(B,s@joint.cumsum(axis=1)-pop**2/2,atol=1e-11)
    # Directly using only the first and last terms would miss this deficit.
    wrong = np.minimum(M*P,D+M*(P-1)).sum(axis=0)*ds
    kappa = .05
    first = (s[:,None] <= 2*pop)
    second = ~first & (s[:,None] < kappa*x*A)
    third = ~(first | second)
    assert np.all(ds*(P*D*first).sum(axis=0)<=10*R+1.e-12)
    assert np.all(ds*(P*D*second).sum(axis=0)<=4*kappa*U+1.e-12)
    # A midpoint test of the median charge, with grid rounding slack.
    right = np.sum(cost,axis=1)*dx*32/(kappa*A)
    left = np.sum(P*D*third,axis=1)*dx
    assert np.all(left<=right+2*ds*dx)
    return dx*R.sum(),dx*B.sum(),dx*U.sum(),wrong.min(),np.sum(left)*ds
for n in (48,96,144):
    m = 320
    for i in range(26):
        pop = np.zeros((n,m))
        for b in range(4):
            pop[np.arange(n),rng.permutation(m)[:n]]+=1/(4*m)
        R,B,U,W,mid = test(pop,1/m,1/m)
        assert B>0 and R>0 and mid>0
    print(f"ranks={n} min_cost={R:.6g} inversion={B:.6g} holes={U:.6g} third={mid:.6g}")
# A pure cyclic permutation and an exactly concentrated choice of all anchors
# make the omitted same-level term impossible to ignore.
n = 120
law = np.roll(np.eye(n), n//5,axis=1)/n
R,B,U,negative,mid = test(law,1/n,1/n)
print(f"cyclic law min_cost={R:.7g} bad_integrand_min={negative:.7g}")
assert negative < -1e-3
print("PASS conditional mixtures, median charges and anchor signs. Dropping the same-level term fails.")
