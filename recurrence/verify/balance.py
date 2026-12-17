"""Independent infinitesimal two-cloud calculation with a smooth radial pair
kernel. Compare transported observables to the quadratic identity.
Reference labels are energy and spin in squeezed, shifted coordinates."""
import numpy as np

def values(n):
    theta=2*np.pi*np.arange(n)/n
    a=np.array([.34,-.18,.13])
    c=np.array([.05,.19,-.08])
    S=np.array([1.35,.74,1.])
    x0=np.stack([np.cos(theta),np.sin(theta),0*theta],axis=-1)*S+a
    v0=np.stack([-np.sin(theta),np.cos(theta),0*theta],axis=-1)/S+c
    u=theta+.45
    x1=np.stack([.48*np.cos(u)+.77,.72*np.sin(u)+.48,.12*np.cos(2*u)],axis=-1)
    v1=np.stack([.3*np.sin(u),.2*np.cos(2*u),-.4*np.cos(u)],axis=-1)
    x,v=np.vstack([x0,x1]),np.vstack([v0,v1])
    P=np.r_[np.ones(n),np.zeros(n)]/n
    D=np.r_[-np.ones(n),np.ones(n)]/n
    def field(x,mass):
        dr=x[:,None,:]-x[None,:,:]
        r2=np.sum(dr**2,axis=2)+.69**2
        return -r2**(-.5)@mass,-np.einsum('ij,ijk,j->ik',r2**(-1.5),dr,mass)
    def rot(x):
        return np.stack([-x[:,1],x[:,0],0*x[:,0]],axis=-1)
    def lab(x,v):
        y,w=(x-a)/S,(v-c)*S
        return np.stack([.5*np.sum(y*y+w*w,axis=1),np.sum(w*rot(y),axis=1)],axis=1)
    _,fp=field(x,P)
    _,fd=field(x,D)
    grad=np.stack([(v-c)*S*S-v,rot((x-a)/S)*S-rot(x)],axis=1)
    test=np.einsum('i,ijk,ik->j',D,grad,fd)
    # Euler-step the clouds under their respective fields. Pull the
    # displaced labels back with the inverse reference step.
    def obs(dt,wrong=False):
        xp=x+dt*v
        vp=v+dt*(fp+fd*(np.arange(2*n)>=n)[:,None])
        potential,_=field(xp,P)
        h=.5*np.sum(vp*vp,axis=1)+(-1 if wrong else 1)*potential
        return D@(lab(xp-dt*vp,vp-dt*fp)-
                   np.stack([h,np.sum(vp*rot(xp),axis=1)],axis=1))
    def rate(dt,wrong=False):
        return (obs(dt,wrong)-obs(-dt,wrong))/(2*dt)
    err=np.max(abs(rate(2.e-5)-test))
    fail=abs(rate(2.e-5,True)[0]-test[0])
    print('n %d energy %.8g spin %.8g max error %.2g wrong potential %.4g'
          %(n,*test,err,fail))
    assert min(abs(test))>.002 and fail>.01
    return err
errors=[values(n) for n in (20,48,96)]
assert errors[-1]<2e-8 and errors[0]>100*errors[-1]
print('PASS instantaneous adjoint identity including the field-energy subtraction.')
