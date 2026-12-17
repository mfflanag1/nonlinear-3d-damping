"""Probe shrinking strips by Cartesian angular impulses, integrating over the polar plane."""
import numpy as np
from numpy.polynomial.legendre import leggauss

u,w=leggauss(96)
phi=np.arange(192)*2*np.pi/192
e=np.array([np.cos(phi),np.sin(phi)])
torque=np.array([.39,-.23])[:,None]
def counts(delta,p):
    r=p+.45*u
    kick=torque[:,None,:]*np.exp(-10*u[:,None]**2)[None,...]
    L=e[:,None,:]*r[None,:,None]*delta
    # Compute two angular magnitudes separately, no use of the asymptotic projection.
    values=((np.linalg.norm(L+delta*kick,axis=0)-np.linalg.norm(L,axis=0))/delta)**2
    jacobian=delta*r
    vol=.45*w@values.mean(axis=1)
    return vol,.45*w@(values.mean(axis=1)*jacobian)

for drifting in (False,True):
    rows=[]
    for m in (8,12,16,20):
        delta=2.**(-m)
        p=delta**(-.5) if drifting else .52
        correct,miss=counts(delta,p)
        print('drift=%d  d=2^-%d  weighted %.8e  missing polar correction %.8e' %
              (drifting,m,correct,miss))
        rows.append((correct,miss))
    assert min(row[0] for row in rows)>.01
    assert rows[-1][1]<.02*rows[0][1]
    if drifting:
        limit=.45*(w@np.exp(-20*u*u))*np.sum(torque**2)/2
        assert abs(rows[-1][0]/limit-1)<1e-6
print('PASS a missing polar weight hides both central and drifting defects')
