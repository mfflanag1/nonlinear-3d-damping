"""Measure work and |L| by actual endpoints in a tilted quadrupole pulse.
This is an imposed field, so transmission SHOULD fail."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from orbits import Star

star=Star(1.5)
E=-.70
nu,_,mean=star.passage(E,0.)
a=star.passage(E,1.e-4)[1]*1.e4
q0=.57
p0=-.7
scale=2.2
def torque(s,q): return 2.*mean*np.exp(-s*s)*np.sin(2*q)
def circle(s,z): return [a*z[1],scale*torque(s,z[0])]
sol=solve_ivp(circle,[-4,4],[q0,p0],method="DOP853",rtol=1e-12,atol=3e-14)
assert sol.success
pred=(sol.y[1,-1]-p0)/scale
free=quad(lambda s:torque(s,q0+a*p0*(s+4)),-4,4)[0]
print('limit %.7g free path %.7g'%(pred,free))
assert abs(pred-free)>.1 and abs(pred)>.1
def evolve(eps):
    O=.028*eps
    d=.06*eps**3
    B=scale*d**2
    j=star.jc(E,O)+d*p0
    R=star.ra(E,j)
    psi=q0-4*O/d
    c,s=np.cos(psi),np.sin(psi)
    initial=[R*c,R*s,0,-s*j/R,c*j/R,0]
    # Potential B exp(-s^2) [(x^2-y^2)cos(2Ot)+2xy sin(2Ot)+0.3xz cos(2Ot)].
    def rhs(t,z):
        x,y,h=z[:3]
        r=np.linalg.norm(z[:3])
        assert r<4.
        f=-star.Up(r)/r
        A=-B*np.exp(-(d*t)**2)
        c,s=np.cos(2*O*t),np.sin(2*O*t)
        return [*z[3:],x*f+A*((2*x+.3*h)*c+2*y*s),
                y*f+A*(-2*y*c+2*x*s),h*f+A*.3*x*c]
    out=solve_ivp(rhs,[-4/d,4/d],initial,method='DOP853',rtol=1.2e-12,atol=2e-14)
    assert out.success
    x=out.y[:3,-1]
    v=out.y[3:,-1]
    L=np.cross(x,v)
    T=(np.linalg.norm(L)-j)*d/B
    W=(star.U(np.linalg.norm(x))+.5*v@v-E)*d/(B*O)
    tilt=np.linalg.norm(L[:2])/np.linalg.norm(L)
    print('eps %.3f j %.5g torque %.6g work %.6g tilt %.4g'%(eps,j,T,W,tilt),flush=True)
    return abs(T-pred),abs(W-T),tilt
err=np.array([evolve(e) for e in [.4,.27,.18]])
assert np.all(err[-1,:2]<.55*err[0,:2]) and err[-1,2]>.001
assert err[-1,0]<.4*abs(pred-free) and err[-1,1]<.08
print('PASS measured near-radial work and torque approach the nonlinear circle prediction.')
