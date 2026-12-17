"""Check the primitive radial circle on physical Lane-Emden orbits.
The Hamiltonian vector field is built from action finite differences.
A separate auxiliary test distinguishes strong visits from weak mixing."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp,quad
from turns import Star
pi=np.pi

def check(k,a,R):
    s=Star(k)
    j,E=s.turns(a,R)
    mid=R*(1+a)/2
    def action(E,j):
        def radial(r): return 2*(E+s.y(r)[0])-(j/r)**2
        l=brentq(radial,1e-5,mid)
        h=brentq(radial,mid,R+.4)
        def wave(t):
            r=l+(h-l)*np.sin(t)**2
            return np.sqrt(max(radial(r),0))*(h-l)*np.sin(2*t)
        return quad(wave,0,pi/2,epsabs=1.e-13,epsrel=1.e-13)[0]/pi
    def slope(b,c):
        h=1.e-4
        def p(u): return action(E+b*u,j+c*u)
        return (8*(p(h)-p(-h))-(p(2*h)-p(-2*h)))/(12*h)
    def cycle(iq,jq):
        def rhs(t,z):
            X,Y,U,V,A=z
            r=np.hypot(X,Y)
            g=s.y(r)[1]/r
            dx=iq*U-jq*Y
            dy=iq*V+jq*X
            return dx,dy,iq*g*X-jq*V,iq*g*Y+jq*U,U*dx+V*dy
        start=[R,0.,0.,j/R,0.]
        sol=solve_ivp(rhs,[0.,2*pi],start,method="DOP853",rtol=2e-13,atol=1.e-14)
        assert sol.success
        return np.linalg.norm(sol.y[:4,-1]-start[:4]),sol.y[-1,-1]/(2*pi)
    I=action(E,j)
    ie,ij=slope(1,0),slope(0,1)
    err,measured=cycle(ie,ij)
    gap,_=cycle(ie,0.)
    wrap,added=cycle(ie,ij+1.)
    print("k %.2f j %.4f close %.2g integral %.2g untwisted %.4f added winding %.5f"%
          (k,j,err,abs(measured-I),gap,added-I))
    assert max(err,abs(measured-I),wrap,abs(added-I-j))<3.e-7
    assert gap>.1 and abs(added-I)>.01
for k in [1.1,2.,3.4]:
    for a in [.12,.65]: check(k,a,2.4)

# Free shear u->theta+ut on a regular frequency chart. Weak moments
# disappear, though the phase norm and a separation at later times persist.
u=(np.arange(32768)+.5)/32768.
f=lambda t:np.exp(1j*u*t)
cor=abs(np.mean(f(4004.)))
gap=np.linalg.norm(f(8008.)-f(4004.))/np.sqrt(len(u))
print("weak moment %.4g strong separation %.6f"%(cor,gap))
assert cor<.001 and gap>1.4
# A small canonical translation of the action variable on a cylinder
# has identity derivatives and fails preservation of the Liouville integral.
theta=np.linspace(0.,2*pi,2049)
def integrate(I): return np.sum((I[1:]+I[:-1])*.5*np.diff(theta))
up=integrate(.4+.01+.02*np.cos(theta))
lo=integrate(.4+.02*np.cos(theta))
assert abs(up-lo)>.06
print("nonexact canonical shift, Liouville defect %.6f"%(up-lo))
print("PASS primitive stellar cycles, additional winding, weak mixing and exactness controls")
