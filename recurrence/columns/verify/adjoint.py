"""Finite-action diagnostic of the full row, using an exact continuum primitive Gram matrix.
The terminal orbit is moved by a prescribed radial velocity kick, not a coupled solution."""
from orb import Model
from scipy.integrate import solve_ivp
import numpy as np

def test(k):
    star=Model(k,.008)
    # Multiple actions, with angles paired so that the mean is sampled symmetrically.
    r0=[]
    e0=[]
    amp=[]
    times=np.linspace(.013,9.,131)
    for a,c in ((.012,1.04),(.053,1.18),(.033,1.43),(.13,1.81)):
        E=star.Eder(a,c)[0]
        p,_=star.period(a,c,True)
        def ode(t,z):
            return np.array([2*z[1],2*E-star.P(z[0])])
        y0=solve_ivp(ode,[0.,p],[a,0.],rtol=1.e-11,atol=1.e-13,method="DOP853",
                   t_eval=p*(np.arange(23)+.25)/23)
        assert y0.success
        s,y=y0.y
        w=y/np.sqrt(s)
        kick=.018*np.sqrt(s)*np.exp(-s)
        e=E+w*kick+kick**2/2
        def transport(force,velocity):
            def sys(t,z):
                r2,mom=z.reshape(2,-1)
                return np.r_[2*mom,2*force-star.P(r2)]
            values=solve_ivp(sys,[0.,times[-1]],np.r_[s,np.sqrt(s)*velocity],t_eval=times,
                          method="DOP853",rtol=1.e-10,atol=1.e-12)
            assert values.success
            r2,mom=values.y.reshape(2,len(s),-1)
            assert np.min(r2)>0
            return mom*np.exp(-3*r2)
        # b(r)=r exp(-3 r^2) as a smooth observation for this quadrature.
        active=transport(e,w+kick)
        free=transport(E,w)
        r0.extend(np.sqrt(s))
        e0.extend([E]*len(s))
        amp.extend(active-free)
    r=np.array(r0)
    amp=np.array(amp).T*k*(star.e0-np.array(e0))**(k-1)/len(r)
    # Pair each combination two ways. Gram is exact from integration to infinity.
    gram=1./np.maximum(r[:,None],r[None,:])
    direct=np.sum((amp@gram)*amp,axis=1)
    j=np.argsort(r)
    cells=-np.diff(np.r_[1./r[j],0.])
    rows=np.cumsum(amp[:,j],axis=1)*np.sqrt(cells)
    check=np.sum(rows*rows,axis=1)
    assert np.max(np.abs(check-direct))<1.e-10*direct.max()
    # Maximize independently at each time vs choosing a single optimizing vector.
    full=np.sqrt(check.sum())
    one=np.linalg.svd(rows,compute_uv=False)[0]
    wrong=np.cumsum(amp[:,j],axis=1)*np.sqrt(np.diff(np.r_[r[j],2.]))
    defect=np.max(abs(np.sum(wrong**2,axis=1)-direct))/direct.max()
    assert full>1.04*one and defect>1.e-3
    print(f"k={k:.1f} row vs Gram rel.max={np.max(abs(check-direct))/direct.max():.1e} pointwise/fixed={full/one:.3f} wrong measure rel.max={defect:.3f}")
for k in (1.5,2.6,3.,3.3):
    test(k)
print("PASS simultaneous input supremum vs exact primitive Gram, fixed-vector and wrong-measure controls")
