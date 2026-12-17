"""Check two current observations by orbit quadrature. The time derivative
of a radial potential primitive and its acceleration are evaluated along
the stellar characteristic, and separately in temporal Fourier modes."""
from osc import Model
from scipy.integrate import solve_ivp
import numpy as np
for k in (1.07,1.5,2.,3.3):
    m=Model(k,.008)
    for a,c in [(0.,3.),(.13,4.5),(1.9,2.2)]:
        E=m.Eder(a,c)[0]
        p=m.period(a,c,True)[0]
        N=512
        def rhs(t,z):
            s,q=z
            return 2*q,2*E-m.P(s).item()
        sol=solve_ivp(rhs,[0,p],[a,0.],t_eval=p*np.arange(N)/N,method="DOP853",
                      rtol=1e-12,atol=3e-14)
        assert sol.success
        s,q=sol.y
        V=np.exp(-s/2)
        # Here s=r^2 and q=r*w.
        jerk=-(2*E-m.P(s)-q*q)*V
        ind=np.arange(0,9)
        four=lambda x:np.fft.fft(x)[ind]/N
        nu=ind*2*np.pi/p
        fd=1j*nu*four(V)
        sd=-nu**2*four(V)
        err=max(np.linalg.norm(four(-q*V)-fd)/np.linalg.norm(fd),
                np.linalg.norm(four(jerk)-sd)/np.linalg.norm(sd))
        bad=np.linalg.norm(four(jerk-q*q*V)-sd)/np.linalg.norm(sd)
        print(f"k={k:.2f} a={a:.2f} c={c:.2f} relative={err:.3g} omit kinetic term={bad:.5f}")
        assert err<5e-7 and bad>.005
print("PASS current and second derivative harmonics including a true diameter")
