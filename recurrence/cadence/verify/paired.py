"""Actual finite-b transverse-velocity integral; do not substitute frequency in the quadrature."""
import numpy as np
from scipy.special import roots_legendre,beta
from orbits import Star,pi


class Pair:
    def __init__(self,k,e,r):
        self.s=Star(k)
        self.r=r
        self.e=e
        T,B,*_=self.s.periods(e,0.)
        self.b0=B/T
        self.speed=np.sqrt(2*e)
        assert e>self.s.W(r)
        # Fixed positive radial velocity, plus its time-reflected partner.
        self.vr=np.sqrt(2*(e-self.s.W(r)))
        self.grid,self.w=roots_legendre(40)

    def actual(self,J,b):
        r=self.r
        j=b*J
        E=self.s.W(r)+.5*(self.vr**2+(j/r)**2)
        H,B,a,h=self.s.periods(E,j,n=46)
        freq=B/H
        t0=2*np.arcsin(np.sqrt((r*r-a)/(h-a)))
        t=(pi+t0)/2+(pi-t0)*self.grid/2
        x=a+(h-a)*np.sin(t*.5)**2
        radial=2*x*(E-self.s.W(np.sqrt(x)))-j**2
        dt=.25*(pi-t0)*np.sqrt((x-a)*(h-x)/radial)
        angle=j*(self.w@(dt*(1/x-freq)))
        h0,b0,*_=self.s.periods(E,0.,n=40)
        return np.sqrt(2*E)*b0/h0,freq*J,angle

    def integral(self,b,width,p,tau):
        # Resolve the band in J. Use points on both sides of the support.
        scale=1/(p*self.b0)
        grid,wt=roots_legendre(160)
        J=(1+1.75*width*grid)*scale
        amp,u,angle=np.array([self.actual(x,b) for x in J]).T
        arg=(p*u-1)/width
        assert arg[0]<-1. and arg[-1]>1. and np.all(np.diff(arg)>0.)
        val=np.maximum(1-arg**2,0.)**6/beta(.5,7)
        chan=.5*p*amp*val*np.cos(p*angle)
        return 1.75*scale*(wt*chan)@np.sin(np.outer(p*u,tau))


def test(k):
    pair=Pair(k,.31,.48)
    tau=np.array([.5,pi/2,2.5,5*pi/2])
    q=[]
    print(f"k {k}, E' {pair.e}, r {pair.r}, radial velocity {pair.vr:.5f}")
    for step,b in enumerate([.028,.014,.007,.0035]):
        width=.16*(.5**step)
        x,y=[pair.integral(b,width,p,tau) for p in (2,4)]
        gap=np.max(abs(x-y))
        ctrl=np.max(abs(x-.5*y))
        q.append(gap)
        print(f"b {b:.4f}, width {width:.3f}, p2 {x[1]:.7f}, p4 {y[1]:.7f}, "
              f"max gap {gap:.2e}, wrong weight {ctrl:.3f}")
        assert ctrl>.10
    assert q[-1]<.001 and q[-1]<q[0]/40
    assert abs(x[1]/(.5*pair.speed)-1.)<.005
    # Choose a radius for which the p=2 term is absent at the center.
    radius=1/(.98*4*pair.speed*pair.b0)
    t,w=roots_legendre(96)
    angle=pi*(t+1)/4
    z=radius*np.sin(angle)
    def core(p,width):
        c=p*pair.speed*pair.b0
        return (pi/(4*radius))*w@(c*np.maximum(0.,1-((c*z-1)/width)**2)**6
              *np.sin(c*z*pi/2)*np.cos(p*angle)/(width*beta(.5,7)))
    exact=np.cos(4*np.arcsin(.98))/(np.sqrt(1-.98**2)*radius**2)
    v2,v4=[core(p,.015) for p in (2,4)]
    print(f"R {radius:.6f}, inner p2 {v2:.5f}, p4 {v4:.5f}, collapsed p4 {exact:.5f}")
    assert v2==0 and abs(v4/exact-1)<.05 and exact>.2


if __name__=="__main__":
    for k in [1.5,2.7]:
        test(k)
    print("PASS exterior cancellation in physical velocity measure and inner separation")
