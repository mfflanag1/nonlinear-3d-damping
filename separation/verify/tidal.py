"""Kinetic quadrupole response and Newton force coefficient.
Use actual Lane--Emden orbits. Basis convention from satellites of a
common star, unit angular L2 harmonic. No full nonlinear time evolution.
"""



import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre,beta
from scipy.optimize import brentq
from scipy.special import eval_jacobi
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
    sol=solve_ivp(eq,(e,350),[1-e*e/6,-e/3],method="DOP853",events=stop,
                  atol=2.e-15,rtol=2.e-13,dense_output=True)
    R=sol.t_events[0][0]
    grid=R*(np.linspace(0,1,32001)**1.8)
    vals=sol.sol(np.maximum(grid,e))[0]
    vals[grid<e]=1-grid[grid<e]**2/6
    vals[0]=1.
    return R,CubicSpline(grid,vals)



def solve(k,R,Y,n,dim):
    N=k+1.5
    norm=1/(16*pi*pi*np.sqrt(2)*beta(1.5,k+1))
    orders=np.arange(dim)
    def basis(r):
        return (r/R)[:,None]**2*eval_jacobi(orders,0,4,(2*r/R-1)[:,None])
    r,wr=gauss(160,0,R)
    B=basis(r)
    der=2*B/r[:,None]+(2/R)*(r/R)[:,None]**2*(orders+5)/2*eval_jacobi(
        np.maximum(0,orders-1),1,5,(2*r/R-1)[:,None])*(orders>0)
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
            rows.append([mu,p,*mean])
    rows=np.array(rows)
    mu,p=rows[:,:2].T
    avg=rows[:,2:]
    polar=response-gram(avg,mu*p/(16*pi))
    # Unit mass at distance t along the third axis: w=-r^2 P2 / t^3.
    tide=np.zeros(dim)
    tide[0]=-R**2*np.sqrt(4*pi/5)
    v=np.linalg.solve(field-polar,polar@tide)
    gmoment=-(tide+v)@polar@(-tide)
    energy=(tide+v)@polar@(tide+v)-v@field@v
    assert gmoment>0 and abs(energy/gmoment-1)<1.e-9
    # Project the *full* acceleration at two distances, then pair
    # the resulting radial coefficients with the kinetic response.
    u,w=gauss(70,-1,1)
    check=[]
    for distance in [2.3*R,6.7*R]:
        x=r[:,None]
        acc=-(distance+x*u)/(distance**2+2*distance*x*u+x*x)**1.5
        proj=(acc@(w*(3*u*u-1)/2))*2*pi*np.sqrt(5/(4*pi))
        coeff=np.linalg.lstsq(B,proj,rcond=None)[0]
        acc_pair=-(v+tide)@polar@coeff
        check.append(distance**4*acc_pair/gmoment)
    print("k %.2f n %d dim %d  moment %.8g   direct %.9f %.9f"%
          (k,n,dim,gmoment,*check))
    assert max(abs(np.array(check)+3))<1.e-7
    assert min(abs(np.array(check)-3))>5.9
    return gmoment
for k in [1.2,1.5,2.5]:
    R,Y=star(k)
    first=solve(k,R,Y,26,12)
    second=solve(k,R,Y,42,20)
    print("  relative change %.2e"%abs(first/second-1))
    assert abs(first/second-1)<.02
print("PASS positive response, kinetic energy, exact kernel force projection and reversed-sign control.")
