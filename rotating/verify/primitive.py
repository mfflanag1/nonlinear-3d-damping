"""Test the compact orbit primitive with a genuine, eccentric stellar orbit.
The local trial field is V=x_1^2-x_2^2 and zeta/p is one near the action.
The radial average is evaluated independently of the Cartesian trajectory.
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
    sol=solve_ivp(eq,(e,150),[1-e*e/6,-e/3],method="DOP853",events=stop,
                  atol=2.e-15,rtol=2.e-13,dense_output=True)
    R=sol.t_events[0][0]
    grid=np.linspace(0,R,32001)
    vals=sol.sol(np.maximum(grid,e))[0]
    vals[0]=1.
    return R,CubicSpline(grid,vals)


def test(k):
    R,Y=star(k)
    e=.39
    def rcirc(e):
        return brentq(lambda r:Y(r)+r*Y(r,1)/2-e,0,R,xtol=2.e-14)
    r=rcirc(e)
    j=np.sqrt(-.77*r**3*Y(r,1))
    theta,wtheta=gauss(64,0,pi)
    def radial(e,j):
        rc=rcirc(e)
        def turn(x):return 2*x*x*(Y(x)-e)-j*j
        rp=brentq(turn,0,rc,xtol=2.e-14)
        ra=brentq(turn,rc,R,xtol=2.e-14)
        rad=(rp+ra)/2-(ra-rp)*np.cos(theta)/2
        dt=wtheta*(ra-rp)*np.sin(theta)*rad/np.sqrt(turn(rad))
        return np.array([dt@(rad**2)/sum(dt),sum(dt),dt@(j/rad**2),rp])
    A,T,advance,rp=radial(e,j)
    step=1.e-4
    Ae=(radial(e+step,j)[0]-radial(e-step,j)[0])/(2*step)
    Aj=(radial(e,j+step)[0]-radial(e,j-step)[0])/(2*step)
    n=np.array([2.,-3.,4.])/np.sqrt(29.)
    z=np.array([0.,0.,1.])
    axis=np.cross(n,z)
    axis/=np.linalg.norm(axis)
    def motion(t,y):
        x=y[:3]
        r=np.linalg.norm(x)
        return np.r_[y[3:],Y(r,1)*x/r]
    traj=solve_ivp(motion,[0.,2.1*T],np.r_[rp*axis,j*np.cross(n,axis)/rp],
        method="DOP853",dense_output=True,atol=1.e-14,rtol=5.e-14)
    assert traj.success
    L=j*n
    omega=.36
    diag=np.array([1.,-1.,0.])
    H=(n*n)@diag
    bL=A*(diag*n-H*n)/j+.5*H*Aj*n+omega*z
    bE=-.5*H*Ae
    spin=omega*bL@np.cross(z,L)
    def F(x,v):
        grad=2*diag*x
        return -bE*np.sum(v*grad,axis=-1)-np.cross(x,grad)@bL-spin
    phi=np.arange(8)*pi/4
    def rotate(x):
        return x[:,None,:]*np.cos(phi)[None,:,None]+np.cross(n,x)[:,None,:]*np.sin(phi)[None,:,None]
    times,w=gauss(144,0,T)
    def primitive(t):
        data=traj.sol(t+times).T
        f=F(rotate(data[:,:3]),rotate(data[:,3:]))
        coeff=np.fft.fft(f,axis=1)/8.
        other=np.max(abs(coeff[:,[1,3,4,5,7]]))
        assert other<1.e-11
        mean=w@coeff[:,0].real/T
        zero=(w*times)@coeff[:,0].real/T
        c=w@coeff[:,2]
        return np.array([zero+2*np.real(c/np.expm1(2j*advance)),
                         zero+2*np.real(c/np.expm1(-2j*advance)),mean])
    err=[];bad=[];means=[];scale=[]
    for t in np.linspace(.05*T,.95*T,9):
        point=traj.sol(t)
        force=F(point[:3],point[3:])
        h=T*1.e-5
        right=primitive(t+h)
        left=primitive(t-h)
        d=(right-left)/(2*h)
        err.append(abs(d[0]-force))
        bad.append(abs(d[1]-force))
        scale.append(abs(force))
        means.append(abs(right[2]))
    rel=max(err)/max(scale);wrong=max(bad)/max(scale)
    print("k=%.6f Delta/pi %.7f  mean %.2e  reversed spin mean %.4g"%
          (k,advance/pi,max(means),abs(2*spin)))
    print("  DS relative error %.2e   reversed advance %.3g"%(rel,wrong))
    assert max(means)<1.e-8 and abs(spin)>.005 and rel<1.e-6 and wrong>.01
for k in (1.2,(1+np.sqrt(6))/2,2.5):
    test(k)
print('PASS zero mean, orbit differentiation, rotation and advance sign controls.')
