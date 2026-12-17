"""Angular inverse, its tail, and Poisson error for actual stellar energy bands."""
from orbits import Star,pi
import numpy as np
from scipy.special import eval_legendre, roots_legendre
from scipy.integrate import cumulative_trapezoid

star=Star(1.5)
ls=(0,2,4)
amp={0:1.,2:.8,4:-2.5}


def density(l,r,logder=False):
    s=r*r
    h=np.maximum(0.,1.-s)
    p=120*s*h**4-(4*l+6)*6*h**5
    if logder:  # value plus r times its derivative
        p=(1+l)*p+2*s*((120+(4*l+6)*30)*h**4-480*s*h**3)
    return amp[l]*r**l*p/(4*pi)


t,w=roots_legendre(52)
def lift(l,R):
    # Differentiate the Abel integral after the sine substitution.
    u=R[...,None]
    angle=np.arcsin(1./np.maximum(1.,u))
    val=density(l,u*np.sin((1+t)*angle/2),True)
    return (val@w)*angle[...,0]/(pi*eval_legendre(l,0.))


def angular():
    # Actual unit sphere directions, without analytic projection in azimuth.
    s,v=roots_legendre(260)
    z=pi*np.arange(32)/16
    dirs=np.stack(np.broadcast_arrays(np.outer(np.sqrt(1-s*s),np.cos(z)),
                        np.outer(np.sqrt(1-s*s),np.sin(z)),s[:,None]),axis=-1)
    errors=[]
    control=[]
    for vector in [[.11,.04,.23],[.4,-.19,.11],[.5,.12,.59],[1.2,.3,.2],[.74,.055,1.27]]:
        y=np.array(vector)
        r=np.linalg.norm(y)
        L=np.cross(y,dirs)
        u=np.linalg.norm(L,axis=-1)
        for l in ls:
            g=lift(l,u)*eval_legendre(l,L[...,2]/u)
            avg=.5*(v@g.mean(axis=1))
            expected=density(l,r)*eval_legendre(l,y[2]/r)
            errors.append(abs(avg-expected))
            control.append(abs(avg*eval_legendre(l,0.)-expected))
    print(f"directional inversion error {max(errors):.3e}, omitted Legendre factor {max(control):.4f}")
    assert max(errors)<3.e-5 and max(control)>.01
    R=np.array([4.,8.,16.,32.])
    coeff=lift(2,R)*R**3
    print("quadrupole inverse times radius cubed",np.round(coeff,7))
    assert abs(coeff[-1])>1.e-4 and abs(coeff[-1]/coeff[-2]-1)<.01


def kinetic(r,b=None,correct=True):
    # Energy integrals are evaluated in speed at fixed position.
    W=star.W(r)
    low=np.sqrt(2*np.maximum(0.,.26-W))
    high=np.sqrt(2*np.maximum(0.,.76-W))
    if b is not None:
        # Support of the kernel must be resolved even at the stellar turns.
        if correct:
            cap=np.where(r>b,b*np.sqrt(2*W/np.maximum(r*r-b*b,1.e-20)),np.inf)
        else:
            cap=b/r
        high=np.maximum(low,np.minimum(cap,high))
    speed=low[:,None]+(high-low)[:,None]*(1+t)/2
    E=W[:,None]+.5*speed**2
    G=np.maximum((E-.26)*(.76-E),0.)**4
    return speed,E,speed**2*G*(high-low)[:,None]*w/2


def field(l,r,d):
    # Direct Poisson integration in each angular harmonic.
    I=cumulative_trapezoid(r**(l+2)*d,r,initial=0)
    J=-cumulative_trapezoid((r**(1-l)*d)[::-1],r[::-1],initial=0)[::-1]
    U=-4*pi/(2*l+1)*(I/r**(l+1)+r**l*J)
    return -4*pi*4*pi/(2*l+1)*np.trapezoid(U*d*r*r,r)


def one(b):
    r=np.r_[np.linspace(.00001*b,b,1401),np.linspace(1.00002*b,2.8,6500)]
    v,E,W=kinetic(r,b)
    vo,_,Wo=kinetic(r,b,False)
    norm=kinetic(np.array([0.]))[2].sum()
    scale=v/np.sqrt(np.maximum(2*E,1.e-16))
    num=den=wrong=0.
    for l in ls:
        D=(density(l,scale*r[:,None]/b)*W).sum(axis=1)/norm
        base=density(l,r/b)
        # The control divides angular momentum by b only.
        other=(density(l,vo*r[:,None]/b)*Wo).sum(axis=1)/norm
        num+=field(l,r,D-base)
        wrong+=field(l,r,other-base)
        den+=field(l,r,base)
    return np.sqrt(num/den),np.sqrt(wrong/den)


if __name__=="__main__":
    angular()
    data=[]
    for b in (.18,.09,.045,.0225):
        err,ctrl=one(b)
        print(f"b {b:.4f}, relative force error {err:.6e}, omit energy scaling {ctrl:.5f}")
        data.append(err)
        assert ctrl>.02
    # An O(m b^3) outer density makes the expected relative rate O(sqrt(b)).
    assert .22<data[-1]/data[0]<.46 and all(np.diff(data)<0.)
    print("PASS angular inversion and convergence of the uncorrected lifted force")
