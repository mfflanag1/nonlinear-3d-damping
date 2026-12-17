"""Height separation and direct stationary averaging on Lane--Emden stars."""
from lane_emden import Star,quad,np,pi
from scipy.special import roots_jacobi
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from itertools import permutations

def floor(s):
    r,dr=quad(0.,s.R,420)
    y=s.y(r)
    F=s.yp(r)
    rho=y**s.n/(4*pi)
    dx=4*pi*dr*r*r
    B=-np.dot(dx,rho*r*F)
    # Independent potential and kinetic normalizations
    pot=-.5*np.dot(dx,rho*(s.e0-y))
    kin=np.dot(dx,rho*3*y/(s.n+1))
    assert max(abs(kin/B-1), abs(pot/B-1))<5e-11
    h=3/(4*pi)*(.6*np.dot(dx,rho**(5/3))/B)**1.5
    ell=(3*rho/(4*pi*h))**(2/3)
    # The pressure derivative dipole is tested by a radial weight.
    chi=y**2
    jet=chi+2*r*y*F
    target=np.dot(dx,rho*ell)-B
    def rhs(t):
        u=1-t*chi
        w=1-t*jet
        assert min(u.min(),w.min())>.05
        ellt=np.maximum(ell+t*chi*r*F,0)
        return (8*pi/15)*h*np.dot(dx,ellt**2.5/u/np.sqrt(w))
    assert abs(target/rhs(0)-1)<1e-10
    deriv=np.dot(dx,rho*(chi*r*F+ell*(2*chi+jet)/5))
    num=(rhs(1e-5)-rhs(-1e-5))/(2e-5)
    assert deriv>0 and abs(num/deriv-1)<1.e-7
    opt=minimize_scalar(rhs,bounds=(-.55,0),method='bounded')
    # Direct oriented velocity quadrature, independent of determinant formula.
    mu,weight=quad(-1.,1.,140)
    def direct(t):
        ellt=np.maximum(ell+t*chi*r*F,0.)
        B=1-t*(chi[:,None]*(1-mu**2)+jet[:,None]*mu**2)
        return h*4*pi/15*np.dot(dx,ellt**2.5*(B**(-1.5)@weight))
    ratio=target/opt.fun
    assert rhs(-opt.x)>target and 1.001<ratio<s.norm/h
    err=abs(direct(opt.x)/opt.fun-1)
    assert err<3e-12
    print(f'k={s.k:g} virial/stellar={h/s.norm:.6f} improved/stellar={h*ratio/s.norm:.6f}',
          f't={opt.x:.5f} gain={ratio-1:.5f} wrong={target/rhs(-opt.x)-1:.5f} angular_err={err:.1e}')
def average(s,n,scale):
    # Cartesian trajectories in individual orbital planes, exact velocity
    # marginal nodes for the polytrope, independent spatial radial quadrature.
    r,wr=quad(0,s.R,3*n)
    w1=wr*r*r*s.y(r)**s.n
    q,w2=roots_jacobi(n,s.k,.5)
    q=(q+1)*.5
    c,w3=quad(-1,1,n)
    weight=(w1[:,None,None]*w2[None,:,None]*w3).ravel()
    weight/=weight.sum()
    r,q,c=[v.ravel() for v in np.meshgrid(r,q,c,indexing='ij')]
    v=np.sqrt(2*q*s.y(r))
    init=np.array([r,0*r,v*c,v*np.sqrt(1-c*c),0*r])
    def rhs(t,state):
        x,y,u,v,obs=state.reshape(init.shape)
        rad=np.hypot(x,y)
        F=scale*s.yp(rad)/rad
        return np.array([u,v,x*F,y*F,np.exp(-.5*rad*rad)]).ravel()
    sol=solve_ivp(rhs,(0,4),init.ravel(),method='DOP853',t_eval=[2.,4.],rtol=5e-11,atol=5e-13)
    assert sol.success
    err=weight @ (sol.y.reshape((5,len(r),2))[4]/sol.t)-weight@np.exp(-.5*r*r)
    return err
def ordering():
    g=np.array([.8,0,.1,.3,.9,.2,0])
    b=np.array([2.,-2.,-.5,1.,-3.,-1.,-4.])
    brute=max(float(np.dot(b,p)) for p in permutations(g))
    optimum=np.dot(np.sort(g),np.sort(b))
    clipped=np.dot(np.sort(g),np.maximum(np.sort(b),0))
    assert abs(optimum-brute)<1e-13 and clipped>optimum+.05
    print(f'permutation support={brute:.6f} clipped control={clipped:.6f}')
if __name__=='__main__':
    for k in (1.05,1.5,2.,2.8,3.25):
        star=Star(k)
        floor(star)
        if k==1.5:
            first=average(star,8,1.)
            actual=average(star,15,1.)
            wrong=average(star,15,.5)
            print('stationarity at T=2,4. coarse / fine / half gravity')
            for a in (first,actual,wrong):print(*(f'{x:+.4e}' for x in a))
            assert np.max(abs(actual))<1.e-7 and np.min(abs(wrong))>1.e-3
    ordering()
    print('PASS virial endpoint separation, direct orbit averages and signed mixing support')
