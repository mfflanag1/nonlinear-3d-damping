"""Resolve the mixed and pure squares on Lane--Emden orbits.
The outgoing phase is a manufactured rotation for this algebra test.
"""
import numpy as np
from orb import Model,torus

def pair(j):
    p=r=np.ones(1)
    for _ in range(j):
        p,r=np.r_[p,r]/np.sqrt(2),np.r_[p,-r]/np.sqrt(2)
    return p,r
def run(k):
    m=5
    E,om,oe,x,r,wb,V=torus(Model(k,.008),.00025,1.24,8192)
    am=2*np.mean(wb*np.sin(m*x))
    a2=2*np.mean(wb*np.sin(2*m*x))
    assert min(am,a2)>0 and oe<0
    c=-oe*am*am/(2*om)
    T,L,D=143.74,10.36,2.41
    d=2*T+L
    p=max(pair(4),key=lambda a:abs(a@np.exp(2j*m*om*D*np.arange(len(a)))))
    freq=np.fft.fftfreq(len(x),1/len(x))
    def shift(z,t,n,der=False):
        cf=np.fft.fft(z)*np.exp(-1j*om*t*freq)
        return np.fft.ifft(cf*(abs(freq)==n)*(1j*freq if der else 1)).real
    norm=2*m*om*c
    angle=.49
    expected=2*m*om*c*c*np.sin(angle)*abs(p@np.exp(2j*m*om*D*np.arange(len(p))))**2
    worst=bad=pure=0.
    for t in (0.,17.1,T-2.,T+3.,d-4.,d):
        A=shift(wb,t+L,m)
        beta=angle if t>T else 0.
        g=sum(v*norm*np.sin(2*m*(x-om*(t-T-j*D))+beta) for j,v in enumerate(p))
        def test(lag):
            return oe*sum(v*shift(V,t-d-lag*j*D,m,True) for j,v in enumerate(p))
        W=test(2)
        read=np.mean((g+A)**2*W)
        goal=expected if t>T else 0.
        pure=max(pure,abs(np.mean(A*A*W))/expected,abs(np.mean(g*g*W))/expected)
        worst=max(worst,abs(read-goal)/expected)
        bad=max(bad,abs(np.mean((g+A)**2*test(1))-goal)/expected)
    print(f"k={k:.1f} Omega={om:.7f} Omega_E={oe:.7f} a_m={am:.5e} a_2m={a2:.5e} jump={expected:.4e} defect={worst:.2e} pure={pure:.2e} wrong_spacing={bad:.2f}")
    assert worst<1.e-5 and pure<2.e-6 and bad>.08
for k in (1.5,2.6,3.,3.3):
    run(k)
print("PASS direct quadratic reading on four stellar ovals, pure wave nulls and wrong spacing")

