"""Pointwise material derivative of the virial integrand. Start at the
actual f_*(x,v-e*x), use Poisson and continuity for the time jet, advance
the gradient by inverse transpose transport, and compare both sides."""
from chart import Chart
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import beta

def d5(fn,h):
    return (8*(fn(h)-fn(-h))-(fn(2*h)-fn(-2*h)))/(12*h)
for k in (1.56,1.8,2.3):
    m=Chart(k,shift=.105)
    x,W=leggauss(128)
    # Verify the time jet by integrating the current using shifted velocities.
    for r in [.23,1.1,2.45]:
        y=m.e0-m.potential(r*r)
        A=1/(4*np.pi*np.sqrt(2)*beta(1.5,k+1))
        v=(1+x)*np.sqrt(2*y)*.5
        jet=A*4*np.pi*m.shift*r*W@(v*v*(y-.5*v*v)**k)*np.sqrt(2*y)*.5
        assert abs(jet+2*r*m.O(r*r))<1e-10
    terms=[]
    for a,c,f in [(.04,1.,.51),(.6,5.,.29),(.2,2.7,.72),
                  (0.,3.4,.58),(.38,6.,.62),(1.1,4.,.135)]:
        for sg in [1,-1]:
            z=m.orbit(a,c,f,sg)
            b=m.grad(z)
            X=m.X(z)
            D=m.Dflow(z)
            # First-order material trajectory and transported covector
            def propagated(s):
                z1=z+s*D
                grad=np.linalg.solve((np.eye(3)+s*m.delta(z)).T,b)
                return (m.X(z1,s)@grad)*(m.Dflow(z1,s)@grad)
            lhs=d5(propagated,.00036)
            adv=(1-X[1]/z[1])*(D@b)**2
            move=(d5(lambda t:m.X(z,t),.00061)@b)*(D@b)
            accel=-2*z[0]*m.O(z[0]**2)*(X@b)*b[1]
            terms.append([lhs,adv,move,accel])
    lhs,adv,move,accel=np.array(terms).T
    relative=lambda u:np.linalg.norm(u)/np.linalg.norm(lhs)
    right=adv+move+accel
    print(f"k={k:.2f} error={relative(lhs-right):.2g} frozen-chart={relative(lhs-adv-accel):.5f} no-force-jet={relative(lhs-adv-move):.5f}")
    assert relative(lhs-right)<2e-6
    assert min(relative(move),relative(accel))>.01
print("PASS exact launch jet including the motion of the instantaneous potential")
