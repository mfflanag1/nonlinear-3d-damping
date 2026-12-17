"""Test cancellation and scaling of initial differences for a cold population."""
import numpy as np
from scipy.special import roots_legendre

def psi(q):
    return np.maximum(1-q*q,0.)**4

def test(m):
    t,w=roots_legendre(64)
    # Point x chosen along e_z; integrate all r,w,v_perp that can meet
    # any one of the shifted copies. Strip endpoints are split explicitly.
    z=v=t
    weights=w
    def measure(a):
        e=np.unique(np.array([-i*a+s for i in range(4) for s in [-1,1]]))
        t1=(e[:-1,None]+np.diff(e)[:,None]*(t+1.)*.5).ravel()
        w1=(np.diff(e)[:,None]*w*.5).ravel()
        p=np.array([psi(t1+i*a) for i in range(4)])
        q=-p[0]+3*p[1]-3*p[2]+p[3]
        # Full integration in velocity components with transverse angle.
        # No asymptotic replacement of polar measure by its limiting value.
        vol=((weights@(psi(z)**2*(1+m*z)**2))*
             (weights@(psi(v)**2*(1+m*v)))*(w1@(q*q)))
        return np.sqrt(8*np.pi**2*m**3*m**(-4)*vol)/(a*m)**1.5
    return m**2*measure(.55),m**2*measure(m)

if __name__=="__main__":
    vals=[]
    for m in [.08,.04,.02,.01,.005]:
        aligned,bad=test(m)
        vals.append([aligned,bad])
        print(f"m {m:.3f}, normalized order 1.5 at scale m {aligned:.6f}, "
              f"at scale m^2 {bad:.6f}")
    data=np.asarray(vals)
    assert np.ptp(data[:,0])<.005*data[0,0] and data[-1,0]>.1
    assert data[0,1]>25*data[-1,1]
    print("PASS fractional velocity difference and resolution control")
