"""Two transfers in a scalar continuum model. No stellar PDE is solved.

The interaction potential is sum v_j cos(j theta), j=1..3, x=2-I.
We solve the kinetic variation through second order in the amplitude
of a prescribed winding profile. Linear self-consistency is retained at
every order. The continuum prediction uses principal values, not the grid
propagator. Fourier coefficients throughout are complex, positive mode.
"""
import numpy as np
from scipy.special import dawsn
pi=np.pi
v=np.array([0.,1.,.90,.80,0.])
M=.110
sig=.073
def W(x):
    return M/(sig*np.sqrt(2*pi))*np.exp(-.5*((x-2.)/sig)**2)
def amp(x):
    # a=P chi and derivative with respect to I, not x.
    d=x-2.
    a=W(x)/x*np.exp(-.5*(d/.064)**2)
    return a,a*(1/x+d/sig**2+d/.064**2)
def principal(q):
    return M*np.sqrt(2)/sig*dawsn((q-2.)/(np.sqrt(2)*sig))
def response(n,x):
    lam=n*x
    K=0j
    for j in (1,2,3):
        p=lam/j
        K+=v[j]**2/4*(-principal(-p)-principal(p)
                              +1j*pi*(W(p)-W(-p)))
    return 1/(1-K)
def prediction(u,feedback=True):
    # Positive-frequency density on each arriving time band, then
    # continuous inverse Fourier integration at the requested offsets.
    x=np.linspace(1.45,2.55,4001)
    a=amp(x)[0]
    def arrival(n,hn):
        return (2*pi/n)*hn*(v[n]/2)*(response(n,x) if feedback else 1)
    Z3=arrival(3,a/2)
    L3=1j*3*x*(v[3]/2)*Z3
    h2=-1j*2*(-1/x)*a/2*L3
    Z2=.5*arrival(2,h2)
    L2=1j*2*x*(v[2]/2)*Z2
    h1=-1j*(-1/x)*a/2*L2
    Z1=1.5*arrival(1,h1)
    def read(n,z):
        return (n/pi)*(x[1]-x[0])*np.real(np.exp(-1j*n*u[:,None]*x)@z)
    return read(2,Z2),read(1,Z1)

def kinetic(T,dt,nx,u):
    # Free rotation and trapezoidal source kicks in the original time.
    # Neither transfer time occurs in the evolution, only in measurements.
    x=np.linspace(1.38,2.62,nx)
    dx=x[1]-x[0]
    t0=T-52.
    freq=np.arange(1,4)
    rot=np.exp(-1j*dt*x[:,None]*freq)
    linear=.5j*W(x)[:,None]*(freq*v[freq])
    a,da=amp(x)
    # The coefficients of -V'(theta) in the product with the profile.
    def mult(j):
        return -.5j*j*v[abs(j)]
    lower,upper=mult(freq-1),mult(freq+1)
    h=np.zeros((3,nx,3),dtype=complex)
    h[0,:,2]=.5*a*np.exp(-3j*x*(t0-T))
    def field():
        return dx*(h.real.sum(axis=1)@v[1:4])
    out=[field()]
    phase=np.exp(-1j*t0*x)
    for i in range(round((3*T+13-t0)/dt)+1):
        D=out[-1]
        t=t0+i*dt
        A=.5*(da+1j*t*a)*phase
        winding=A[:,None]*lower+A.conj()[:,None]*upper
        kick=linear*D[:,None,None]
        kick[1:]+=winding*D[:2,None,None]
        # Instantaneous field of each source vanishes by antisymmetry.
        h+=kick*(dt if i else dt/2)
        h*=rot
        phase*=rot[:,0]
        out.append(field())
    out=np.array(out)
    def pick(n,c):
        return out[np.rint((c+u-t0)/dt).astype(int),n]/T**n
    return pick(1,1.5*T),pick(2,3*T)
u=np.arange(-9,9.01,.5)
goal=prediction(u)
bare=prediction(u,False)
def error(a,b):
    return np.linalg.norm(a-b)/np.linalg.norm(b)
print("scalar action continuum with 3 observed harmonics")
runs=[]
for config in [(80,.10,520),(160,.05,900),(240,.05,1120),(240,.025,1280)]:
    # sample offsets must be on the time grid
    T,dt,nx=config
    p=kinetic(T,dt,nx,u)
    runs.append(p)
    e=[error(a,b) for a,b in zip(p,goal)]
    print(f"T={T} dt={dt:.3f} nodes={nx} rel1={e[0]:.5g} rel2={e[1]:.5g} "
          f"peaks={max(abs(p[0])):.6g},{max(abs(p[1])):.6g}")
mesh=max(error(a,b) for a,b in zip(runs[-2],runs[-1]))
extrap=max(error(3*a-2*b,c) for a,b,c in zip(runs[-1],runs[1],goal))
print(f"fixed_T_grid_change={mesh:.6g} two_delay_extrapolation={extrap:.6g}")
assert mesh<.01 and extrap<.01
print("control errors, final time window")
bad=[error(p[1],bare[1]),error(p[1],-goal[1]),
     error(p[1],goal[1]*2/3),error(p[1],np.roll(goal[1],3))]
print("no_feedback sign unit_lag shifted", *(f"{a:.4f}" for a in bad))
assert max(e)<.04 and min(bad)>.23
print("PASS direct kinetic time steps versus independent two-transfer dispersion integral and four controls")

