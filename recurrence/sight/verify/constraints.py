"""Recover both scalar constraints. Independently check the field-energy sign."""
import numpy as np
from scipy.optimize import root
from scipy.integrate import cumulative_trapezoid
from lift import star,kinetic,density,field,pi,t,w


def verify(b):
    r=np.r_[np.linspace(.00001*b,b,2400),np.linspace(b*1.00001,star.R,18500)]
    W=star.W(r)
    def integral(h):
        return 4*pi*np.trapezoid(h*r*r,r)
    def extra(lo,hi):
        v0=np.sqrt(2*np.maximum(0.,lo-W))
        v1=np.sqrt(2*np.maximum(0.,hi-W))
        v=v0[:,None]+(v1-v0)[:,None]*(t+1)/2
        E=W[:,None]+.5*v*v
        g=4*pi*v*v*w*(v1-v0)[:,None]/2*np.maximum((E-lo)*(hi-E),0.)**4
        mass=integral(g.sum(axis=1))
        return g.sum(axis=1)/mass,(g*E).sum(axis=1)/mass
    a,ea=extra(.14,.36)
    c,ec=extra(.65,.78)
    s,E,G=kinetic(r,b)
    norm=kinetic(np.array([0.]))[2].sum()
    y=s*r[:,None]/(b*np.sqrt(np.maximum(1.e-25,2*E)))
    mono=G*density(0,y)*b**2/norm
    d=mono.sum(axis=1)
    goal=(mono*E).sum(axis=1)
    multipoles=sum(field(l,r,(G*density(l,y)).sum(axis=1)*b**2/norm)
                   for l in (2,4))
    def fun(x,sg=1.):
        val=d+x[0]*a+x[1]*c
        rhoE=goal+x[0]*ea+x[1]*ec
        return np.array([integral(val),integral(rhoE)-sg*(field(0,r,val)+multipoles)/(8*pi)])
    def fit(sign):
        f=root(lambda x:fun(x,sign),[0.,0.],tol=1.e-12)
        return f.x
    x=fit(1.)
    val=d+x[0]*a+x[1]*c
    rhoE=goal+x[0]*ea+x[1]*ec
    M=4*pi*cumulative_trapezoid(val*r*r,r,initial=0.)
    # No cross term from the higher multipoles by angular orthogonality.
    dK=integral(rhoE-W*val)
    dU=-np.trapezoid(M*star.W(r,1)+.5*M*M/r**2,r)-multipoles/(8*pi)
    scale=(field(0,r,val)+multipoles)/(8*pi)
    err=abs(dK+dU)/scale
    wrong=abs(fun(fit(-1.))[1])/scale
    print(f"b {b:.3f}, mass error {abs(M[-1]):.2e}, correction/b^5 {max(abs(x))/b**5:.3e}, "
          f"relative energy check {err:.2e}, wrong gravitational sign {wrong:.4f}")
    assert abs(M[-1])<1.e-11 and max(abs(x))<2*b**5
    assert err<.02 and wrong>1.7


if __name__=='__main__':
    for b in (.22,.14,.09):
        verify(b)
    print("PASS corrected stellar mass and energy by the radial field identity")
