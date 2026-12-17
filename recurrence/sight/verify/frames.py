"""Compute the history loss and its rotation-invariant part by two integrations."""
import numpy as np
from scipy.special import roots_legendre
pi=np.pi
p=6
a=.35
B=.32
x,w=roots_legendre(230)
r=(x+1)*(a+B)/2
vol=w*.5*(a+B)*4*pi*r**2
u,h=roots_legendre(120)
# Body of revolution about the displacement axis.
R=r[:,None]
mu=u[None,:]
z=R*mu
s=R*np.sqrt(1.-mu*mu)
def field(d):
    t=np.maximum(0.,1.-((z-d)**2+s*s)/a**2)
    return 2*p/a**2*t[...,None]**(p-1)*np.stack((z-d,s),axis=-1)


def radial(d):
    if abs(d)<1.e-8:
        return 2*p/a**2*r*np.maximum(1.-r**2/a**2,0.)**(p-1)
    # Differentiate the primitive of the spherical mean.
    q=np.maximum(1.-((r-d)/a)**2,0.)
    t=np.maximum(1.-((r+d)/a)**2,0.)
    A=a*a*(q**(p+1)-t**(p+1))/(4*d*(p+1))
    return A/r**2+((r-d)*q**p-(r+d)*t**p)/(2*d*r)


def norm(F):
    return vol@((F*F).sum(axis=-1)@h)*.5
def main():
    phases=2*pi*np.arange(96)/96.
    displacements=B*np.cos(phases)
    mean=sum(field(d) for d in displacements)/len(phases)
    P0=(mean+mean[:,::-1,:]*np.array([-1.,1.]))/2
    gap=[]
    static=[]
    alt=[]
    avg=[]
    direct=[]
    for d in displacements:
        F=field(d)
        gap.append(norm(F-P0))
        static.append(norm(F))
        alt.append(norm(F-P0-.1*field(0.)))
        direct.append((F[:,:,0]*mu+F[:,:,1]*np.sqrt(1.-mu*mu))@h/2)
        avg.append(radial(abs(d)))
    err=np.max(abs(np.array(direct)-avg))
    full=np.sqrt(np.mean(gap))
    loss=np.sqrt(vol@np.var(avg,axis=0))
    # A circular path has constant length. The radial control must vanish.
    circle=np.sqrt(vol@np.var([radial(B*np.hypot(np.cos(t),np.sin(t)))
                              for t in phases],axis=0))
    assert err<1.e-6 and circle<1.e-12 and 0.<loss<full
    assert abs(np.mean(static)-norm(P0)-full**2)<2.e-12
    assert abs(np.mean(alt)-full**2-.01*norm(field(0.)))<2.e-12
    print(f"line oscillation rms {full:.8f}, radial lower bound {loss:.8f}, "
          f"constant-length control {circle:.2e}")
    print(f"spherical projection error {err:.2e}, altered mean increases squared gap "
          f"by {np.mean(alt)-full**2:.8f}")
    print("PASS full-frame cost and independent radial loss with a circular control")


if __name__=="__main__":
    main()
