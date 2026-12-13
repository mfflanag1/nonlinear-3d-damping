"""Galerkin diagnostic for the self-consistent slow equation.
The potential is truncated at degree two. The radial quadrature is based
on the earlier forward/verify/torque.py. No full Cauchy evolution here.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre,beta
from scipy.optimize import brentq
from numpy.polynomial.legendre import legvander,legder,legval
pi=np.pi

def gauss(n,a,b):
    x,w=roots_legendre(n)
    return (a+b)/2+x*(b-a)/2,w*(b-a)/2

def star(k):
    N=k+1.5
    def eq(r,y):return [y[1],-2*y[1]/r-max(y[0],0.)**N]
    def stop(r,y):return y[0]
    stop.terminal=True
    e=1.e-6
    sol=solve_ivp(eq,(e,150),[1-e*e/6,-e/3],method="DOP853",events=stop,
                  atol=2.e-15,rtol=2.e-13,dense_output=True)
    R=sol.t_events[0][0]
    grid=np.linspace(0,R,32001)
    vals=sol.sol(np.maximum(grid,e))[0]
    vals[0]=1.
    return R,CubicSpline(grid,vals)

def bump(t):
    return 0. if abs(t)>=1 else np.exp(1.-1./(1.-t*t))

def solve(k,R,Y,n,dim):
    N=k+1.5
    norm=1/(16*pi*pi*np.sqrt(2)*beta(1.5,k+1))
    def basis(r):
        return (r/R)[:,None]**2*legvander(2*r/R-1,dim-1)
    r,wr=gauss(160,0,R)
    B=basis(r)
    der=2*B/r[:,None]+(2/R)*(r/R)[:,None]**2*legval(
        2*r/R-1,legder(np.eye(dim),axis=0)).T
    def gram(x,w):return x.T@(w[:,None]*x)
    # Unit surface L2 harmonic. Exterior decaying tail u(R)*(R/r)^3.
    field=(gram(der,r*r*wr)+6*gram(B,wr)+3*R*np.ones((dim,dim)))/(4*pi)
    response=gram(B,wr*r*r*N*Y(r)**(N-1)/(4*pi))
    en,we=gauss(n,0,1)
    frac,wf=gauss(n,0,1)
    theta,wtheta=gauss(64,0,pi)
    rows=[]
    for e,de in zip(en,we):
        rc=brentq(lambda r:Y(r)+r*Y(r,1)/2-e,0,R,xtol=2.e-14)
        jc2=-rc**3*Y(rc,1)
        for l,dl in zip(frac,wf):
            j2=jc2*l
            def turn(x):return 2*x*x*(Y(x)-e)-j2
            rp=brentq(turn,0,rc,xtol=2.e-14)
            ra=brentq(turn,rc,R,xtol=2.e-14)
            rad=(rp+ra)/2-(ra-rp)*np.cos(theta)/2
            dt=wtheta*(ra-rp)*np.sin(theta)*rad/np.sqrt(turn(rad))
            Tr=dt.sum()
            mean=dt@basis(rad)/Tr
            mu=4*pi*pi*Tr*de*dl*jc2
            p=k*norm*e**(k-1)
            zeta=norm*bump((e-.5)/.36)*bump((l-.52)/.39)
            rows.append([mu,p,zeta,np.sqrt(j2),*mean])
    rows=np.array(rows)
    mu,p,zeta,j=rows[:,:4].T
    avg=rows[:,4:]
    assert abs((p@mu)/(wr@(N*r*r*Y(r)**(N-1)))-1)<.01
    M=field-response+gram(avg,mu*p/(16*pi))
    rhs=avg.T@(mu*zeta)/(8*pi)
    from scipy.linalg import eigvalsh
    gap=eigvalsh(M,field)[0]
    assert gap>.35
    co=np.linalg.solve(M,rhs)
    ub=avg@co
    assert co@rhs>0 and np.linalg.norm(M@co-rhs)<1.e-10
    target=4/105*np.dot(mu*zeta,ub**2/j)
    keep=zeta>0
    pub=ub[keep]; a=avg[keep]; mass=mu[keep]*zeta[keep]; j=j[keep]
    z,w=gauss(6,-1.,1.)
    angle=np.arange(12)*pi/6
    z=np.repeat(z,12); w=np.repeat(w/24,12); phi=np.tile(angle,6)
    x=np.cos(phi)*np.sqrt(1-z*z); y=np.sin(phi)*np.sqrt(1-z*z)
    h=w*(z*z-1/3+x*(5*z*z-1))
    v0=np.stack((x,y,z),axis=-1)
    P0=np.broadcast_to(v0,(len(j),len(x),3)).copy()
    action_matrix=np.linalg.solve(M,a.T*mass[None,:]/(8*pi))
    def stress(P):
        e=7.5*np.einsum("a,iaj,iak->ijk",h,P,P)
        return e-np.eye(3)*(e.trace(axis1=1,axis2=2)/3)[:,None,None]
    def solve_field(P):
        q=stress(P).reshape(len(j),9)
        coef=action_matrix@q
        return (a@coef).reshape(-1,3,3)
    b0=solve_field(P0)
    assert np.max(abs(b0-pub[:,None,None]*np.diag([-1.,-1.,2.])/3))<1.e-11
    def energy(P):
        return np.einsum('i,ijk,ijk',mass,stress(P),solve_field(P))
    def mom(P):
        return np.einsum('i,a,iaj->j',mass*j,h,P)
    def flow(P,frozen=False):
        b=b0 if frozen else solve_field(P)
        return np.cross(P,np.einsum('ijk,iak->iaj',b,P))/j[:,None,None]
    def probe(P):
        return -.5*np.einsum('i,a,ia,ia',mass*pub,h,P[:,:,1],P[:,:,2])
    omega=max(abs(pub)/j)
    dt=.00005/omega
    der=(probe(P0+dt*flow(P0))-probe(P0-dt*flow(P0)))/(2*dt)
    assert abs(der/target-1)<1.e-7
    # Observe degree four directly in physical space without inserting
    # the great-circle coefficient. Derivative at zero is exact for this
    # truncation, as the initial field is purely degree two.
    def probe4(P,weights):
        # second and third coordinates of a uniform circle orthogonal to P
        e1=np.cross(P,[0.,0.,1.])
        e1/=np.linalg.norm(e1,axis=-1)[:,:,None]
        e2=np.cross(P,e1)
        avg=0.
        for angle in np.arange(12)*pi/6:
            pos=e1*np.cos(angle)+e2*np.sin(angle)
            avg+=pos[:,:,1]*pos[:,:,2]*(7*pos[:,:,2]**2-3)/12
        return np.einsum('i,a,ia',mass*pub,weights,avg)
    def derivative4(weights):
        def adv(t):
            pos=P0+t*flow(P0)
            return pos/np.linalg.norm(pos,axis=-1)[:,:,None]
        return (probe4(adv(dt),weights)-probe4(adv(-dt),weights))/(2*dt)
    target4=-np.dot(mass,pub**2/j)/21
    measured=derivative4(h)
    even=derivative4(w*(z*z-1/3))
    print("  degree four derivative ratio %.9f   even control %.2e"%
          (measured/target4,abs(even/target4)))
    assert abs(measured/target4-1)<1.e-7 and abs(even/target4)<1.e-7
    def rk4(steps,frozen):
        P=P0.copy();dt=2/(omega*steps)
        for _ in range(steps):
            k1=flow(P,frozen)
            k2=flow(P+.5*dt*k1,frozen)
            k3=flow(P+.5*dt*k2,frozen)
            k4=flow(P+dt*k3,frozen)
            P+=dt*(k1+2*k2+2*k3+k4)/6
        return P
    low,high,static=rk4(12,False),rk4(24,False),rk4(24,True)
    raw=abs(energy(static)/energy(P0)-1)
    err=abs(energy(high)/energy(P0)-1)
    ang=np.linalg.norm(mom(high)-mom(P0))/np.sum(abs(mass*j))
    fine=np.max(np.linalg.norm(high-low,axis=2))
    change=np.linalg.norm(solve_field(high)-b0)/np.linalg.norm(b0)
    print("k=%.5f actions=%d  initial derivative ratio %.9f   field change %.5f"%(k,len(j),der/target,change))
    print("  energy error %.3e  momentum %.3e  step diff %.3e  frozen control %.3e"%(err,ang,fine,raw))
    assert change>.02 and raw>1.e-4 and fine<1.e-4
    assert err<5.e-6 and err<raw/100 and ang<1.e-10
for k in (1.2,(1+np.sqrt(6))/2,2.5):
    R,Y=star(k)
    solve(k,R,Y,18,10)
print("PASS feedback, degree two and four derivatives, temporal refinement and frozen-field control.")

