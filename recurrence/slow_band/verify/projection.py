"""Independent angular/time-domain checks on the frozen response.
The angular Fourier vectors are integrated directly in radius."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from chart import Chart
from osc import Model
xx,ww=leggauss(180)
y=np.pi*(xx+1)/2
x0,w0=leggauss(96)
def run(k):
    model=Model(k,.006)
    chart=Chart(k)
    errs=[]
    neg=[]
    for a,c in [(2.e-6,.72),(.11,1.75),(.18,.181),(.001,.009)]:
        E,_=model.Eder(a,c)
        T,dT=model.period(a,c,True)
        om=2*np.pi/T
        r,w,tan=chart.orbit(a,c,.32,1)
        E0=.5*(w*w+tan*tan)+.5*model.B(r*r)/(r*r)
        def jet(t):
            _,sv,j=model.shoot(r*r,r*w,E0,t,False,True)
            return (j[0,1]*r+j[0,2]*w)/(2*np.sqrt(sv[0]))
        t=.163*T
        nv=18
        ref=jet(t+nv*T)
        base=jet(t)
        pred=base+nv*(jet(t+T)-base)
        errs.append(abs(pred-ref)/(1+abs(ref)))
        neg.append(abs(base-ref)/(1+abs(ref)))
        # The period is first computed by a turn event; solve in angular time
        # once more for a potential coefficient and a signed ramp experiment.
        ell=2*E*a-model.B(a)
        def rhs(t,z):
            return (2*z[1],2*E-model.P(z[0]))
        sol=solve_ivp(rhs,(0.,T),(a,0.),dense_output=True,method='DOP853',
                      atol=2.e-14,rtol=2.e-12)
        assert sol.success
        if a<.005 or c-a<.005:
            continue
        V=lambda r:np.exp(-.7*r*r)
        dV=lambda r:-1.4*r*V(r)
        phi=np.linspace(0,np.pi,3501)
        rad=np.sqrt(sol.sol(phi/om)[0])
        table=PchipInterpolator(rad,phi)
        r1=(rad[0]+rad[-1])/2-(rad[-1]-rad[0])*.5*np.cos(y)
        dr=(rad[-1]-rad[0])*.5*np.sin(y)*np.pi/2
        rv=np.sqrt(sol.sol(y/om)[0])
        for m in (1,2,4):
            vm=np.dot(ww,V(rv)*np.cos(m*y))*.5
            vec=-np.dot(ww,dV(r1)*np.sin(m*table(r1))*dr)/(np.pi*m)
            assert abs(vm-vec)<1.e-7
            if m==1:
                assert abs(vm+vec)>.1
        # Gaussian derivative low-pass, each sample uses the direct integral
        # of u*w*b along a backward trajectory. In the limit it gives V-Pi V.
        s=8*x0*(4/om)
        sig=4/om
        wpsi=w0*8*sig*s*np.exp(-.5*(s/sig)**2)/(np.sqrt(2*np.pi)*sig**3)
        u=s[:,None]*(x0[None,:]+1)*.5
        r2,p=sol.sol(np.remainder((u-s[:,None]+t).ravel(),T))
        source=(p/np.sqrt(r2)*dV(np.sqrt(r2))).reshape(u.shape)
        ramp=wpsi@((u*source)@w0*(s/2))
        static=V(np.sqrt(sol.sol(t)[0]))-.5*np.dot(ww,V(rv))
        assert abs(static-ramp)<.001
        assert abs(static+ramp)>.02
        print(f"k={k:.1f} ramp={ramp:.6g} static={static:.6g} J2={ell:.4f}")
    print(f"max jet residual={max(errs):.3g} no-period error={max(neg):.3g}")
    assert max(errs)<2.e-5 and max(neg)>.1
for k in (1.5,2.6,3.,3.3):
    run(k)
print("PASS frozen shooting derivative, radial observation vector, slow ramp and separate controls")
