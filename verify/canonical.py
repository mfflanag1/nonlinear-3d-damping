"""Independent quadratic tests. Kinetic energy from a double bracket
versus integration by parts on actual Lane-Emden stars. For the angular
generators evolve orbital normals and measure spin and a spatial harmonic.
The angular time variable absorbs the positive action prefactor."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from star import Star

def radial(s,N):
    # Interior compact C^4 cutoff and g=x1*x2*chi(E). Integrate the two
    # formulae using different angular moments. Omit common area factors.
    q,W=roots_legendre(N)
    t=(q+1)/2
    R=1.25/s.rc
    r=R*t[:,None]
    U=s.U(r.ravel())[:,None]
    K=s.mass(r.ravel())[:,None]/r**3
    top=s.U(R)
    scale=top-s.U(0.)
    vmax=np.sqrt(2*(top-U))
    u=vmax*t
    e=U+u**2/2
    z=(top-e)/scale
    chi=z**5
    cp=-5*z**4/scale
    wt=R*vmax*(W[:,None]*W/4)*r**2*u**2
    G=(-1.-e)**s.k
    p=s.k*(-1.-e)**(s.k-1.)
    # angular averages of {g,{g,E}} and {g,E}^2
    a=2*r**2*u**2/9
    d=chi**2*2*r**2/3+chi*cp*(2*K*r**4/15+a)
    exact=.5*np.sum(wt*p*chi**2*a)
    direct=.5*np.sum(wt*G*d)
    wrong=.5*np.sum(wt*G*(d-chi*cp*a))
    return exact,direct,wrong
for k in (1.05,1.5,2.4,3.25):
    s=Star(k)
    E,D,W=radial(s,84)
    E0,D0,_=radial(s,48)
    assert E>0 and abs(D/E-1)<1.e-7 and abs(E0/E-1)<1.e-7
    assert abs(W/E-1)>.1
    print("k %.2f double bracket %.10f two grids %.10f omitted term %.5f"%(k,D/E,E0/E,W/E))

z,w=roots_legendre(14)
theta=np.arange(40)*np.pi/20
x=np.sqrt(1-z[:,None]**2)*np.cos(theta)
y=np.sqrt(1-z[:,None]**2)*np.sin(theta)
n0=np.stack([x,y,np.broadcast_to(z[:,None],x.shape)],axis=-1).reshape(-1,3)
wt=np.repeat(w/80,40)
def measure(p,t):
    def rhs(_,m):
        n=m.reshape(-1,3)
        x,y,z=n.T
        grad=np.stack([y*z**p,x*z**p,p*x*y],axis=-1)
        return np.cross(grad,n).ravel()
    sol=solve_ivp(rhs,[0.,t],n0.ravel(),method='DOP853',rtol=1.e-12,atol=1.e-14)
    assert sol.success
    n=sol.y[:,-1].reshape(-1,3)
    assert np.max(abs((n*n).sum(axis=1)-1))<1e-11
    # Average of xhat_1^2-xhat_2^2 on the new orbital plane
    return np.array([wt@(n0[:,2]*(n[:,2]-n0[:,2])),
                     wt@(n0[:,2]*(n[:,1]**2-n[:,0]**2))*.5])
for p in (0,1):
    x,y,z=n0.T
    G=(x*x-y*y)*z**p
    spin=-.5*(wt@(G*G))
    density=.5*(wt@(G*(y*y-x*x)))
    for t in (.04,.01,.0025):
        F,B=measure(p,t),measure(p,-t)
        J=(F[0]+B[0])/(2*t*t)
        D=(F[1]-B[1])/(2*t)
        print("J power %d t %.4f spin %.9f projected density %+.9f"%(p,t,J,D))
    assert J<0 and abs(J/spin-1)<2e-6 and abs(D-density)<2.e-6
    assert (p==1 and abs(D)<1e-12) or (p==0 and abs(D)>.1)
print("PASS positive kinetic direction, angular spin signs and parity of the induced quadrupole.")
