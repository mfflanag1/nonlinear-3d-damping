"""Radial Gaussian potential and a superposition of velocity spheres.
Independent real-space time integration. The Gaussian checks only the
line identity and sign, not the high-order cancellation in the slab proof.
"""
import numpy as np
from scipy.special import dawsn,roots_legendre

# Psi=-exp(-r^2/2), Phi=|D| Psi.  A(r)=int exp(-k^2/2) sin(kr) dk.
def radavg(r,a):
    """Radial derivative of the spherical average of Phi, shift radius a."""
    x=np.asarray(r,dtype=float)
    y=np.asarray(a,dtype=float)
    x,y=np.broadcast_arrays(x,y)
    def diff(t):
        f=np.sqrt(2)*dawsn(t/np.sqrt(2))
        return 1-t*f,(t*t-1)*f-t
    m,p=x-y,x+y
    lo,lp=diff(m)
    hi,hp=diff(p)
    return -np.sqrt(2/np.pi)*((lp-hp)-(lo-hi)/x)/(2*x*y)

def pulse(t,v,beta,impact,shells):
    z=v*(beta+t)
    r=np.hypot(z,impact)
    return v*z/r*sum(c*radavg(r,abs(t)*u) for u,c in shells)

def work(v,beta,impact,shells,n,stop=80.):
    # Separate zero shift and the crossing of the axis.
    x,w=roots_legendre(n)
    def piece(a,b):
        if a==b: return 0.
        return .5*(b-a)*np.dot(w,pulse(a+.5*(x+1)*(b-a),v,beta,impact,shells))
    ends=np.unique([-stop,-10.,-2.,-beta,0.,2.,10.,stop])
    return sum(piece(a,b) for a,b in zip(ends,ends[1:]))

if __name__=="__main__":
    for v,beta,b in [(.61,.27,.2),(.81,1.1,.5),(.48,.83,.05)]:
        u=1.45
        truth=np.pi/u*v*v*beta*np.exp(-.5*((v*beta)**2+b*b))
        s=work(v,beta,b,[(u,1)],80)
        t=work(v,beta,b,[(u,1)],124,160.)
        print("slow v %.2f  integral %.10f Fourier %.10f relative %.2g refine %.2g"%(v,t,truth,abs(t/truth-1),abs(t-s)))
        assert abs(t/truth-1)<2.e-7 and abs(t-s)<1.e-7
        # Translating the trial trajectory to the opposite shift changes the sign.
        assert abs(work(v,-beta,b,[(u,1)],92)+truth)<1.e-7
    for v in [1.22,1.41,1.8]:
        shells=[(.72,-1.),(1.,1.)]
        slope=np.pi*sum(c*u*u for u,c in shells)/v
        wrong=np.pi*v*v*sum(c/u for u,c in shells)
        def dy(beta):
            return work(v,beta,0.,shells,120,180.)/beta
        s1=dy(.04)
        s2=dy(.02)
        rich=(4*s2-s1)/3.
        print("fast v %.2f  two shifts %.8f %.8f extrap %.8f theory %.8f wrong gap %.8f"%(v,s1,s2,rich,slope,wrong))
        assert abs(rich/slope-1)<2.e-6 and wrong<0<s1
        assert work(v,-.2,0.,shells,108)<-.05
    print("PASS independent real-space kick, fast/slow distinction and shift reversal")
