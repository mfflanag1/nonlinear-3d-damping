"""Compare two independent radial-area quadratures on a fixed angular slice.
This is a prescribed, smooth Newtonian force. No Vlasov claim for its source.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from star import Star

star = Star(1.5)
a = np.linspace(1.e-6,6,20000)
U = CubicSpline(a,star.values(a)[0]-star.e0+1.)
T=7.
def b(t,r):
    return -.18*np.exp(-((t-4.3)/1.7)**2)*r*np.exp(-.85*r**2)
def psi(E):
    return np.maximum(.49-E,0.)**3
def seed(r,w,E):
    return np.maximum(.44-E,0.)**3*(1+.9*w)

def integrate(r0,w0,j,back,flip,n):
    # Cartesian plane avoids the centrifugal singularity.
    x=r0.copy()
    y=np.zeros_like(x)
    vx=w0.copy()
    vy=j/r0
    dt=(-1 if back else 1)*T/n
    t=T if back else 0.
    work=0.
    r=r0
    assert np.max(r)<6.
    def acc(t,r):
        return (b(t,r)-U(r,1))/r
    coeff=acc(t,r)
    for i in range(n):
        vx+=.5*dt*x*coeff
        vy+=.5*dt*y*coeff
        xp=x+.5*dt*vx
        yp=y+.5*dt*vy
        rp=np.sqrt(xp*xp+yp*yp)
        work=work+dt*(xp*vx+yp*vy)/rp*b(t+.5*dt,rp)
        x+=dt*vx
        y+=dt*vy
        t+=dt
        r=np.sqrt(x*x+y*y)
        coeff=acc(t,r)
        vx+=.5*dt*x*coeff
        vy+=.5*dt*y*coeff
        if flip and i+1==n//2:
            z=2*(x*vx+y*vy)/(r*r)
            vx-=x*z
            vy-=y*z
    w=(x*vx+y*vy)/r
    assert np.max(abs(x*vy-y*vx-j))<2.e-12
    return r,w,.5*(vx*vx+vy*vy)+U(r),work

def study(n,j,steps):
    x,dx=roots_legendre(n)
    # Compare mixed terms, using the launch support in one integral
    # and the final comparison support in the other.
    r,w=np.meshgrid(1.2*(1.+x),x)
    r,w=r.ravel(),w.ravel()
    area=1.2*(dx[:,None]*dx).ravel()
    E=.5*(w*w+(j/r)**2)+U(r)
    labels=(E<.49)
    r,w,area,E=[a[labels] for a in (r,w,area,E)]
    f=seed(r,w,E)
    launch=area@(f*f)
    scores=[]
    for back,flip in [(False,False),(True,False),(True,True)]:
        r1,w1,E1,W=integrate(r,w,j,back,flip,steps)
        if back:
            val=area@(psi(E)*seed(r1,w1,E1))
        else:
            val=area@(f*psi(E1))
            err=max(abs(E1-E-W))
            bad=max(abs(E1-E+W))
        scores.append(val/launch)
    return np.array(scores),err,bad

print('mixed moments, normalized by initial square mass')
for j in (.025,.125):
    c,e0,b0=study(60,j,160)
    f,e1,b1=study(96,j,320)
    print(f'j={j:.3f} forward={f[0]:.8f} backward={f[1]:.8f} jump={f[2]:.8f} mismatch={abs(f[0]-f[1]):.3g}')
    print(f'  work residual coarse={e0:.3g} fine={e1:.3g} sign control={b1:.3g}')
    assert abs(f[0]-f[1])<.0005 and abs(f[0]-f[2])>.003
    assert np.max(abs(f-c))<.002
    assert e1<e0*.4 and e1<5.e-5 and b1>.03
print('PASS independent forward/backward integrals, sign and phase reset controls')
