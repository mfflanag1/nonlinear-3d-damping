"""Lane-Emden orbits and spherical Poisson problems. No phase synthesis used."""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson, simpson
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre, roots_jacobi, beta, eval_legendre

def star(k,ell):
    n=k+1.5
    def rhs(r,y):
        return [y[1],-max(y[0],0.)**n-2*y[1]/r]
    def edge(r,y):
        return y[0]
    edge.terminal=True
    eps=1.e-6
    solution=solve_ivp(rhs,(eps,150.),[1-eps**2/6,-eps/3],events=edge,
                       method='DOP853',rtol=2.e-13,atol=2.e-15,dense_output=True)
    radius=solution.t_events[0][0]
    r=np.linspace(0.,radius,32001)
    psi,der=solution.sol(np.maximum(r,eps))
    psi[0]=1.; der[0]=0.
    rho=np.maximum(psi,0.)**n/(4*np.pi)
    drho=n*np.maximum(psi,0.)**(n-1)*der/(4*np.pi)
    safe=np.where(r==0.,1.,r)
    acc=CubicSpline(r,np.where(r==0.,-1./3,der/safe))
    potential=CubicSpline(r,psi)
    # Source for Delta V_B with unit-normalized angular harmonic.
    z=(r-1.4)/.72
    source=np.zeros_like(r)
    mask=np.abs(z)<1.
    source[mask]=np.exp(-1./(1-z[mask]**2))
    def poisson(src):
        a=cumulative_simpson(r**(ell+2)*src,x=r,initial=0.)
        b=cumulative_simpson((safe**(1-ell)*src)[::-1],x=-r[::-1],initial=0.)[::-1]
        i=a*safe**(-ell-1)
        j=b*r**ell
        return (-(i+j)/(2*ell+1),((ell+1)*i-ell*j)/(safe*(2*ell+1)))
    B=poisson(source)
    D=poisson(rho*source+drho*B[1])
    def inner(Q,P,weight=None):
        integrand=r*r*Q[1]*P[1]+ell*(ell+1)*Q[0]*P[0]
        if weight is not None:
            return simpson(weight*integrand,x=r)
        return simpson(integrand,x=r)+(ell+1)*radius*Q[0][-1]*P[0][-1]
    bb=inner(B,B); db=inner(D,B); dd=inner(D,D)
    angle=np.sqrt(1-db**2/(bb*dd))
    projection_error=max(abs(db/inner(B,B,rho)-1),abs(dd/inner(B,D,rho)-1))
    assert projection_error<3.e-7 and angle>.05
    # Include the analytic exterior energy in the Poisson identity.
    assert abs(inner(B,B)-(-simpson(B[0]*source*r**2,x=r)))<1.e-8*bb
    # Dropping the gradient projection altogether gives a strictly larger norm.
    unprojected=inner(B,B,rho*rho)
    assert unprojected/dd>1.0001
    print("k=%.2f ell=%d  radius=%.7f   projection error=%.2e  sin(angle)=%.6f  raw/D squared=%.7f"%
           (k,ell,radius,projection_error,angle,unprojected/dd))
    # Pair the unintegrated velocity derivative with each potential at X_{-u}.
    # Uniform rotation of a pair of unit vectors gives P_ell(c)/(4 pi) for
    # the product of the same normalized real harmonic. Differentiate at
    # fixed final position in the direction v to obtain the starting factor.
    xr,wr=roots_legendre(32)
    panels=np.array([0.,.4,.68,.84,1.,1.4,1.8,1.96,2.12,2.4,3.,4.,radius])
    half=np.diff(panels)/2
    rr=(panels[:-1,None]+half[:,None]*(1+xr)).ravel()[:,None,None]
    wr=(half[:,None]*wr).ravel()[:,None,None]
    mu,wm=roots_legendre(10)
    w,ww=roots_jacobi(10,k-1,.5)
    s=((w+1)/2)[None,:,None]
    ws=(ww/(2**(k+.5)*beta(1.5,k+1)))[None,:,None]
    pot=potential(rr)
    speed=np.sqrt(2*pot*s)
    vx=speed*mu
    vy=speed*np.sqrt(1-mu*mu)
    phi=CubicSpline(r,B[0])
    dphi=CubicSpline(r,B[1])
    chi=CubicSpline(r,D[0])
    weights=-(k/pot)*rr**2*pot**n/(4*np.pi)*wr*ws*(wm/2)
    def transport(u):
        # Two-dimensional orbit in its actual stellar potential.
        def ode(y):
            x,z,a,b=y
            mult=acc(np.hypot(x,z))
            return np.array([a,b,mult*x,mult*z])
        y=np.array([rr+np.zeros_like(vx),np.zeros_like(vx),vx,vy])
        dt=-u/5
        for _ in range(5):
            a=ode(y); b=ode(y+.5*dt*a); c=ode(y+.5*dt*b); d=ode(y+dt*c)
            y+=dt*(a+2*b+2*c+d)/6
        x,z=y[:2]; rad=np.hypot(x,z)
        assert rad.max()<radius
        c=x/rad
        pol=eval_legendre(ell,c)
        slope=(ell+1)*.5*jacobi_derivative(ell,c)
        product=(dphi(rr)*vx*pol+(phi(rr)/rr)*vy*slope*z/rad)
        # Divide by -4 pi u times the predicted matrix elements.
        return np.array([(weights*product*phi(rad)).sum()/(u*db),
                         (weights*product*chi(rad)).sum()/(u*dd)])
    errors=[]
    for u in (.08,.04,.02,.01):
        ratios=transport(u)
        errors.append(np.max(np.abs(ratios-1.)))
        print("  u=%.3f  B pair=%.9f  D pair=%.9f"%(u,*ratios))
    assert errors[-1]<.003 and errors[-1]<errors[0]/30
    assert np.min(abs(ratios+1.))>1.9

from scipy.special import eval_jacobi
def jacobi_derivative(ell,x):
    return eval_jacobi(ell-1,1.,1.,x)

for k,ell in ((1.71,2),(2.29,4),(1.43,8)):
    star(k,ell)
print("PASS projection identities, nonparallel response, signed orbital pairing and controls.")

