"""Direct work and torque on a time-dependent reversible test field.
The potential is prescribed. No self-consistent crossing is simulated."""
import numpy as np
from scipy.integrate import solve_ivp
from star import Star

Q=np.diag([1.,-1.,-1.])
def rev(z):
    return np.r_[Q@z[:3],-Q@z[3:]]
def inv(z):
    x,v=z[:3],z[3:6]
    l=np.cross(x,v)
    return np.array([s.U(np.linalg.norm(x))+.5*v@v,.5*l@l,l[-1]])
def leg(z,T):
    def ode(t,Y):
        x,v=Y[:3],Y[3:6]
        a,b=np.cos(.84*t),np.sin(.84*t)
        F=.046*np.exp(-.09*t*t)*np.array([a*x[0]+b*x[1],b*x[0]-a*x[1],0])
        tor=np.cross(x,F)
        return np.r_[v,s.acc(x)+F,v@F,np.cross(x,v)@tor,tor[-1]]
    r=solve_ivp(ode,[0,T],np.r_[z,np.zeros(3)],method="DOP853",
                rtol=5e-12,atol=5e-14,max_step=.2)
    assert r.success
    return r.y[:,-1]
for k in (1.08,1.5,2.,3.3):
    s=Star(k)
    z=np.array([.86,.43,-.21,-.12,.30,.08])
    a,b,c=leg(z,10.),leg(z,-10.),leg(rev(z),10.)
    exact=inv(a)-inv(b)
    defect=np.max(np.abs(exact-a[6:]+c[6:]))
    wrong=np.max(np.abs(exact-a[6:]-c[6:]))
    z0=np.array([.9,0.,0.,0.,.31,.1])
    fixed=np.max(np.abs(inv(leg(z0,10.))-inv(leg(z0,-10.))))
    print('k %.2f changes'%k, ' '.join('%.7g'%x for x in exact),
          'signed error %.1e fixed %.1e plus control %.4g'%(defect,fixed,wrong))
    assert defect<1e-9 and fixed<1e-9 and wrong>.001 and np.min(abs(exact))>1.e-5
print('PASS paired half-line signs. Fixed labels alone cannot detect failure.')
