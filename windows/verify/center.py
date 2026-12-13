"""Test central shell occupation and the recentering equation.
Use a nonuniform pair of dilute exterior masses moving outside the
cutoff, and a moving, distorted primary inside. Compute the averaged
Newton kernel directly by angular quadrature."""
from star import Star,gauss
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre
g=Star(1.5)
for r in [.04,.02,.01,.005]:
    y=.4*r
    ap=.65
    a,b=y*y,ap*ap
    e,l=g.constants(a,b)
    def rhs(t,z):
        x,y,v,w=z
        R=np.hypot(x,y)
        c=-g.mass(R)/R**3
        return [v,w,c*x,c*y]
    def event(t,z):
        return np.hypot(*z[:2])-r
    def turn(t,z):
        return z[0]*z[2]+z[1]*z[3]
    turn.direction=-1
    turn.terminal=True
    p=solve_ivp(rhs,[0,5],[y,0,0,np.sqrt(l)/y],events=(event,turn),
                method="DOP853",rtol=1e-11,atol=1e-14)
    occ=p.t_events[0][0]/p.t_events[1][0]
    limit=2*np.sqrt(1-.4**2)/(g.period(0,b)*np.sqrt(2*(g.U(ap)-g.U(0))))
    print("radius %.4f time/r %.6f radial limit %.6f"%(r,occ/r,limit))
    if r<.006: assert abs(occ/r/limit-1)<.002
# Average of the absolute point field. Vector mean would vanish
# on interior spheres and cannot be used to bound an angular product.
X,w=gauss(128)
Y,v=gauss(72)
out=[]
for r in [1.,.01,.0001]:
    d=.79*r
    # two panels, quadratic grading toward a sphere crossing the point
    q=(Y+1)/2
    R=np.r_[d-(d-.5*r)*q*q, d+(r-d)*q*q]
    dr=np.r_[(d-.5*r)*v*q,(r-d)*v*q]
    # angular substitution 1-cos(theta)=2u^6
    u=(X+1)/2
    D=(R[:,None]-d)**2+4*R[:,None]*d*u**6
    measure=w*3*u**5
    direct=(measure/D).sum(axis=1)
    exact=np.log((R+d)/abs(R-d))/(2*R*d)
    vec=(measure*(R[:,None]-d+2*d*u**6)/D**1.5).sum(axis=1)
    norm=lambda f:np.sqrt(r*np.dot(dr,(R*f)**2))
    rel=norm(direct-exact)/norm(exact)
    out.append(norm(direct))
    print("shell %.4g scaled %.7f error %.2g vector %.6f"%(r,out[-1],rel,norm(vec)))
    assert rel<.001 and norm(vec)<.85*norm(exact)
assert max(out)-min(out)<1e-5
# A finite quadrature of a non-radial primary and escaping matter.
rng=np.random.default_rng(103)
x=rng.normal(size=(6000,3))
x=x/np.linalg.norm(x,axis=1)[:,None]*rng.uniform(.01,.95,size=(len(x),1))
x[:,2]*=.62
A=np.array([.8,-.5,.2])
def center(X,m):
    # Iterated cutoff first moment gives the local root for this data.
    pos=np.zeros(3)
    for _ in range(8):
        rad=np.linalg.norm(X-pos,axis=1)
        wt=m*np.clip(3-rad,0,1)
        pos=(wt@X)/wt.sum()
    return pos
for eps in [.04,.02,.01]:
    m=eps**2
    masses=np.r_[np.full(len(x),1/len(x)),m,.5*m]
    V=np.array([[.1,.2,.8],[.7,.5,-.2]])
    v=-(m*V[0]+.5*m*V[1])
    vel=rng.normal(size=x.shape)
    vel-=vel.mean(axis=0)
    X=np.vstack([x+eps*A,[20,8,4],[9,11,28]])
    vv=np.vstack([vel+v,V])
    assert np.linalg.norm(masses@vv)<1e-12
    h=.001
    speed=np.linalg.norm(center(X+vv*h,masses)-center(X-vv*h,masses))/(2*h)
    print("eps %.4f local speed %.7f speed/eps^2 %.7f"%(eps,speed,speed/m))
    assert abs(speed-np.linalg.norm(v))<1e-10 and speed>0
print("PASS small-radius dwell, absolute angular average and local center speed.")

