"""Actual Lane--Emden crossing times, a reachable disk test and the sign of the endpoint support."""
from lane_emden import Star,quad,np,pi
from scipy.optimize import brentq
def test(k):
    s=Star(k)
    R,M=s.R,s.mass
    def circ(x):return -s.y(x)-.5*x*s.yp(x)
    rcrit=brentq(circ,.00001,R)
    rb=brentq(lambda x:circ(x)-s.y(x),.00001,R)
    theta=s.y(rb)
    v=np.sqrt(theta/3)
    delta=min(theta,-s.e0)/10
    assert circ(rb)>5*delta and (-theta+v*v/2)<-5*delta and s.e0+3*delta<0
    # Exact circular progression. Too small a core misses an allowed orbit forever.
    rf=.96*rcrit
    assert circ(rf)<0 and .94*rcrit<rf<rb
    # True outward turning radii and times through the exterior band.
    rad=-M/(s.e0+2*delta)
    lower=2*(circ(rb)-2*delta)/rad
    speed=np.sqrt(2*(1+2*delta))
    upper=2*speed/lower
    xmax=0.
    t,g=quad(0,1,72)
    for e in np.linspace(-.4*theta,2*delta,7):
        for frac in np.linspace(0,.999,21):
            j=frac*rb*np.sqrt(2*(e+theta))
            def f(r):return 2*(e+s.y(r))-(j/r)**2
            end=brentq(f,rb,rad*(1+1e-10))
            x=end-(end-rb)*t*t
            tr=4*(end-rb)*np.dot(g,t/np.sqrt(f(x)))
            assert tr<upper
            xmax=max(xmax,tr/upper)
    # Planar section of the endpoint map at a core point, evaluated on a velocity circle.
    # Gravity <= min(r/3,M/r^2) since theta<=1.
    vmax=(M/9)**(1/3)
    h=min(.9,.8*v/vmax)
    p=2*pi*np.arange(193)/192
    vel=np.stack([np.sin(p),np.cos(p)],axis=-1)*v
    origin=np.array([.87*rb,0.])
    def acc(x):
        n=np.linalg.norm(x,axis=1)
        return x*(s.yp(n)/n)[:,None]
    def endpoint(scale):
        x=origin+np.zeros_like(vel)
        u=vel*scale
        dt=h/96
        for _ in range(96):
            u+=.5*dt*acc(x)
            x+=dt*u
            u+=.5*dt*acc(x)
        return x
    def winding(X):
        y=X-origin-np.array([.49*h*v,0.])
        ang=np.unwrap(np.arctan2(y[:,1],y[:,0]))
        return abs((ang[-1]-ang[0])/(2*pi))
    endpoint1=endpoint(1.)
    positive=winding(endpoint1)
    negative=winding(endpoint(.04))
    assert abs(positive-1)<1e-8 and negative<1e-7
    assert np.linalg.norm(endpoint1-origin-h*vel,axis=1).max()<=.5*vmax*h**2
    print(f'k={k:g} crit {rcrit:.6f} core {rb:.6f} gap {delta:.7f} max/upper {xmax:.4f} degree {positive:.0f}, depleted {negative:.0f}')
for k in (1.02,1.5,2.0,2.8,3.25):test(k)
# An expanding hollow comparison puts the maximum of the positive change
# on the old support. The new support gives a much smaller value.
a,b,c=.8,2.,2.02
r=np.unique(np.r_[np.linspace(0.,4.,10001),b,c])
def potential(inner,outer):
    r0=np.clip(r,inner,outer)
    return -((r0**3-inner**3)/np.maximum(r,1e-15)+1.5*(outer**2-r0**2))/(outer**3-inner**3)
diff=potential(b,c)-potential(0.,a)
old=diff[r<=a].max()
new=diff[(r>=b)&(r<=c)].max()
assert abs(old-diff.max())<1e-12 and old>100*new>0
assert np.max(abs(diff[r>=c]))<2e-14
print(f'positive change sup earlier {old:.6f}, later {new:.6f}')
print('PASS outer-turn residence, velocity reach and support order with failing controls')
