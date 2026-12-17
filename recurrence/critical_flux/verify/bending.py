"""Three independent checks of the local contour argument. No stellar PDE solve."""
import numpy as np

def graphs(n):
    # A large number of noncrossing graphs, with large total length.
    # The height parameter is ordered for all |u|<=R, as certified below.
    R=2000.
    y=np.linspace(-1,1,n)
    m=.003+.1*y/R
    c=.03*(1+y*y)
    def f(u):return y+m*u+c*(u/R)**2
    def df(u):return m+2*c*u/R**2
    assert 1-.1-.06>0
    assert np.min(np.diff(f(R)))>0 and np.min(np.diff(f(-R)))>0
    u=.39
    v=f(u)
    slopes=df(u)
    # The test on the vertical section has compact support with bounded slope.
    test=(1-(v/1.4)**2)**2
    turn=abs(np.arctan(df(R))-np.arctan(df(-R)))
    rhs=8*np.diff(v)/R+(df(R)-df(-R))[1:]+(df(R)-df(-R))[:-1]
    assert np.max(abs(np.diff(slopes))-rhs)<0
    terms=slopes*test
    paired=abs(terms[::2].sum()-terms[1::2].sum())
    size=abs(terms).sum()
    print(f"graphs {n:4d} paired {paired:.6g} unsigned {size:.6g} curvature {turn.sum():.6g}")
    assert paired<.0002 and size>.001*n
    # Close neighboring lines of opposite slopes would intersect.
    assert 2*R*.003>np.max(np.diff(y))

def tangent():
    t=np.arange(400000)*2*np.pi/400000
    # A star-shaped but nonconvex curve. Count tangencies by crossing an
    # unoriented line and compare the direction integral to total turning.
    r=1+.24*np.cos(5*t)
    rp=-1.2*np.sin(5*t)
    u=rp*np.cos(t)-r*np.sin(t)
    v=rp*np.sin(t)+r*np.cos(t)
    def counts(x,y):
        a=np.angle(x+1j*y)
        dif=np.angle(np.exp(1j*(np.roll(a,-1)-a)))
        total=np.sum(abs(dif))
        assert np.max(abs(dif))<.02
        b=np.linspace(0,np.pi,96,endpoint=False)+.002
        nums=[]
        for ang in b:
            side=(y*np.cos(ang)-x*np.sin(ang))>0
            nums.append((side!=np.roll(side,-1)).sum())
        return total,np.array(nums)
    total,first=counts(u,v)
    for shear in (-5.,2.,7.):
        second,ns=counts(u,v+shear*u)
        # Independent tangent counts in the pulled-back line directions.
        beta=np.linspace(0,np.pi,96,endpoint=False)+.002
        pulled=np.arctan2(np.sin(beta)-shear*np.cos(beta),np.cos(beta))
        compare=[]
        for a in pulled:
            side=(v*np.cos(a)-u*np.sin(a))>0
            compare.append((side!=np.roll(side,-1)).sum())
        assert np.array_equal(compare,ns)
        assert abs(total-first.mean()*np.pi)<.4
        assert np.count_nonzero(first!=ns)>5
        assert abs(second-total)>.1
        print(f"shear {shear:+.1f} total {total:.5f} changed {second:.5f}",
              f"wrong fixed directions {np.count_nonzero(first!=ns)}/{len(first)}")

def signs():
    # A wave and two crossing waves with the same radial and angular
    # frequencies in modulus. Localize by a smooth window before testing.
    n=512
    x=2*np.pi*np.arange(n)/n
    k=np.fft.fftfreq(n)*n
    window=np.outer(np.sin(x/2)**8,np.sin(x/2)**8)
    for sign in (0,1):
        h=1+.3*np.cos(41*x[:,None]+37*x)+sign*.3*np.cos(41*x[:,None]-37*x)
        power=abs(np.fft.fft2(window*h))**2
        xx,yy=np.meshgrid(k,k)
        band=(abs(xx)>30)&(abs(yy)>30)
        p=power[band&(xx*yy>0)].sum()/power.sum()
        m=power[band&(xx*yy<0)].sum()/power.sum()
        print(f"waves {sign+1} local signs {p:.6g}/{m:.6g}")
        assert p>.03
        if sign: assert m>.03
        else: assert m<1.e-20

for n in (128,512,2048): graphs(n)
tangent()
signs()
print("PASS alternating contour pairs, transported tangencies and a single-direction control")
