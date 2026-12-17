"""Independent sums and exponent tests for the increment proof."""
import numpy as np
from fractions import Fraction as F
def test(h):
    # If the work uses h=(l/T)^a, capped L^2 costs (l/T)^z.
    z=(1+h/2)*F(2,3)
    loss=F(1,2)-z
    small=F(1,4)-h/2
    split=F(2,3)
    angular=max(F(-1,2)+split/2,F(1,2)-split*z)
    return z,loss,small,angular
z,loss,small,angular=test(F(3,4))
print("frame, node sum, restricted sum, band sum",z,loss,small,angular)
assert z==F(11,12) and loss==F(-5,12) and small==F(-1,8) and angular==F(-1,9)
assert z<1 and test(F(1,2))[2]==0
for z in (11./12,.50):
    sums=[]
    for levels in (40,100,200,360):
        q=2.**np.arange(levels+1)[:,None]
        N=q.T
        # Do not split the minimum in the same way as in the proof.
        sums.append(np.minimum(N**.5*q**(-z),N**(-.5)*np.sqrt(q)).sum())
    print("z=%.5f dyadic sums "%z+" ".join("%.5f"%x for x in sums))
    assert (abs(sums[-1]-sums[-2])<1.e-4) if z>.5 else sums[-1]>1.6*sums[-2]

# Concentrated mass endpoint. The tail has distribution proportional
# to d^(4/3) y^(-4/3). Integrate directly on logarithmic y cells.
q=2.**(-np.arange(4,27,3))
h=q**.75
y=np.exp(np.linspace(-65,0,18001))
d=q*np.sqrt(h)*.01**1.5
cap=np.sqrt(np.trapezoid(2*y*np.minimum(1,(d[:,None]/y)**(4/3)),y,axis=1))
slope=np.polyfit(np.log(q),np.log(cap),1)[0]
print(f"observed capped exponent={slope:.7f} overclaim_factor={(cap[-1]/q[-1])/(cap[0]/q[0]):.5f}")
assert abs(slope-11/12)<.001 and (cap[-1]/q[-1])>3*(cap[0]/q[0])

# Both angular signs. Time in units of T. Strictly after the first pulse.
m=7
s=np.arange(101,210)[:,None]
u=np.arange(101,210)[None,:]
low=set()
high=0
for j in range(-55,56):
    for k in (-2*m-j,-j):
        if j*k==0: continue
        t=-(j*s+k*u)
        yes=(s<u)&(u*m<t)&(t<=200*m)
        if np.any(yes):
            if max(abs(j),abs(k))<=m: low.add((j,k))
            else: high+=int(yes.sum())
print(f"two-sign early returns: low pairs={len(low)} high events={high}")
assert not low and high>200
print("PASS true exponent, independent bisection sum and both angular selection rules")
