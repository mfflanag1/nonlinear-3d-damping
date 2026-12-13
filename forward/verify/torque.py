"""Quadrupole Galerkin solve, orbit quadrature and independent slow rotation.
The slow equation is an implication under a small-error hypothesis.
This is not an evolution of the nonlinear Cauchy problem.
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
    # Move actual normals from a uniform grid. Probe n2*n3 after precession.
    # Integrate over the probe's physical in-plane longitude independently.
    nz,wz=gauss(10,-1,1)
    lon=np.arange(16)*pi/8
    z=np.repeat(nz,16); lng=np.tile(lon,10)
    wt=np.repeat(wz/32,16)
    s=np.sqrt(1-z*z)
    normal=np.array([s*np.cos(lng),s*np.sin(lng),z])
    direction=normal[0]*(5*z*z-1)
    assert np.max(abs(normal@(wt*direction)))<1.e-13
    aa=np.arange(8)*pi/4
    x2=z[:,None]*np.sin(lng[:,None])*np.cos(aa)+np.cos(lng[:,None])*np.sin(aa)
    x1=z[:,None]*np.cos(lng[:,None])*np.cos(aa)-np.sin(lng[:,None])*np.sin(aa)
    x3=-s[:,None]*np.cos(aa)
    angular1=(x1*x3).mean(axis=1)
    angular2=(x2*x3).mean(axis=1)
    def probe(time,eta):
        angle=-time*(ub[keep]/j[keep])[:,None]*z
        ang=(angular2*np.cos(angle)+angular1*np.sin(angle))@(wt*(z*z-1/3+eta*direction))
        return (mu[keep]*zeta[keep]*ub[keep])@ang
    dt=.002
    calc=lambda eta:(probe(dt,eta)-probe(-dt,eta))/(2*dt)
    ratio=calc(1.)/target
    assert target>0 and abs(ratio-1)<1.e-6
    assert abs(calc(0.)/target)<1.e-8 and abs(calc(-1.)/target+1)<1.e-6
    print("k=%.5f n=%d dim=%d gap=%.6f torque=%.9e ratio=%.10f"%(k,n,dim,gap,target,ratio))
    return target
for k in (1.2,(1+np.sqrt(6))/2,2.5):
    R,Y=star(k)
    vals=[solve(k,R,Y,n,dim) for n,dim in ((32,8),(52,12),(78,16))]
    assert abs(vals[2]/vals[1]-1)<.015
print("PASS annular actions, phase normalization, angular momentum, torque, zero and reversed controls.")
