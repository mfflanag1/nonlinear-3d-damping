"""Adaptive prescribed density pulses in a Lane--Emden potential.
Newton's equation for the test particle, no claim of Vlasov transport for the source.
"""
import numpy as np
from scipy.integrate import solve_ivp,trapezoid
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from orbits import Orbit,gx,gw

star = Orbit(1.5)
R,M = star.rmax, -star.umax*star.rmax
A = 128.
eps = .004
start,goal = star.umax-.00015,star.umax+.00015
def potential(r):
    return np.where(r<=R,star.pot(r),-M/np.maximum(r,1.e-8))
def phi(y):
    return np.maximum(4*(y-1)*(2-y),0.)**4
def ramp(y):
    return np.clip(y,0.,1.)**5*(126-420*np.clip(y,0.,1.)+540*np.clip(y,0.,1.)**2
                                     -315*np.clip(y,0.,1.)**3+70*np.clip(y,0.,1.)**4)
def h(z):
    return ramp((z-.3)/.4)*ramp(6.-z)

def duration(e,x):
    # Free time to positive apocenter, from x, removing the simple root.
    r0=brentq(lambda r:potential(r)-e,2.,R+2.)
    r=r0-(r0-x)*((1+gx)/2)**2
    return (r0-x)*np.dot(gw,(1+gx)/2/np.sqrt(2*(e-potential(r))))
def shoot(sign,n):
    t,E = A,start
    out=[]
    for i in range(n):
        d=1/np.sqrt(t)
        v0=np.sqrt(2*(E-potential(0.)))
        def rhs(u,y):
            z,v=y
            return [v,d*(-star.slope(z*d)+sign*eps*d*h(z)*phi(u))]
        sol=solve_ivp(rhs,[0,2],[0.,v0],method='DOP853',rtol=2.e-13,
                      atol=5.e-15,max_step=.13)
        assert sol.success
        z,v=sol.y[:,-1]
        Enew=potential(d*z)+v*v/2
        out.append((t,d,Enew,Enew-E,(Enew-E)*t/eps))
        assert v>1.3 and h(z)>.99
        if Enew>goal: break
        t+=2*d+duration(Enew,z*d)+duration(Enew,0.)
        E=Enew
    return np.array(out)
hits=shoot(1,600)
control=shoot(-1,len(hits))
t,d,e,gain,scaled=hits.T
print(f"pulses {len(t)} time {t[0]:.1f} to {t[-1]:.3f} gap {goal-start:.7f}")
print(f"gain {e[-1]-start:.8f} inward control {control[-1,2]-start:.8f}",
      f"scaled kick {scaled.min():.6f} to {scaled.max():.6f}")
assert e[-1]>goal and (control[:,2]<start).all() and 10<len(t)<600
assert scaled.min()>.5 and scaled.max()<.65
# Poisson source correction, using numerical differentiation in the rescaled ball.
z=np.linspace(.001,6.1,24000)
delta=-np.gradient(z**2*h(z),z)/z**2
rho=(star.umax-star.pot(d[0]*z))**3
print(f"minimum rescaled density {(rho+eps*delta).min():.4f}",
      f"mass residual {abs(trapezoid(z*z*delta,z)):.2e}")
assert min(rho+eps*delta)>.6 and abs(trapezoid(z*z*delta,z))<1.e-9
# Select the full first scale and directly integrate its time-frequency energy.
inside=t<2*A
tt,dd=t[inside],d[inside]
assert tt[-1]+2*dd[-1]<2*A
Ih=trapezoid(z*z*h(z)**2,z)
Ip=gw@phi(1.5+gx/2)**2/2
total=eps**2*Ih*Ip*np.sum(dd**6)
x=(1+gx)*3.1*dd[0]
radial=eps*dd[:,None]*h(x[None,:]/dd[:,None])
gram=(radial*(3.1*dd[0]*gw*x**2))@radial.T
def within(w0,w1,n):
    freq=np.linspace(w0,w1,n)*np.sqrt(A)
    v=np.outer(freq,dd)
    kernel=np.exp(-1j*v*(1.5))
    for_arg=np.linspace(-.5,.5,1601)
    # Prototype real Fourier transform of the pulse about its midpoint.
    nodes=np.linspace(0.,w1,513)
    values=trapezoid(np.cos(nodes[:,None]*for_arg)*phi(1.5+for_arg),for_arg,axis=1)
    amp=kernel*dd*CubicSpline(nodes,values)(v)*np.exp(-1j*np.outer(freq,tt))
    return trapezoid(np.real(np.sum((amp@gram)*amp.conj(),axis=1)),freq)/(np.pi*total)
frac=within(.125,8.,18001)
off=within(64.,72.,18001)
print(f"scaled norm {A*np.sqrt(total):.6f} temporal band fraction {frac:.5f}",
      f"remote band {off:.3e}")
assert .4<frac<1.0001 and off<.00001
print("PASS causal passage times, signed Newton work, Poisson mass and band control")
