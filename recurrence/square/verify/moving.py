"""A moving-frequency model with nontrivial label density and time phase."""
import numpy as np
from scipy.integrate import cumulative_simpson,simpson
for sigma in (.3,1.7,4.):
    s=np.linspace(-9,9,30001)
    m=4
    tau=s-.63
    D=np.exp(-.91*s*s)*np.cos(2.2*s+.4)
    b=-1.82*s*D-2.2*np.exp(-.91*s*s)*np.sin(2.2*s+.4)
    p=8+sigma*D
    leak=.7*np.exp(-s*s)/p
    psi=cumulative_simpson(p+leak,x=s,initial=0)
    A=(8/p)**1.4*np.exp(-1j*m*(psi-p*tau))
    R=A*(-1.4*sigma*b/p-1j*m*leak)
    Ap=R+1j*m*sigma*tau*b*A
    integrate=lambda f:simpson(f,x=s)
    actual=integrate(A*b)
    base=-integrate(D*R)
    quad=.5j*m*sigma*integrate(D**2*(A+tau*Ap))
    defect=abs(actual-base-quad)
    omitted=abs(actual-base-.5j*m*sigma*integrate(D**2*A))
    print("sigma %.2f  error %.3g  frozen frequency %.3g  omit tau A' %.3g" %
          (sigma,defect,abs(actual-base),omitted))
    assert defect<2e-9 and min(abs(actual-base),omitted)>1e-3
print("PASS twice-integrated testing identity and two rejected controls")
