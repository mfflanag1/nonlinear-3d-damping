"""Self-consistent cold ellipsoids as finite-time Newtonian checks, not classical stellar examples."""
from lane_emden import quad,np,pi
from scipy.special import elliprf,elliprd
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
# Unit mass. The diagonal ellipsoidal coefficients are Carlson integrals.
# Verify the normalization also by direct integration on the unbounded half line.
def coeff(a,shift=0.):
    x,y,z=(a**2)+np.asarray(shift)[...,None] if np.ndim(shift)==0 else (a**2+shift[...,None]).T
    return np.stack([elliprd(y,z,x),elliprd(x,z,y),elliprd(x,y,z)],axis=-1)
def potential(a,x):
    x=x.reshape((-1,3))
    lo=np.zeros(len(x))
    hi=(x*x).sum(axis=1)
    outer=np.sum((x/a)**2,axis=1)>1.
    for _ in range(48):
        q=(lo+hi)/2
        inside=np.sum(x*x/(a*a+q[:,None]),axis=1)<=1
        hi=np.where(inside,q,hi)
        lo=np.where(inside,lo,q)
    q=np.where(outer,hi,0.)
    axes=a*a+q[:,None]
    return -1.5*elliprf(*axes.T)+.5*np.sum(coeff(a,q)*x*x,axis=1)
def energy(a,v):
    return v@v/10.-.6*elliprf(*(a*a))
def rhs(t,z):
    return np.r_[z[3:],-coeff(z[:3])*z[:3]]
a0=np.array([1.14,.87,1.29])
v0=np.array([-.06,-.018,-.31])
p,w=quad(0,1,100)
u=p**(-2)-1
g=a0**2+u[:,None]
direct=np.sum((3*w*p**(-3)/np.sqrt(g.prod(axis=1)))[:,None]/g,axis=0)
assert max(abs(direct-coeff(a0)))<3e-13
sol=solve_ivp(rhs,(0.,.52),np.r_[a0,v0],method='DOP853',
              rtol=8e-14,atol=3e-15,max_step=.01,dense_output=True)
assert sol.success
err=max(abs(energy(row[:3],row[3:])-energy(a0,v0)) for row in sol.y.T)
assert err<1e-12
print(f'affine energy drift {err:.2e}, force coefficient error {max(abs(direct-coeff(a0))):.2e}')
# Independent measurement of the actual field distance. In direction u the two
# confocal parameters begin at distinct radii. Split at both, then integrate
# the far region through infinity. No total energy enters the field norm.
def force_distance(a,b,N):
    # By parity the octant suffices.
    c,cw=quad(0,1,N)
    ph,pw=quad(0,np.pi/2,N)
    Y=np.stack(np.broadcast_arrays(np.sqrt(1-c[:,None]**2)*np.cos(ph),
              np.sqrt(1-c[:,None]**2)*np.sin(ph),c[:,None]),axis=2).reshape(-1,3)
    wo=(cw[:,None]*pw*(2/pi)).ravel()
    A=1/np.linalg.norm(Y/a,axis=1)
    B=1/np.linalg.norm(Y/b,axis=1)
    assert (A>B).all()
    p,w=quad(0,1,28)
    def force(q,x):
        lo=np.zeros(len(x))
        hi=(x*x).sum(axis=1)
        for _ in range(48):
            s=(lo+hi)/2
            outer=np.sum(x*x/(q*q+s[:,None]),axis=1)>1.
            hi=np.where(outer,hi,s)
            lo=np.where(outer,s,lo)
        return -x*coeff(q,hi)
    ans=0.
    for r,j in [(B[:,None]*p,B[:,None]),
                (B[:,None]+(A-B)[:,None]*p,(A-B)[:,None]),
                (A[:,None]/p,A[:,None]/p**2)]:
        x=(Y[:,None,:]*r[...,None]).reshape((-1,3))
        df=force(a,x)-force(b,x)
        ans+=np.sum((df*df).sum(axis=1).reshape(r.shape)*r*r*j*w*wo[:,None])
    return ans
t=.42
a,v=np.split(sol.sol(t),2)
field=force_distance(a0,a,18)
kin=(v@v-v0@v0)/10
pot=coeff(a0)@(a*a-a0*a0)/10
ratio=field/(2*(kin+pot))
assert abs(ratio-1)<3e-9
assert abs(field/(2*(kin-pot))-1)>.5
print(f'direct norm squared {field:.9e}, material mean {kin+pot:.9e}, ratio {ratio:.11f}, wrong sign ratio {field/(2*(kin-pot)):.4f}')
# The prediction moves in the unchanging force, but its own field is recomputed.
def compare(t):
    r=np.sqrt(coeff(a0))
    def hat(s):
        return a0*np.cos(r*s)+v0*np.sin(r*s)/r
    a1=hat(t)
    assert (a1>0).all() and (a1<a0).all()
    tnodes,tw=quad(0,t,54)
    I=sum((coeff(a0)-coeff(hat(u)))*hat(u)*w for u,w in zip(tnodes,tw))
    vel=v0*np.cos(r*t)-a0*r*np.sin(r*t)
    a,v=np.split(sol.sol(t),2)
    vdef=np.linalg.norm(v-vel,ord=np.inf)
    xdef=np.linalg.norm(a-a1,ord=np.inf)
    P=potential(a1,a1*np.eye(3))-potential(a0,a1*np.eye(3))
    E=potential(a,a*np.eye(3))-potential(a0,a0*np.eye(3))+.5*(v**2-v0**2)
    Q=potential(a1,a0*np.eye(3))-potential(a0,a0*np.eye(3))
    return np.max(abs(I)),vdef,xdef,np.max(abs(P-E)),np.max(abs(Q-E)),np.max(abs(np.roll(P,1)-E))
d=np.array([compare(t) for t in [.2,.1,.05,.025,.0125]])
exps=np.log2(d[-2]/d[-1])
print('time step exponents, impulse velocity position moving-label error fixed-probe error permuted-label error')
print(*(f'{x:.4f}' for x in exps))
assert abs(exps[0]-2)<.13 and abs(exps[1]-2)<.13 and abs(exps[2]-3)<.13
# Fixed-place and moved-place predictions have the same order here. A label
# permutation changes the *first* order drift and actually discriminates.
assert abs(exps[3]-2)<.14 and abs(exps[4]-2)<.14
assert abs(exps[5]-1)<.15 and d[-1,5]>10*d[-1,3]
print('PASS interacting ellipsoid and frozen prediction; reversing the potential sign fails')
