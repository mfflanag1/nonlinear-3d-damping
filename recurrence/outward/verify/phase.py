"""Recover the conjugated frame action and test the separation on the whole time axis."""
import numpy as np
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import leggauss

rng=np.random.default_rng(9754)
D=Rotation.random(128,random_state=rng).as_matrix()
u=2*np.pi*np.arange(96)/96
e=np.array([np.cos(u),np.sin(u),u*0])
def angles(D):
    q=D@e
    return np.mean((q[:,0]+1j*q[:,1])**2*np.exp(-2j*u),axis=1)
Q=np.diag([1,-1,-1])
for a in (.38,1.01,2.07):
    O=Rotation.from_euler("z",a).as_matrix()
    calc=angles((O@Q@O.T)@D@Q)
    pred=np.exp(4j*a)*np.conj(angles(D))
    print('axis %.2f  error %.2e  wrong phase %.3f'%(a,max(abs(calc-pred)),max(abs(calc-pred.conj()))))
    assert max(abs(calc-pred))<2e-14 and max(abs(calc-pred.conj()))>.4

v,w=leggauss(384)
v*=2.
chi=(1-v*v/4)**4
h=1j/(1+1j*v)
norm=w@(chi*abs(h)**2)
def supover(u):
    r=np.linspace(0.,90.,901)
    return max(abs(np.exp(2j*np.outer(r,v))@(w*chi*u.conj()**2)))/(w@(chi*abs(u)**2))
test=supover(h)
wrong=supover(h.conj())
flat=supover(np.abs(h))
print('max normalized overlap %.7f   opposite chirp %.7f   flat %.7f'%(test,wrong,flat))
assert test<.8 and wrong>.94 and abs(flat-1)<1.e-12
print('PASS orientation law and phase gap, flat data admit perfect overlap')
