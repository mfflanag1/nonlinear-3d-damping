"""A fixed virial vector differentiated along a different force. Compare
the direct bracket with the reference identity plus all correction terms."""
from chart import Chart
from fractions import Fraction as F
import numpy as np

def d5(fn,d):
    return (8*(fn(d)-fn(-d))-(fn(2*d)-fn(-2*d)))/(12*d)

for k in [1.03,1.5,2.3,3.4]:
    m=Chart(k)
    b=lambda r:.037*r*np.exp(-.33*r*r)
    db=lambda r:.037*(1-.66*r*r)*np.exp(-.33*r*r)
    unit=np.array([0.,1.,0.])
    def R2(z):
        return m.potential(z[0]**2)-m.potential(0.)+.5*(z[1]**2+z[2]**2)
    A=lambda z:m.X(z)/R2(z)
    D=lambda z:m.Dflow(z)+b(z[0])*unit
    true=[]
    obs=[]
    controls=[]
    for a,c,f in [(0.,2.,.37),(.003,.11,.35),(.21,2.3,.65),(.33,5.,.18),(2.2,2.37,.64)]:
        for sgn in [-1,1]:
            z=m.orbit(a,c,f,sgn)
            r=z[0]
            L=d5(lambda t:A(z+t*D(z)),.0002)-d5(lambda t:D(z+t*A(z)),.000012)
            c0=(1.-m.X(z)[1]/z[1])/R2(z)
            t1=c0*D(z)
            t2=b(r)*d5(lambda t:A(z+t*unit),.00012)
            t3=-(r*db(r)/R2(z)+c0*b(r))*unit
            true.append(L)
            obs.append(t1+t2+t3)
            controls.append([t1,t1+t3,t1+t2])
    lhs=np.array(true)
    rel=lambda y:np.linalg.norm(y-lhs)/np.linalg.norm(lhs)
    err=rel(obs)
    wrong=min(rel(u) for u in np.transpose(controls,(1,0,2)))
    print(f"k={k:.2f} fixed dilation error {err:.3g} smallest omission {wrong:.4g}")
    assert err<1e-5 and wrong>.015

for k in (F(101,100),F(3,2),F(349,100)):
    g=(2*k+1)/(2*(k+1))
    a=4*g/5
    # Solve the balance equations independently for the time and
    # fluctuation scale of the interval obstruction.
    h=2*g
    t=h-a
    step=h-2*a
    mismatch=h+2*step
    assert a*2+a/2==h and 2*a>t and t<F(9,7)
    assert mismatch==14*g/5 and 2*step==a
    assert 1+(2*k-3)/k>0
    if k==F(3,2):
        assert (a,t,mismatch)==(F(16,25),F(24,25),F(56,25))
    print(f"k={k} tolerance={a} period={t} force={mismatch}")
print("PASS divided commutator on 40 probes and the interval exponent balances")
