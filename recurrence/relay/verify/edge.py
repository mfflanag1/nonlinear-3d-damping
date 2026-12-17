"""Launch topology and exact inequalities in the power estimate."""
from fractions import Fraction as Q
import numpy as np
from star import Star

def test(k):
    # Normal Vlasov velocity through an actual regular vacuum level.
    star=Star(k)
    x=.78
    v0=np.sqrt(2*(star.e0-star.values(x)[0]))
    eps=2.**(-np.arange(8.,28.,2.))
    # Parametrize the unshifted cutoff, resolving the moving edge as well.
    b=np.r_[np.linspace(0.,.1,250),-np.geomspace(eps.min()/100,eps.max()*2,400)]
    v=np.sqrt(v0*v0-2*b)
    def grad(h):
        return -k*v*np.maximum(b+h,0.)**(k-1)
    d=np.array([max(abs(grad(e)-grad(0.))) for e in eps])
    slope=np.polyfit(np.log(eps[-5:]),np.log(d[-5:]),1)[0]
    cost=(d[-1]/eps[-1])/(d[0]/eps[0])
    print(f"k={k:.5f} measured_normal_power={slope:.7f} unit_gradient_cost_growth={cost:.3g}")
    assert abs(slope-min(k-1,1))<2.e-4
    if k<1.95: assert cost>2
for k in (1.12,1.55,43/24,1.9,2.,2.5,3.44):
    test(k)
P=Q(24,5)
ell=Q(3,7)
power=2-ell/2
threshold=1+(P-1)/P
assert threshold==Q(43,24)
def margins(q,lag):
    return (P-1)-(2+2*lag+q/2),P-3-q
a,b=margins(power,ell)
print("exact coefficient margin",a,"retarded product margin",b,"C1 threshold",threshold)
print("longer blocks",margins(2-Q(1,4),Q(1,2))[0],"no gain",margins(2,0)[1])
assert a==Q(1,20) and b==Q(1,70)
assert margins(2-Q(1,4),Q(1,2))[0]<0 and margins(2,0)[1]<0
print("PASS displaced vacuum normal derivatives, exact exponents and two failed alternatives")

