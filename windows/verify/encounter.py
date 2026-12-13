"""Two observations. Integrate a regularized time encounter at
unit speed in a fixed tube. Compare with the unaveraged kernel.
Then test short-time velocity separation by Cartesian flight near
an actual polytrope, including a long-time focusing control."""
import numpy as np
from star import Star,gauss
from scipy.integrate import solve_ivp

def norm(d):
    # closest time u in [1/4,3/4], impact b<1; incoming velocity fixed.
    x,w=gauss(76)
    a,q=gauss(22)
    u=.5+.25*a
    # hyperbolic grading to resolve b~d.
    L=np.arcsinh(1/d)
    b=d*np.sinh((1+x)*L/2)
    c=np.hypot(d,b)
    H=(np.arctan(u/c[:,None])+np.arctan((1-u)/c[:,None]))/c[:,None]
    total=2*np.pi*np.dot(w*b*c*L/2,(H*H)@(q*.25))
    # exact time slice at t=.5, integrate the axial variable first
    # integral of 1/(c^2+s^2)^2 over [-1/4,1/4].
    now=2*np.pi*np.dot(w*b*c*L/2,.25/c**2/(c**2+.25**2)+np.arctan(.25/c)/c**3)
    return total,now
old=norm(.01)
for d in [.001,.0001,.00001]:
    new=norm(d)
    ratio=(new[0]-old[0])/(np.pi**3*np.log(10))
    static=new[1]/old[1]
    print("d %.5f log slope %.6f instantaneous factor %.4f"%(d,ratio,static))
    assert abs(ratio-1)<.04 and static>9.
    old=new

for k in (1.05,1.5,2.45):
    star=Star(k)
    # For small Cartesian flights about the central stationary orbit
    # the variational block is sin(Omega t)/Omega times the identity.
    freq=np.sqrt(4*np.pi*star.rho(0.)/3)
    t=np.array([.04,.18,.4,np.pi])/freq
    def rhs(t,y):
        x=y[:3]
        r=np.linalg.norm(x)
        return np.r_[y[3:],-star.mass(r)/r**3*x]
    u=np.array([.31,.27,.19])
    u*=.002*freq
    x=np.array([.0003,-.0004,.00013])
    def flow(w):
        return solve_ivp(rhs,[0,t[-1]],np.r_[x,w],method="DOP853",
                         t_eval=t,atol=3e-15,rtol=2e-12).y[:3,:]
    h=freq*1e-5
    J=np.stack([(flow(u+h*v)-flow(u-h*v))/(2*h*t) for v in np.eye(3)],axis=0)
    det=np.linalg.det(np.moveaxis(J,2,0))
    ideal=np.sinc(t*freq/np.pi)**3
    print("k %.2f normalized volume %.6f %.6f %.6f focusing %.3g"%(k,*det))
    assert max(abs(det-ideal))<.002 and min(det[:-1])>.90 and abs(det[-1])<1e-5
print("PASS moving target time integration, short separation and focusing control.")
