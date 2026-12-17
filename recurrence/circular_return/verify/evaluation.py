"""Dual norm of a forced circular correction vs its weighted point evaluation.
A model slice consists of two spatial samples across a shrinking annulus.
The full radial Green function computes both norms without discretizing the field.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

nodes,w=leggauss(400)
l=4
c=2.
def G(a,b):
    return np.minimum(a,b)**l/np.maximum(a,b)**(l+1)/(2*l+1)
ratios=[]
for p in (9,13,17,21,25):
    h=2.**(-p)
    # t = x^2, mixed density t^1.5 times difference of evaluations.
    x=(nodes+1)/4
    coeff=(w/4)*2*h*h/(x*x+h)
    r=np.r_[c+x,c-x]
    a=np.r_[coeff,-coeff]
    K=G(r[:,None],r[None,:])
    energy=np.sqrt(a@K@a)
    value=max(abs(np.sqrt(r)*(K@a)))
    # Changing a difference into a sum removes the circular cancellation.
    bad=max(abs(np.sqrt(r)*(K@abs(a))))
    ratios.append([energy,value,bad])
    print('e 2^-%d   H1 %.5e  evaluation %.5e   sum %.5e' % (p,energy,value,bad))
powers=np.log2(np.array(ratios[-2])/ratios[-1])/4
print('powers %.5f %.5f %.5f' % tuple(powers))
assert abs(powers[0]-1.75)<.025 and 1.85<powers[1]<2.
assert abs(powers[2]-1.5)<.012
print('PASS weak lift estimate and failed noncancelling control')
