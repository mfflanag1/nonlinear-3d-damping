"""Independent forward-time solve of the continuum toy Volterra equation.
Compare the outgoing phase energy and the time correlation at nonzero offsets.
"""
import numpy as np
from kinetic import response,grid,v2,sig
om,W=grid(235)
P=W/om
xi=np.exp(-.5*((om-2)/sig)**2)
def trial(dt):
    n=round(93./dt)
    t=dt*np.arange(-n,n+1)
    K,Y=response(t,om,W)
    Kall=response(np.arange(2*n+1)*dt,om,W)[0]
    z=np.empty_like(t)
    for j in range(len(t)):
        z[j]=Y[j]+dt*(z[:j][::-1]@Kall[1:j+1])
    # S(-s)JZ(s) via real angle integrals. The force coefficient
    # lives at the doubled harmonic but the first harmonic is retained.
    incoming=om*xi**2
    def outgoing(m,v):
        phi=m*om[:,None]*t[None,:]
        a=-om*m*v*dt
        return a*(np.sin(phi)@z),a*(np.cos(phi)@z)
    one,one_s=outgoing(1,1.)
    two,two_s=outgoing(2,v2)
    ratio=(P@(one**2+one_s**2+two**2+(two_s+incoming)**2))/(P@(incoming**2))
    bare=(P@(one**2+one_s**2+two**2+(two_s-incoming)**2))/(P@(incoming**2))
    defect=reverse=0.
    for shift in (-13.,-3.,0.,4.,9.):
        # Compare outgoing amplitudes to the shifted time correlation.
        va=.25*P@((xi**2)*(two*np.cos(om*shift)-two_s*np.sin(om*shift)))
        vy=response(t-shift/2,om,W)[1]
        wrong=response(t+shift/2,om,W)[1]
        defect=max(defect,abs(va-dt*(z@vy)))
        reverse=max(reverse,abs(va-dt*(z@wrong)))
    print(f"dt={dt:.3f} energy defect={abs(ratio-1):.2e} sign_flip_defect={abs(bare-1):.3g} offset defect={defect:.2e} reversed={reverse:.3e}")
    assert abs(ratio-1)<1.e-8 and abs(bare-1)>.05 and defect<2.e-12 and reverse>.005
for dt in (.05,.025):
    trial(dt)
print("PASS causal solve against outgoing energy and time correlation, sign and reversal controls")
