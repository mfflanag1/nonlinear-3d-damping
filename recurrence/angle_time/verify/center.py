"""Scaled central rearrangement. Integrate the radial Hamiltonian
flow in a compact ball and compute the actual orbital mean of r^2 by
finding both turns before evaluating the chord integral."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from osc import Model
m=Model(1.5,dx=.005)
alpha=1/3
n=18
y,z=leggauss(n)
H,beta,mu=np.meshgrid((1+y)/2,(1+y)*np.pi/4,y,indexing="ij")
H,beta,mu=[a.ravel() for a in (H,beta,mu)]
wh=np.einsum("i,j,k->ijk",z,z,z).ravel()*H**2*np.cos(beta)**2*np.sin(beta)**2
wh/=sum(wh)
# x=sqrt(alpha)*X; scaled geometry variables |x|^2, |V|^2, x.V
x2=2*H*np.cos(beta)**2
v2=2*H*np.sin(beta)**2
p=mu*np.sqrt(x2*v2)
def fun(z):
    a,b,q=z
    c=1-(a+b)/2
    C=c**4
    D=-4*c**3
    return np.array([2*a*C+2*q*q*D,-2*b*C-2*q*q*D,
                     q*D*(b-a)])
Z=np.array([x2,v2,p])
step=.8/64
for n in range(64):
    k=fun(Z)
    l=fun(Z+.5*step*k)
    j=fun(Z+.5*step*l)
    Z+=step/6*(k+2*l+2*j+fun(Z+step*j))
X2,V2,P=Z
dH=(X2+V2)/2-H
ref=1.5/(2*alpha)*wh@(dH*dH)
L=x2*v2-p*p
assert max(abs(X2*V2-P*P-L))<1e-10
assert abs(wh@dH)<5e-10
print(f"scaled harmonic prediction {ref:.9e}  integrated energy shift {wh@dH:.2e}")
def average(E,ell,s):
    def toroot(a):
        return (2*E*a-m.B(a))-ell
    assert min(toroot(s))>=-5e-14
    left=s*0
    right=4*s.max()+s*0
    for i in range(50):
        lo=(left+s)/2
        left=np.where(toroot(lo)<=0,lo,left)
        s=np.where(toroot(lo)<=0,s,lo)
    a=left
    # The derivative zero locates the maximum between roots.
    low=0*a
    for i in range(50):
        mid=(low+right)/2
        low=np.where(m.P(mid)<2*E,mid,low)
        right=np.where(m.P(mid)<2*E,right,mid)
    right=4*max(s0)+0*a
    for i in range(50):
        mid=(low+right)/2
        low=np.where(toroot(mid)>=0,mid,low)
        right=np.where(toroot(mid)>=0,right,mid)
    c=right
    t,w=leggauss(18)
    S=a[:,None]+(c-a)[:,None]*np.sin(np.pi*(t+1)/4)**2
    Q=(2*E[:,None]*S-m.B(S)-ell[:,None])/((S-a[:,None])*(c[:,None]-S))
    W=w/np.sqrt(Q)
    return np.sum(S*W,axis=1)/W.sum(axis=1)
print("d          orbital_mean     ratio   mass_defect   noncanonical_ratio")
err=[]
for d in [.30,.16,.08,.04,.02]:
    s0=d*d*x2/alpha
    def energy(x,v):
        s=d*d*x/alpha
        return .5*(d*d*v+m.B(s)/s)
    E=energy(x2,v2)
    ell=d**4*L/alpha
    V=average(E,ell,s0)/d**2
    f0=(m.e0-E)**1.5
    change=((m.e0-energy(X2,V2))**1.5-f0)/d**2
    bad=((m.e0-energy(X2,v2))**1.5-f0)/d**2
    ratio=wh@(V*change)/ref
    wrong=wh@(V*bad)/ref
    print(f"{d:.4f} {wh@(V*change):.9e} {ratio:.7f} {wh@change: .2e} {wrong: .7f}")
    err.append(abs(ratio-1))
assert err[-1]<.001 and err[-1]<err[0]/100 and abs(wh@change)<1e-8
assert abs(wrong-1)>3.
print("PASS signed mean coefficient from actual turns and a compact symplectic map")
