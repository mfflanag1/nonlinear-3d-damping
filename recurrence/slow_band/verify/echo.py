"""Echo from a late prescribed pulse on a small orbit patch.
Compare the derivative in the phase average with actual long ODE trajectories."""
from osc import Model
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp

a,c=.081,1.28
theta=2*np.pi*np.arange(40)/40
psi=2*np.pi*np.arange(36)/36
v,W=leggauss(80)
z=(v+1)/2
def pulse(t):
    return 30*t*t*(1-t)**2

def check(k):
    star=Model(k,.006)
    E,Ep=star.Eder(a,c)
    T,DT=star.period(a,c,True)
    Omega=2*np.pi/T
    dEd=2*np.array([a/(star.P(a)-2*E),c/(star.P(c)-2*E)])
    # At fixed angular momentum, 2Es-B(s)-ell=0.
    assert abs(Ep@dEd-1)<1.e-10 and E<star.e0
    dOm=-2*np.pi/T**2*(DT@dEd)
    def flow(x,t1,amp=0.,sample=None):
        def rhs(t,y):
            s,p,e=y.reshape(3,-1)
            b=amp*pulse(t) if amp!=0 else 0.
            return np.r_[2*p,2*e-star.P(s)+b*s*s,b*p*s]
        tr=solve_ivp(rhs,[0,t1],np.ravel(x),method="DOP853",atol=1.e-13,
                     rtol=6.e-12,t_eval=sample)
        assert tr.success
        return tr.y.reshape(3,-1,tr.t.size)
    orbit=flow([a,0.,E],T,sample=theta/Omega)[:,0]
    speed1=2*np.mean(orbit[1]*np.sin(theta))
    drive2=2*np.mean(orbit[1]*orbit[0]*np.sin(2*theta))
    phase=.5*np.dot(W,pulse(z)*np.cos(2*Omega*z))
    prediction=dOm*speed1*drive2*phase/4
    assert abs(prediction)>1.e-4
    # Vary the first delay over a period, tau=N*T+psi/Omega, launch
    # theta-psi so the orbit has phase theta when the pulse starts.
    # The denominator in the pulse is N*T instead of tau, a relative O(1/N).
    weights=np.sin(theta[:,None]-psi)
    measures=[]
    for N in [8,128]:
        vals=[]
        for alpha in (-.025,.025,0.):
            kicked=flow(orbit,1.,alpha/(N*T))[:,:,-1]
            times=N*T+psi/Omega-1.
            read=flow(kicked,times[-1],sample=times)[1]
            vals.append(np.mean(read*weights))
        deriv=(vals[1]-vals[0])/.05
        assert abs(vals[2])<2.e-8
        measures.append(deriv)
    rel=[abs(v/prediction-1) for v in measures]
    print(f"k={k:.1f} exact first coefficient={prediction:.7f} ODE(8,128)={measures[0]:.7f},{measures[1]:.7f} final relative={rel[-1]:.3g}")
    assert rel[-1]<.036 and rel[-1]<.12*rel[0]
    assert abs((16*measures[-1]-measures[0])/15/prediction-1)<.002
    # Replacing the eigenfrequency by a constant after the pulse or
    # retaining only the mean and first drive harmonic predicts zero.
    assert abs(measures[-1])>1.e-4 and abs(vals[2])<1.e-4*abs(measures[-1])
for k in (2.6,3.,3.3):
    check(k)
print("PASS long trajectories after a late external pulse, no-pulse and missing-shear controls")
