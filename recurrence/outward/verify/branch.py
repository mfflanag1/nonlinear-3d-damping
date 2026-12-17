"""Forced-orbit check of the detuned pair. No coupled branch is simulated."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star

for k in (1.35,2.4,3.25):
    star=Star(k)
    E=-.39
    c,jc=star.circle(E)
    def observe(j):
        T,D=star.orbit(E,j)
        return 2*(D-np.pi)/T
    def rhs(t,z):
        r=np.linalg.norm(z[:2])
        return np.r_[z[2:],-z[:2]*star.profile(r)[1]/r**3]
    def mean(j):
        # Cartesian path from the apocenter, including the diameter.
        if j==0:
            ro=brentq(lambda r:star.profile(r)[0]+E,c,star.R)
        else:
            ro=star.turns(E,c,j*j)[1]
        def apo(t,z): return z[0]*z[2]+z[1]*z[3]
        apo.direction=-1
        out=solve_ivp(rhs,(0,48),[ro,0.,0.,j/ro],method='DOP853',
                      dense_output=True,rtol=2e-12,atol=1e-13,events=apo,max_step=.09)
        T=out.t_events[0][1]
        u=np.arange(1024)/1024.
        x,y=out.sol(u*T)[:2]
        dx,dy=out.sol(T)[:2]
        D=np.arctan2(dy,dx)%(2*np.pi) if j else np.pi
        # Lift of the prescribed polynomial quadrupole times a radial cutoff.
        v=(x+1j*y)**2*np.exp(-.31*(x*x+y*y))
        return np.mean(v*np.exp(-2j*(D-np.pi)*u)),2*(D-np.pi)/T
    M=mean(0.)[0].real
    errors=[]
    for eps in (.063,.029,.013):
        omega=eps*observe(.55*jc)
        delta=omega*eps**2
        def probe(alpha):
            j=brentq(lambda j:observe(j)-omega-delta*alpha,.0005*jc,.7*jc,xtol=1.e-13)
            V,rho2=mean(j)
            assert abs(rho2-omega-alpha*delta)<.0001*delta
            # Real-time quadrature of rotating projected torque through 35 e-folds.
            s=np.linspace(-35.,0.,32769)
            return -1j*V*np.trapezoid(np.exp(s+1j*(rho2-omega)*s/delta),s)
        a,b=probe(0),probe(1)
        ratio=(a*b.conjugate()).imag/(M*M/2)
        ctrl=(a*probe(-1).conjugate()).imag/(M*M/2)
        errors.append(abs(ratio-1))
        print('k %.2f   e %.3f   ratio %.7f   opposite side %.7f'%(k,eps,ratio,ctrl))
        assert ctrl<-.75
    assert errors[-1] < .025 and errors[-1]<.4*errors[0]
print('PASS two angular impulses approach the predicted determinant with signed control')
