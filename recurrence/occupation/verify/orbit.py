"""Check time rescaling, a fast visit and the role of the force error."""
import numpy as np
from scipy.integrate import solve_ivp


def run(h,v0,excess=0.):
    # perturb by a short noncentral impulse. Uniform amplitude is O(1/h),
    # integrated size O(h), without uniform bounds on derivatives.
    dt=h*h
    def rhs(t,z):
        x,v=z[:3],z[3:]
        pert=np.array([0.,.7,-.4])*(h/dt)*np.exp(-((t-.42)/dt)**2)
        return np.r_[v,-(1.+excess)*x/np.linalg.norm(x)**3+pert]
    init=np.array([1.,0.,0.,0.,v0,0.])
    times=np.linspace(0.,1.,20001)
    parts=[]
    for l,r in [(0.,.42-8*dt),(.42-8*dt,.42+8*dt),(.42+8*dt,1.)]:
        sol=solve_ivp(rhs,(l,r),init,dense_output=True,method="DOP853",
                      rtol=8.e-13,atol=1.e-14,max_step=(r-l)/40)
        assert sol.success
        t=times[(times>=l)&(times<r)]
        parts.append(sol.sol(t))
        init=sol.y[:,-1]
    z=np.concatenate(parts,axis=1)
    x,v=z[:3],z[3:]
    r=np.linalg.norm(x,axis=0)
    shell=abs(r-1.)<3*h
    collar=(r>.5)&(r<2.)
    return shell.sum()/collar.sum(),max(abs(r-1.)+abs((v*x).sum(0))+abs(np.linalg.norm(v,axis=0)-1.))


if __name__=="__main__":
    for h in [.04,.01,.0025,.000625]:
        a,g=run(h,1+.2*h)
        b,_=run(h,2.1)
        c,f=run(h,np.sqrt(2.),1.)
        print(f"m={h:.6f} tube/m={g/h:.4f} residence fraction {a:.4f}, "
              f"fast {b:.4f}, double mass {c:.4f} tube/m {f/h:.1f}")
        assert a>.9 and g/h<5. and b<3.2*np.sqrt(h)
        assert c>.9 and f>.4
    assert f/h>500.
    print("PASS near-circular occupancy under short impulses and force control")
