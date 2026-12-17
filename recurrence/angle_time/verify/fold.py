"""Direct orbit quadrature with a complex test. Check the frozen orbit
harmonic series against the one-turn formula and perturb velocity at fixed
position. Holding the ratio fixed restores the second power of the pole."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from osc import Model

m=Model(1.5,.013)
a,c=.54,7.8
p,_=m.period(a,c,True)
E=m.Eder(a,c)[0]
x=2.45
ell=2*E*a-m.B(a)
u=np.sqrt((2*E*x-m.B(x)-ell)/x)
omega=2*np.pi/p
def orbit(w):
    e=.5*(w*w+(m.B(x)+ell)/x)
    f=lambda s:2*e*s-m.B(s)-ell
    lo=brentq(f,0,x)
    hi=brentq(f,x,24.)
    T=m.period(lo,hi,True)[0]
    def rhs(t,h):
        return 2*h[1],2*e-m.P(h[0]).item()
    sol=solve_ivp(rhs,(0,T),(x,w*np.sqrt(x)),method="DOP853",
                  rtol=2e-12,atol=2e-14,dense_output=True)
    assert sol.success
    def V(t):
        s=sol.sol(t)[0]
        return np.exp(-.25*s)+.21j*s
    return T,V
grid,weight=np.polynomial.legendre.leggauss(96)
def calc(data,z,nu):
    T,V=data
    t=(1+grid)*T*.5
    return -1j*(T*.5)*np.dot(weight,np.exp(-1j*z*nu*t)*V(t))/(-np.expm1(-1j*z*nu*T))
data=orbit(u)
h=3e-7
dplus,dminus=orbit(u+h),orbit(u-h)
def diff(z,f):
    return (calc(dplus,z,f(dplus[0]))-calc(dminus,z,f(dminus[0])))/(2*h)
n=2048
freq=np.fft.fftfreq(n)*n*omega
coeff=np.fft.fft(data[1](p*np.arange(n)/n))/n
print(f"p {p:.8f}, J {np.sqrt(ell):.8f}, w {u:.8f}, dp/dw {(dplus[0]-dminus[0])/(2*h):.6f}")
err=[]
for ratio in (.86,1.,1.21):
    for z in (omega-.04j,2.3*omega-.15j):
        sol=calc(data,z,ratio)
        ref=np.sum(coeff/(freq-ratio*z))
        err.append(abs(sol-ref)/abs(ref))
        if ratio!=1:
            bad=np.sum(coeff/(freq-z))
            assert abs(sol-bad)>1e-2*abs(sol)
print(f"worst relative folded-vs-Fourier error {max(err):.2g}")
assert max(err)<3e-8
print("width   material_slope   fixed_slope  ratio")
mag=[]
width=2.**(-np.arange(5,13))
for y in width:
    z=omega-1j*y
    A=abs(diff(z,lambda T:p/T))
    B=abs(diff(z,lambda T:1.))
    print(f"{y:.7f} {A:13.5e} {B:13.5e} {B/A:9.3f}")
    mag.append([A,B])
powers=-np.polyfit(np.log(width[-5:]),np.log(mag[-5:]),1)[0]
print("inverse width powers",*(f"{x:.4f}" for x in powers))
assert np.max(abs(powers-[1.,2.]))<.04
print("PASS the material derivative loses one pole, and the frozen-ratio control loses two")
