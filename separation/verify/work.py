"""Test the corrected work identity by differentiating an independent Hamiltonian.
A finite-dimensional transport model checks algebra, not continuum compactness.
"""
import numpy as np
from scipy.linalg import block_diag
from fractions import Fraction as F
rng=np.random.default_rng(85427)
def trial(delta):
    first=lambda :rng.normal(size=10)
    J=np.array([[0.,-1.],[1.,0.]])
    D=block_diag(*[w*J for w in [0,delta,.73,1.2,2.]])
    p=np.repeat([1.,.5,1.4,1.2,.76],2)
    P=np.diag([1.,1.]+[0.]*8)
    chi=np.diag([0.]*4+[1.]*6)
    I=np.eye(10)
    L=rng.normal(size=(10,10))
    U=-.35*(L.T@L)/np.linalg.norm(L,2)**2
    h,w,r,rprime=first(),first(),first(),first()
    # Full and perturbing generators are skew in energy variables.
    L2=rng.normal(size=(10,10))
    B=L2-L2.T
    def state(offset):
        tide=(1+offset)**(-3)*w
        remainder=r+offset*rprime
        g=np.linalg.solve(I+(p[:,None]*(I-P))@U,-p*((I-P)@tide))
        A=P@(tide+U@g)
        Q=3*g/(p*(1+offset))
        S=np.linalg.solve(D+P,chi@Q)
        return tide,remainder,g,A,Q,S
    _,_,g,A,Q,S=state(0.)
    N=B@(h/p+U@h+w+r)
    ht=-D@(h+p*(U@h+w+r))+N
    def energy(x):return x@(x/p+U@x)
    def functional(t):
        wt,rt,gt,At,_,St=state(t)
        f=h+t*ht
        return (energy(f)+energy(gt))/2+f@(wt-At)+(f-gt)@(rt-St)
    step=1.e-6
    derivative=np.imag(functional(step*1j))/step
    # Independently derived RHS with the non-inverted band retained.
    y=h-g
    band=(y+p*(U@y+r))@((I-chi)@Q)
    expected=-N@(A+S)+y@(rprime+4*S)+band
    scale=max(abs(expected),1.)
    return abs(derivative-expected)/scale,abs(band)/scale,abs(2*N@S)/scale
for delta in [1.e-1,1.e-3,1.e-6]:
    errors=np.array([trial(delta) for _ in range(24)])
    print("small %.0e max defect %.2e omitted band median %.4g reversed primitive median %.4g"%
          (delta,errors[:,0].max(),*np.median(errors[:,1:],axis=0)))
    assert errors[:,0].max()<1.e-8 and min(np.median(errors[:,1:],axis=0))>.001

a,b,g=F(3,4),F(29,8),F(41,20)
for term,power in [('A',8),('S',9-a),('derivative',b+4),('edge',b+3+a),
                   ('endpoints',b+4),('terminal',6+2*a),('dual',9)]:
    print("post-integration margin",term,power-2*b)
    assert power>2*b
assert (2*b+g)/3-1>g>2+F(1,40)
assert 6+1<2*b  # O(t^-7) after integration would be insufficient.
print("PASS work identity, two sign/omission controls and exact power margins.")
