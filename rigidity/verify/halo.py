"""Self-consistent two-power equilibria. Observe the coupling of two
radial potential tests to a resonant exterior population. This probes
the small coefficient in the gap estimate, not an operator norm."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import beta
from star import Star,gauss
k=1.06
s=Star(k)
H=-.095
u0=float(s.U(0.))
c0=float(s.rho(0.))/(-1-u0)**(k+1.5)
cb=4*np.pi*np.sqrt(2)*beta(1.5,4.)
tau=1.63
n=8
target=2*np.pi*n/tau
z,w=gauss(144)
def sample(lam):
    def eq(r,Y):
        U,m,b=Y
        unit=4*np.pi*r*r
        outer=unit*lam*cb*max(0,H-U)**4.5
        return [m/r**2,unit*c0*max(0,-1-U)**(k+1.5)+outer,outer]
    data=solve_ivp(eq,[1e-8,14.],[u0,0.,0.],rtol=3e-13,atol=3e-15,
                   max_step=.085,dense_output=True,method='DOP853')
    assert data.success
    def U(r): return data.sol(r)[0]
    edge=brentq(lambda r:U(r)-H,2.,14.)
    mass=data.sol(edge)[2]
    def trial(y,e,full=False):
        l=2*y*y*(e-U(y))
        apo=brentq(lambda r:2*(e-U(r))-l/r**2,1.1,edge)
        phi=(z+1)*np.pi/2
        r=y+(apo-y)*np.sin(.5*phi)**2
        dt=np.pi/4*(apo-y)*np.sin(phi)/np.sqrt(2*(e-U(r))-l/r**2)
        period=2*w@dt
        if not full: return period
        def chord(u,Y):
            r=y+(1-y)*u*u
            if u<1e-4:
                dt=2*np.sqrt((1-y)/(2*l/y**3-2*data.sol(y)[1]/y**2))
            else:
                dt=2*(1-y)*u/np.sqrt(2*(e-U(r))-l/r**2)
            a=dt*(1-r*r)**2*np.cos(tau*Y[0])
            return [dt,a,r*r*a]
        path=solve_ivp(chord,[0,1],[0.,0.,0.],method='DOP853',rtol=3e-9,atol=2e-13)
        assert path.success
        return 2*path.y[1:,-1]/period
    matrix=np.zeros((2,2))
    for y in [.075,.22,.47,.68,.85]:
        e=brentq(lambda v:trial(y,v)-target,-.235,-.12)
        step=1e-4
        der=(trial(y,e+step)-trial(y,e-step))/(2*step)
        L_y=4*y*(e-U(y))-2*data.sol(y)[1]
        assert der>0 and L_y>0 and -1<e<H
        coeff=trial(y,e,True)
        # Positive quadrature of trace Gram form. Common constants suppressed.
        weight=target**2*L_y/der
        matrix+=weight*(lam*3*(H-e)**2)*np.outer(coeff,coeff)
    ev=np.linalg.eigvalsh(matrix)
    print("lambda %.1e radius %.6f mass/lambda %.5g Gram/lambda %.6g %.6g"%
          (lam,edge,mass/lam,ev[0]/lam,ev[1]/lam))
    assert ev[0]>0 and mass>0
    return np.r_[mass,ev]/lam
a,b,c=[sample(x) for x in [1e-6,1e-7,1e-8]]
assert np.max(abs(c/b-1))<.01 and np.max(abs(c/b-1))<.3*np.max(abs(b/a-1))
assert min(10*b/c)>9.
print("PASS diluted self-consistent equilibria, linear mass and two-test resonant coupling.")

