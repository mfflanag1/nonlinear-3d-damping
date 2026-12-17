"""Angular rearrangement on a physical angular-momentum slice. Deform
radial-plane stellar contours by shear followed by a canonical kick.
Check the orbit minimum using different angles, then delete the center
of the high levels as a topology control."""
import numpy as np
from scipy.optimize import brentq
from chart import Chart
from osc import Model
from scipy.integrate import solve_ivp
from scipy.special import betainc
M=Chart(1.5)
m=Model(1.5,.008)
for ell in [.09,.52,1.8]:
    r0=brentq(lambda r:2*r**4*M.slope(r*r)-ell,.001,5.)
    U=lambda r:M.potential(r*r)+ell/(2*r*r)
    E0=U(r0)
    levels=np.linspace(E0+.002,M.e0-.014,75)
    def orbit(E):
        a=brentq(lambda r:U(r)-E,.00001,r0)**2
        c=brentq(lambda r:U(r)-E,r0,7.3)**2
        T=m.period(a,c,True)[0]
        def rhs(t,y):
            return 2*y[1],2*E-m.P(y[0]).item()
        sol=solve_ivp(rhs,[0,T],[a,0],rtol=5e-10,atol=1e-12,
                      t_eval=T*np.arange(512)/512,method="DOP853")
        assert sol.success
        x,w=sol.y
        r=np.sqrt(x)
        u=w/r-r*(.047+.055*np.exp(-.8*x))
        f=np.maximum(M.e0-M.U(x)-.5*(u*u+ell/x),0.)**1.5
        return f,T
    pairs=[orbit(E) for E in levels]
    f=np.asarray([row[0] for row in pairs])
    w=np.asarray([row[1] for row in pairs])[:,None]
    ref=(M.e0-levels[:,None])**1.5
    fc=(1.)**1.5
    J=lambda y:betainc(1+1/16,1.5,np.clip(y/fc,0.,1.))
    # Period sampled angular derivative and true lower orbit envelope
    norm=lambda y:np.sqrt(np.sum(w*y*y)/512)
    Jtheta=np.fft.ifft(1j*(512*np.fft.fftfreq(512))[None,:]*np.fft.fft(J(f)),axis=1).real
    cost=norm(J(f)-J(ref))/norm(Jtheta)
    loss=np.max(np.diff(f.min(axis=1)))
    punched=f*np.minimum(1.,np.maximum(0.,(levels-E0-.04)/.06))[:,None]
    wrong=max(np.diff(punched.min(axis=1)))
    print(f"ell={ell:.3f} reference max ascent {loss:.7f} punched {wrong:.7f} transformed ratio {cost:.5f}")
    assert loss<2e-5 and wrong>5e-4 and cost<2.
print("PASS direct angular orbit minima after a canonical shift and failed hole control")
