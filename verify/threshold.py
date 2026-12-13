"""Slow-channel calculation at one action energy, using actual Lane-Emden quadrature.
This tests the free edge coefficient, complex ratios and a localized time average."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from math import comb
from star import Star

g=Star(1.5)
g.nodes,g.wt=roots_legendre(256)
e=.26
x,w=roots_legendre(66)
phi=(x+1)*np.pi/2
r0=.05*g.R
r1=.15*g.R
r=.5*((r1-r0)*x+r1+r0)
bump=np.exp(1-1/(1-x*x))
def slow(j):
    if j==0:
        a,b=0.,brentq(lambda r:g.ym(r)[0]-e,0,g.R)**2
    else:
        a,b=g.roots(e,j)
    assert a<r0*r0 and b>r1*r1
    ya=g.ym(np.sqrt(a))[0]
    Q0=2*(ya-e)/b
    def angle(f):
        s=a+(b-a)*np.sin(f/2)**2
        Y=g.ym(np.sqrt(s.ravel()))[0].reshape(s.shape)
        div=(Y-ya)/(s-a)
        D=2*(div+(ya-e)/b)/(b-s)
        Q=Q0+s*D
        assert Q.min()>0
        return s,Q,D
    s,Q,D=angle(phi)
    T=np.sum(w/np.sqrt(Q))*np.pi/2
    H=-np.sum(w*D/(np.sqrt(Q*Q0)*(np.sqrt(Q)+np.sqrt(Q0))))*np.pi/2
    assert H>0
    # Time and azimuth from the apocentre to every radius of the observation.
    f=2*np.arcsin(np.sqrt((r*r-a)/(b-a)))
    span=(np.pi-f)[:,None]
    ss,qq,_=angle(f[:,None]+span*(x[None,:]+1)/2)
    dt=span*w[None,:]/(4*np.sqrt(qq))
    phase=j*(H/T*dt.sum(axis=1)-(dt/ss).sum(axis=1))
    speed=np.sqrt(2*(g.ym(r)[0]-e)-j*j/r**2)
    W=np.array([np.sum((r1-r0)*w*bump/speed/T*np.cos(m*(np.pi/2+phase))) for m in (2,4,6,8)])
    return H/T,T,W
ref,T,W=slow(0.)
assert min(abs(W))>.01
for j in (.02,.005,.001):
    H,T1,W1=slow(j)
    T2,A=g.orbit(e,j)
    err=abs((A-np.pi)/(j*T2)-H)
    print('j, precession, independent angular error, W2',j,H,err,W1[0])
    assert abs(T1-T2)<1.e-6 and err<1.e-4
def sample(tau,order):
    z,w=roots_legendre(order)
    u=(1+z)/2
    js=tau*np.exp(-32*u)
    sampled=[slow(j) for j in js]
    Q=np.array([v[:2] for v in sampled])
    coeff=np.stack([v[2] for v in sampled])
    y=(js/tau)**2
    cut=np.ones_like(y)
    sel=y>.25
    cut[sel]=np.exp(-np.exp(-1/(y[sel]-.25))/(1-y[sel]))
    # Differential coefficient of the action integral at fixed E. The common
    # constants pi*p*b(E) cancel. Integrate 2*j*dj on the log grid.
    grid=2*js**2*16*w*cut*Q[:,1]
    M=2*np.arange(1,5)
    out=[]
    for l in (2,4,8):
        b=np.array([2*4.**(-l)*comb(l+m,(l+m)//2)*comb(l-m,(l-m)//2) if m<=l else 0. for m in M])
        predicted=2*T*np.sum(b*W**2/(M*ref)**2)
        def f(lam):
            denom=lam**2+(js[:,None]*M*Q[:,:1])**2
            return np.sum(grid[:,None]*b*coeff**2*lam/denom)
        ls=10.**(-np.arange(3,10,2.))
        Y=np.array([(f(h)-4*f(2*h)+3*f(3*h))/h for h in ls])
        slopes=np.diff(Y)/np.log(100.)/2
        print('tau order ell predicted slopes',tau,order,l,predicted,slopes)
        assert abs(slopes[-1]/predicted-1)<.003
        # Compare the complex resolvent difference with the independently
        # integrated orbital edge value. Include both signs of the Fourier ray.
        for u in ([1-2j,1+4j,1-7j] if order>=1024 else []):
            lam=1.e-7
            ratio=(f(lam*u)/u-f(lam))/lam
            discrepancy=abs(1+ratio/(predicted*np.log(u)))
            assert discrepancy < 4.e-3, (order, l, u, discrepancy)
            if order==1024 and tau==.018:
                print('ray, relative log-ratio error',u,float(discrepancy))
        out.append(slopes[-1]/predicted)
    return np.array(out)
def window():
    # Integrate cos(t*omega) directly, without a complex Laplace transform.
    # varpi = derivative of a beta bump, normalized on [1,2].
    xx,ww=roots_legendre(480)
    s=1.5+xx/2
    power=18
    norm=.5*np.sum(ww*(1-xx**2)**power)
    vw=-2*power*xx*(1-xx**2)**(power-1)*ww/norm
    weight=np.sum(vw/s**2)
    assert abs(vw.sum())<1e-12 and weight>0
    # y = 2*ref*Twindow*j for the lowest channel. Integrate the signed
    # weak time average over more than 50 cycles, increasing the truncation.
    M=2*np.arange(1,5)
    l=8
    b=np.array([2*4.**(-l)*comb(l+m,(l+m)//2)*comb(l-m,(l-m)//2) for m in M])
    expected=weight*2*T*np.sum(b*W**2/(M*ref)**2)
    for end,order,H in [(170,380,1.e6),(240,540,3.e6)]:
        z,w=roots_legendre(order)
        js=(z+1)*end/(4*ref*H)
        assert max(js)<.009/2
        sampled=[slow(j) for j in js]
        Y=np.array([q[:2] for q in sampled])
        freq=H*js[:,None]*M*Y[:,:1]
        amp=np.stack([q[2] for q in sampled])
        arr=np.cos(freq[:,:,None]*s)@vw
        # A minus sign converts the potential W into the force.
        val=-H**2*np.sum((2*js*w*end/(4*ref*H)*Y[:,1])[:,None]*arr*b*amp**2)
        print('localized time average, end, H, prediction, observed, rel err',
              end,H,expected,val,abs(val/expected-1))
        assert abs(val/expected-1)<2.e-4
if __name__=='__main__':
    first=sample(.018,140)
    fine=sample(.018,220)
    half=sample(.009,220)
    assert max(abs(first-fine))<1.e-4 and max(abs(half-fine))<1.e-4
    sample(.018,1024)
    window()
    print('PASS free slow channels at one energy, complex rays and signed time average.')
