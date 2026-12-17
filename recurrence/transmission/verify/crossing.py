"""A two-action witness from backward characteristics on a perturbed Lane--Emden star."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star

star=Star(1.5)
E=-.36
_,jc=star.circle(E)
amp=.003
# Smooth prescribed potential, not a solution of the Poisson equation.
def witness(j,N,turn):
    T,Delta=star.orbit(E,j)
    c=star.circle(E)[0]
    r0=star.turns(E,c,j*j)[1]
    def f(t,z):
        r=np.linalg.norm(z[:2])
        return np.r_[z[2:],-z[:2]*star.profile(r)[1]/r**3]
    sol=solve_ivp(f,(0,T),[r0,0.,0.,j/r0],t_eval=T*np.arange(N)/N,
                  rtol=1e-12,atol=1e-13,method="DOP853")
    u=np.arange(N)*2*np.pi/N
    a=u[:,None]-(Delta-np.pi)*np.arange(N)/N
    x0=(sol.y[0]+1j*sol.y[1])*np.exp(1j*a)
    v0=(sol.y[2]+1j*sol.y[3])*np.exp(1j*a)
    def rhs(t,Z):
        x,v=Z.reshape(2,-1)
        r=abs(x)
        assert r.min()>.0002 and r.max()<star.R
        F=amp*np.exp(-((t+5.)/2.9)**2+1j*turn*t)*np.conj(x)
        return np.r_[v,-star.profile(r)[1]*x/r**3+F]
    z0=np.stack([x0,v0]).ravel()
    out=solve_ivp(rhs,(0,-24),z0,rtol=5e-11,atol=1e-12,method='DOP853')
    assert out.success
    x,v=out.y[:,-1].reshape(2,N,N)
    dj=j-abs((np.conj(x)*v).imag)
    return np.mean(np.exp(-2j*u[:,None])*dj)

def determinant(N,spin):
    z1,z2=[witness(j*jc,N,spin) for j in (.09,.58)]
    det=abs((z1*z2.conjugate()).imag)
    print('grid %2d  rotation %.2f  |P| %.7f %.7f  determinant %.8e' %
          (N,spin,abs(z1),abs(z2),det))
    return z1,z2,det
a=determinant(20,.26)
b=determinant(34,.26)
assert b[-1]>1e-7 and abs(a[-1]/b[-1]-1)<.008
# A common phase is invisible to the test, even when both magnitudes are large.
z,w=abs(b[0])*np.exp(.73j),abs(b[1])*np.exp(.73j)
assert abs((z*w.conjugate()).imag)<1e-18
assert abs((z*w).imag)>1e-6
print('PASS two-action rejection on an imposed pulse, common-axis control is accepted')
