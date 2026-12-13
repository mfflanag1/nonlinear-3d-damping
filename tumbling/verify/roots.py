"""Continuum test of the upper-half-plane sign. Restrict to two FE potentials,
one finite interval of stellar energies and low-j slow channels. Keep the full
static matrix from forms.py. Omit analytic dynamic corrections from other
channels. No logarithm, delta-function replacement, or imposed imaginary
coefficient in the numerical dispersion integral."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq,least_squares
from forms import grid
from edge import diameter
from star import gauss
s,nodes,V,norm,lam=grid(1.5,32,return_basis=True)
def evalv(r):
    return np.column_stack([np.interp(r,nodes,p) for p in V.T])
# Only accelerate the Cartesian trajectory calculation with a radial spline.
rmesh=np.linspace(0.,.85,4001)
acc=s.mass(rmesh[1:])/rmesh[1:]**3
force=CubicSpline(rmesh,np.r_[s.rc**3/(3*s.mc),acc])
def flow(t,Y):
    r=np.hypot(*Y[:2])
    return [Y[2],Y[3],-force(r)*Y[0],-force(r)*Y[1]]
def apo(t,Y):
    return np.dot(Y[:2],Y[2:])
apo.direction=-1
x,w=gauss(136)
def trajectory(R,E,T0,j):
    b=brentq(lambda r:s.U(r)+.5*(j/r)**2-E,.82*R,R)
    sol=solve_ivp(flow,[0,1.45*T0],[b,0.,0.,j/b],events=apo,
                  method='DOP853',rtol=1e-12,atol=2e-14,dense_output=True,max_step=T0/35)
    assert sol.success
    T=sol.t_events[0][-1]
    assert T>.7*T0
    z=sol.sol(T)
    D=np.arctan2(z[1],z[0])%(2*np.pi)
    Om=(2*D-2*np.pi)/T
    t=T*(1+x)/4
    z=sol.sol(t)
    r=np.hypot(*z[:2])
    amp=.5*(w*np.cos(2*np.arctan2(z[1],z[0])+D-Om*(T/2+t)))@evalv(r)
    return Om,T*np.outer(amp,amp)
M0=np.zeros((2,2))
data=[]
q,gq=gauss(14)
for R,weight in zip((1.7+1.25*q)/s.rc,1.25*gq/s.rc):
    E=s.U(R)
    T,g,w0,u=diameter(s,E,156)
    mu=3*np.pi**2*norm*s.k*(-1-E)**(s.k-1)*weight*s.mass(R)/R**2
    avg=w0@evalv(np.sqrt(u))
    M0+=mu*T*np.outer(avg,avg)/g**2
    jmax=.23*np.sqrt(R*s.mass(R))
    js=jmax*np.geomspace(.00025,1,17)
    obs=[trajectory(R,E,T,j) for j in js]
    om=np.array([v[0] for v in obs])
    M=np.array([v[1] for v in obs])
    assert np.all(np.diff(om)>0)
    # Extrapolate from nonzero j. No analytic edge coefficient supplied.
    O=CubicSpline(js,om)
    assert abs(O(0))<2e-8 and abs(O(0,1)/g-1)<.002
    data.append((jmax,O,CubicSpline(js,M),mu))
print("edge form %.9g %.9g %.9g"%(M0[0,0],abs(M0[0,1]),M0[1,1]))
def pencil(z,e,branch,order=10,coarse=False):
    T=np.eye(2)-np.diag(lam)*np.sign(lam[branch])*e/z
    for top,O,M,mu in data:
        if coarse:
            x,w=gauss(80)
            j=(1+x)*top/2
            wt=w*top/2
        else:
            t=brentq(lambda u:O(u)-z.real,0.,top,xtol=1.e-16)
            d=abs(z.imag)/O(t,1)
            x,w=gauss(order)
            grid=np.linspace(-np.arcsinh(t/d),np.arcsinh((top-t)/d),26)
            du=grid[1]-grid[0]
            u=(grid[:-1,None]+(1+x)*du/2).ravel()
            j=t+d*np.sinh(u)
            wt=np.tile(w*du/2,len(grid)-1)*d*np.cosh(u)
        freq=O(j)
        obs=freq/(freq-z)+(-freq)/(-freq-z)-2
        T-=mu*np.einsum('i,ijk->jk',wt*j*obs,M(j))
    return np.linalg.det(T)
for branch in (0,1):
    a=abs(lam[branch])
    b=M0[branch,branch]
    ratios=[]; shifts=[]
    for e in (.16,.08,.04,.02):
        if branch==1:
            e=e/4
        # Start in the upper half plane at an arbitrary scaled height.
        scale=e**3*a**3*b
        def solve(n):
            def fun(u):
                z=e*a+scale*complex(*u)
                d=pencil(z,e,branch,n)*e*a/scale
                return [d.real,d.imag]
            out=least_squares(fun,[1.,.1 if n==10 else 20.],bounds=([-np.inf,.0001],[np.inf,np.inf]),
                              jac='3-point',diff_step=.005,xtol=5e-10)
            assert np.linalg.norm(fun(out.x))<.001
            return complex(*out.x)
        u=solve(10)
        v=solve(16)
        z=e*a+scale*v
        ratios.append(v.imag/np.pi)
        shifts.append(v.real)
        miss=abs(pencil(z,e,branch,coarse=True))*e*a/scale
        print("branch %d e %.4f root %.9g %+.9gi cubic ratio %.6f two-grid %.2g unresolved %.3g"%
             (branch,e,z.real,z.imag,ratios[-1],abs(u-v),miss))
        assert z.imag>0 and abs(u-v)<.002 and miss>.1
    slope=(shifts[-1]-shifts[-2])/np.log(2)
    print("scaled real shift derivative %.6f"%slope)
    assert abs(ratios[-1]-1)<.03 and abs(slope-2)<.09
print("PASS direct continuum integrals, positive imaginary parts and logarithmic real shifts.")
