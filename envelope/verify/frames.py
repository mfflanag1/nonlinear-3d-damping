"""Transport a tilted phase ellipsoid by the exact oscillator matrix
before changing frames. Test all rotating-frame identities and the effect
of dropping one commutator. This prescribed trap has no vacuum matching.
"""
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(2075)
I=np.eye(3)
O=np.zeros((3,3))
W=np.array([[0.,-.3,.4],[.3,0.,.19],[-.4,-.19,0.]])
R=rng.normal(size=(6,6))
K0=np.eye(6)+R.T@R*.23
def extract(t):
    Q=expm(t*W)
    C,S=np.cos(t),np.sin(t)
    L=np.block([[C*I,-S*I],[S*I,C*I]])@np.block([[Q,O],[Q@W,Q]])
    D=L.T@K0@L
    B=D[3:,3:]
    H=-np.linalg.solve(B,D[3:,:3])
    G=D[:3,:3]+D[:3,3:]@H
    a=np.linalg.det(B)**(-1/3)
    return B*a,H,G*a,a
def test(t):
    A,H,G,q=extract(t)
    A1,H1,G1,q1=(m.imag/1.e-20 for m in extract(t+1.e-20j))
    d=np.trace(H)*2/3
    comm=A@W-W@A
    ashape=A@H+H.T@A-d*A
    force=H1+H@H+2*W@H+W@W-np.linalg.solve(A,G)
    aerr=np.linalg.norm(A1-ashape-2*comm)
    qerr=max(abs(q1+d*q),np.linalg.norm(G1+H.T@G+G@H+d*G))
    ferr=np.linalg.norm(force+I)
    control=np.linalg.norm(A1-ashape-comm)
    print("t %.2f shape %.2e width %.2e force %.2e wrong factor %.3f"%
          (t,aerr,qerr,ferr,control))
    assert max(aerr,qerr,ferr)<1.e-11 and control>.01
for t in (.0,.38,.77,1.35,2.1):test(t)
print("PASS matrix transport in moving axes and missing-commutator control.")
