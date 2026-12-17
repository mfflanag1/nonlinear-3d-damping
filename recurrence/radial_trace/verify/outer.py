"""Invert the two outer controls with actual stellar coefficients, including gravity."""
import numpy as np
from scipy.special import roots_legendre
from star import Star
import mpmath as mp
mp.mp.dps=55

x,w=roots_legendre(260)
s=1.5+x/2
w=w/2
def bump(center):
    z=(s-center)/.19
    a=np.zeros_like(z)
    b=np.zeros_like(z)
    ok=abs(z)<1
    a[ok]=np.exp(-1/(1-z[ok]**2))
    b[ok]=-2*z[ok]*a[ok]/(.19*(1-z[ok]**2)**2)
    return a,b
b1,p1=bump(1.25)
b2,p2=bump(1.73)
profiles=np.array([b1,b2])
grad=np.array([p1,p2])
G=(grad*(w*s*s))@grad.T
for k in [1.2,1.5,2.8,3.3]:
    st=Star(k)
    limit=np.array([6*profiles@(w*s*s), -st.n/6*profiles@(w*s**4)])
    errors=[]
    cond=[]
    for D in [.22,.11,.055,.0275]:
        d=D**3
        den=st.values(s*D)[2]
        raw=np.array([6*profiles@(w*s*s),profiles@(w*s*s*den)])
        A=np.array([raw[0],(raw[1]-raw[0]/6)/D**2])
        errors.append(np.linalg.norm(A-limit))
        cond.append(np.linalg.cond(raw))
        assert np.linalg.cond(A)<90
        target=np.array([d**6*D, -.7*d**6/D])
        # Tiny inertia is a difference of nearly equal terms. Keep the quadrature
        # samples in double, then perform elimination and residuals at 55 digits.
        B=mp.matrix(raw.tolist())
        mat=mp.matrix(G.tolist())
        radius=mp.mpf(D)
        S=mp.matrix([[1/radius**3,0],[-1/(6*radius**5),1/radius**5]])
        inv=(S*(radius**3*B))**-1
        t=mp.matrix(target.tolist())
        z=mp.matrix(2,1)
        def gravity(z):
            return mp.matrix([0,radius*(z.T*mat*z)[0]/2])
        for j in range(20):
            z=inv*(S*(t+gravity(z)))
            if j==0:
                dropped=float(abs(gravity(z)[1]/t[1]))
        residual=radius**3*B*z-gravity(z)-t
        err=max(float(abs(residual[j]/t[j])) for j in range(2))
        assert err<1.e-24 and (D<.2 or dropped>1.e-6)
        assert .1<mp.norm(z)/d**4<100
    rate=np.log2(errors[-2]/errors[-1])
    print(f"k={k:.2f} rate to central matrix {rate:.4f} normalized cond {np.linalg.cond(A):.2f}"
          f" unscaled rows cond {cond[-1]:.1f} abs residual/target {err:.2e}")
    assert 1.95<rate<2.05 and cond[-1]>40*cond[0]
print("PASS two stellar controls, gravity correction, singular unseparated rows")
