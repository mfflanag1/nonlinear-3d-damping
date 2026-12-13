"""Time-domain test of the work primitive on eccentric stellar orbits."""
import numpy as np
from star import Star
from scipy.integrate import solve_ivp

for k in (1.05,1.5,2.4):
    s=Star(k)
    r0=.23
    r1=.72
    E,ell=s.constants(r0**2,r1**2)
    T=s.period(r0**2,r1**2,128)
    om=2*np.pi/T
    def series(y0,sigma,tmax,eta=0.):
        # V=r^2/2. Work integrals use the actual radial position and speed.
        def rhs(t,y):
            r,v=y[:2]
            cs,sn=np.cos(sigma*t),np.sin(sigma*t)
            return [v,ell/r**3-s.mass(r)/r**2-eta*r*cs,r*v*cs,r*v*sn]
        sol=solve_ivp(rhs,[0,tmax],list(y0)+[0.,0.],method='DOP853',
                      rtol=2e-11,atol=1e-13,max_step=.085*T,dense_output=True)
        assert sol.success
        return sol.sol
    def W(z):
        return z[2]+1j*z[3]
    sigma=.73*om
    y0=(r0,0.)
    orb=series(y0,sigma,16*T)
    def primitive(z):
        return W(series(z[:2],sigma,T)(T))/np.expm1(1j*sigma*T)
    q0=primitive(y0)
    t=5.38*T
    endpoint=np.exp(1j*sigma*t)*primitive(orb(t))-q0
    err=abs(W(orb(t))-endpoint)
    control=abs(W(orb(t))+endpoint)
    res=series(y0,om,16*T)
    growth=abs(W(res(16*T))/W(res(2*T)))
    signed=max(abs(W(orb(np.linspace(0,16*T,1024)))))
    print("k %.2f primitive residual %.2g sign control %.4g peak %.6g resonant growth %.6f"%
          (k,err,control,signed,growth))
    assert err<3e-7 and control>.01 and abs(growth-8)<5e-5
    # Extra acceleration. Compare actual energy change with its first variation.
    ratios=[]
    t=2.14*T
    for eta in (.008,.004,.002):
        z=series(y0,sigma,t,eta)(t)
        diff=s.U(z[0])+.5*(z[1]**2+ell/z[0]**2)-E
        assert abs(diff+eta*z[2])<1e-8
        ratios.append(abs(diff+eta*W(orb(t)).real)/eta**2)
    print(" rescaled energy residuals"," ".join("%.6f"%v for v in ratios))
    assert .94<ratios[0]/ratios[-1]<1.06 and ratios[-1]>.0001
print("PASS signed endpoint formula, resonant control and perturbed radial work.")
