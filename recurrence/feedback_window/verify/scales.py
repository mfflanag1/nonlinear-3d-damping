"""Check competing powers and localized summations across the full dyadic tree."""
from fractions import Fraction as Q
import numpy as np
def sums(levels,theta):
    # Full level bounds before their angular and temporal sums.
    i=np.arange(levels+1,dtype=float)
    n=2.**i
    q=n[:,None]
    height=np.sqrt(q/n[None,:])
    shift=n[None,:]**.5/q**theta
    return np.minimum(height,shift).sum(),np.sum(q[:,0]**(.25-theta/2))
for theta in (.75,.50):
    v=np.array([sums(p,theta) for p in (20,80,160,320)])
    print(f"stretch={theta:.2f} joint="+" ".join(f"{x:.4g}" for x in v[:,0])
          +" restricted="+" ".join(f"{x:.4g}" for x in v[:,1]))
    if theta>.50:
        assert max(abs(v[-1]/v[-2]-1))<.003
    else:
        assert min(v[-1]/v[-2])>1.95
# Randomized signed-input cost model. The mass fraction does not have
# to be uniform across bins. Keep the two parent caps separate.
rng=np.random.default_rng(9173)
maximum=0.
for i in range(15):
    q=2**i
    nu=2.**np.arange(70)
    for log_m in (-40.,-5.,0.):
        m=2**log_m
        for f in (np.ones(q),np.exp(rng.normal(0,4,q))):
            f=f/np.linalg.norm(f)
            sizes=f[:,None]
            E=np.sum(sizes*np.minimum(np.sqrt(m/nu),np.sqrt(nu)*sizes*q**(-.75)))
            maximum=max(maximum,E/(m**.25*q**(-.125)))
print(f"maximum_scaled_restricted_cost={maximum:.6f}")
assert maximum<6
def margins(length,xi):
    # Exponents in a good block. F_typ below is length^(1/2)/T^(3/2).
    norm=(length-3)/2+xi
    work=(length+norm)*Q(2,3)
    slow=work+length
    radius=-Q(1,2)-xi
    follow=-Q(1,10)+max(-length-radius,2*xi+max(0,slow-radius))/2
    return slow,follow
xi=Q(1,1000)
slow,r=margins(Q(1,3),xi)
print(f"exact core drift exponent={slow} overlap exponent={r} after velocity split={r+2*xi}")
assert slow<=-Q(1,3)+2*xi and r<-4*xi
for bad in (Q(1,4),Q(2,5)):
    drift,failed=margins(bad,xi)
    print(f"control length={bad} overlap exponent={failed}")
    assert failed>0
print("PASS dyadic angular and time sums, label subsets, central powers and three divergent controls")

