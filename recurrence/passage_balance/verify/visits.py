"""Free signed passage through a Lane-Emden star, computed in two ways.
Use the enclosed mass on each leg of a fast diameter and, separately,
the current at the central instant by evolving the source in Cartesian space.
Normalize by the common phase measure per E and Z, dropping 4 pi^2.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
from orbits import Orbit

def psi(q):
    return q*np.maximum(1-q*q,0.)**6
def primitive(q):
    return -np.maximum(1-q*q,0.)**7/14

def measure(st,E,z,d,n):
    ell=d*d*z
    x=st.freq(E,ell)
    a,_=st.turns(E,ell)
    ep=st.umax*.93
    v=np.sqrt(2*(ep-st.u0))
    # Integrate in radius on each leg, using q^2 above the turn.
    g,w=roots_legendre(n)
    q=(1+g)/2
    radius=a+(14*d-a)*q**2
    dr=w*(14*d-a)*q
    ang=st.phase(E,ell,x,radius)/d
    # Time of flight for the *probe*, from the center to each radius.
    t,w2=roots_legendre(32)
    r=radius[:,None]*(1+t[None,:])/2
    delay=(np.sum(.5*w2/np.sqrt(2*(ep-st.pot(r))),axis=1)*radius)*x/d
    assert ang[-1]-delay[-1]>1.1
    def mass(s):
        return d/x*(primitive(ang-s)-primitive(-ang-s))
    observed=-np.sum(dr*(mass(delay)-mass(-delay))/radius**2)
    shifted=-np.sum(dr*(mass(delay+1.65)-mass(-delay+1.65))/radius**2)
    # Evolve in the orbital plane. Scale both position and time by d.
    def rhs(t,Y):
        pos=Y[:2]
        rr=np.linalg.norm(pos)
        return np.r_[Y[2:],-d*st.slope(d*rr)*pos/rr]
    sol=solve_ivp(rhs,[0,1/x],[a/d,0.,0.,np.sqrt(ell)/a],
                  method='DOP853',dense_output=True,rtol=2.e-12,atol=1.e-14)
    assert sol.success
    X=sol.sol(q/x)
    rv=np.sum(X[:2]*X[2:],axis=0)
    rad2=np.sum(X[:2]*X[:2],axis=0)
    predicted=(2/v)*np.dot(w,psi(q)*rv/rad2)/x
    bad=(2/v)*np.dot(w,psi(q)*rv/np.sqrt(rad2))/x
    return observed,predicted,bad,shifted

for k in [1.08,1.5,2.6,3.31]:
    st=Orbit(k)
    for energy,z in [(.42,1.24),(.54,1.84)]:
        vals=np.array([measure(st,st.u0+energy,z,d,224) for d in [.022,.011,.0055]])
        direct,coeff,bad,shifted=vals.T
        err=abs(direct/coeff-1)
        print(f"k {k:.2f} E-Uc {energy:.2f} z {z:.2f}  coeff {coeff[-1]:.7f}  relative errors",*(f"{e:.3g}" for e in err),
              "wrong radial power %.4f shifted %.4f"%(bad[-1]/direct[-1],shifted[-1]/direct[-1]))
        assert np.min(direct)>.001 and np.max(err)<.01
        assert err[-1]<err[0]/9 and abs(bad[-1]/direct[-1]-1)>.12
        assert abs(shifted[-1]/direct[-1]-1)>.6
        repeat=measure(st,st.u0+energy,z,.0055,320)
        assert abs(repeat[0]/direct[-1]-1.)<3.e-6
print('PASS curved stellar passages approach the predicted sign and coefficient, two controls rejected')
