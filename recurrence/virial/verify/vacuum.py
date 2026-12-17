"""Test the grazing edge, including the additional derivative margin,
and the singular power in the kinetic observation."""
from osc import Model
from scipy.optimize import brentq
import numpy as np

print("k   a/ac       l'(a)/(ac-a)      T_L          frozen outer turn")
for k in [1.48,1.5,1.52]:
    m=Model(k,dx=.009)
    E=m.e0
    ac=brentq(lambda s:2*E-m.P(s),0,40.)
    def orbit(a):
        l=2*E*a-m.B(a)
        c=brentq(lambda v:2*E*v-m.B(v)-l,ac,54.)
        return c,m.period(a,c,True)
    slopes=[]
    control=[]
    for u in [.0,.3,.86,.96,.99,.997]:
        a=u*ac
        c,(p,g)=orbit(a)
        L=2*E-m.P(a)
        PL=g@(1/(2*E-m.P([a,c])))
        slope=-2*np.pi/p**2*PL*L/(ac-a)
        neg=-2*np.pi/p**2*g[0]/(ac-a)
        print(f"{k:.2f} {u:.4f} {slope:.8f}  {PL:.7f}  {neg:.6f}")
        slopes.append(slope)
        control.append(neg)
    assert min(slopes)>1e-5 and max(control)<0
    assert abs(slopes[-1]/slopes[-2]-1)<.04
# Critical k=3/2: L2 blow-up of second derivative at any fixed positive radius.
# At r fixed, integrate Hessian normal component squared in energy variables.
y=.6
k0=1.5
p=17/16
print("depth floor   squared f''      squared (f^p)''")
old=[]
new=[]
# exact integral of the radial singularity at fixed speed interval
from scipy.integrate import quad
def cost(b,t):
    # angular radial second derivative in velocity, d v = const*speed*dE
    def f(x):
        x=np.exp(x)
        s=2*(y-x)
        h=b*x**(b-2)*((b-1)*s-x)
        return h*h*np.sqrt(s)*x
    return quad(f,np.log(t),np.log(.29),epsabs=1e-11)[0]
for n in [3,6,12,24,48,96]:
    h=10.**(-n)
    old.append(cost(k0,h))
    new.append(cost(k0*p,h))
    print(f"1e-{n:<3d} {old[-1]:14.7f} {new[-1]:14.7f}")
assert old[-1]>1.9*old[-2] and abs(new[-1]/new[-2]-1)<1e-7
for k in (1.45,1.5,1.55):
    assert min(k*p-1.5,1/3-2*k/16,1-2*k*(k+1)/(16*(k-1)),16/(7*p)-2)>0
print("PASS sampled edge slopes, physical Hessian divergence and powered Hessian saturation")
