"""Test the mean-action and near-circle identities against timed stellar
characteristics. The mean-action comparison includes many wraps of the angle.
"""
import numpy as np
from scipy.integrate import solve_ivp
from response import gauss, star, orbit, circular

U,R=star(1.5)
P=151.7
j=.16
angles=gauss(144,0.,np.pi)


def read(E):
    rc=circular(U,R,E)
    r,w,T=orbit(U,R,E,j,rc,angles)
    v2=2*(E-U(r))-(j/r)**2
    J=(v2@w)*T/(2*np.pi)
    # Uniform full-angle sample using the two signed radial branches.
    x=np.r_[r,r]
    v=np.r_[np.sqrt(v2),-np.sqrt(v2)]
    weights=np.r_[w,w]/2
    def rhs(t,phase):
        q,p,a=phase.reshape(3,-1)
        return np.r_[p,j*j/q**3-U(q,1),.5*p*p-U(q)-.5*(j/q)**2]
    sol=solve_ivp(rhs,(0,P),np.r_[x,v,np.zeros_like(x)],rtol=2.e-11,
                  atol=2.e-13,method="DOP853")
    assert sol.success
    xf,vf,s=sol.y[:,-1].reshape(3,-1)
    assert np.max(abs(.5*vf*vf+U(xf)+.5*(j/xf)**2-E))<4.e-9
    omega=2*np.pi/T
    A=weights@s
    return J,omega*P,A


def circle(center,half):
    a,b=center-half,center+half
    ell=2*(U(b)-U(a))/(a**-2-b**-2)
    E=U(a)+ell/(2*a*a)
    r,w,T=orbit(U,R,E,np.sqrt(ell),circular(U,R,E),angles)
    vel2=2*(E-U(r))-ell/r**2
    avg=w@(r**3*U(r,1))-ell
    alt=w@(r**2*vel2)
    expected=3*center**2*(U(center,2)+3*U(center,1)/center)
    assert abs(avg-3*alt)<1.e-9
    return avg/(.5*half**2)/expected


for center in [.52,1.32,2.01]:
    ratios=[circle(center,h) for h in [.04,.02,.01]]
    print("circle",center,"coefficient ratio",*(f"{x:.7f}" for x in ratios))
    assert abs(ratios[-1]-1)<.0005 and abs(ratios[0]-1)>5*abs(ratios[-1]-1)
    assert abs(ratios[-1]/3-1)>.5

for E in (.236,.476,.70):
    h=.0002
    J,turns,A=read(E)
    JP,rp,ap=read(E+h)
    JM,rm,am=read(E-h)
    defect=abs(A-(J*turns-E*P))
    deriv=abs((ap-am)/(rp-rm)-J)
    wrong=abs(A-(-E*P+J*(turns%(2*np.pi))))
    print(f"E {E:.3f}  turns {turns/(2*np.pi):.4f} action err {defect:.2e} derivative err {deriv:.2e} modulo err {wrong:.2f}")
    assert defect<2.e-6 and deriv<2.e-5 and wrong>1.
print("PASS timed spherical action and virial, dropping whole turns fails")
