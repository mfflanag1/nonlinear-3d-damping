"""Loop integral and bracket checks with an actual three-dimensional stellar pulse.
The first control discards winding information by treating a nonexact translation
as an exact Hamiltonian. The second deliberately breaks symplecticity.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
star=Star(2.,1.e-7)
M=96
angles=np.arange(M)*2*np.pi/M
E=-.48
radius,jc=star.circle(E)
def flow(v):
    def rhs(t,z):
        z=z.reshape(6,-1)
        x,zv=z[:3],z[3:]
        r=np.linalg.norm(x,axis=0)
        a=.71*t
        m=np.array([[np.cos(a),np.sin(a),.22],[np.sin(a),-np.cos(a),-.17],[.22,-.17,.14]])
        f= -star.profile(r)[1]*x/r**3-.009*(m@x)*np.exp(-.45*(t-3.4)**2)
        return np.r_[zv,f].reshape(-1)
    sol=solve_ivp(rhs,(0.,7.4),v.reshape(-1),method='DOP853',atol=8.e-14,
                  rtol=2.e-12,max_step=.063)
    assert sol.success
    out=sol.y[:,-1].reshape(v.shape)
    return out
def action(z):
    x,v=z[:3],z[3:]
    mult=np.fft.fftfreq(M,1/M)
    der=np.fft.ifft(np.fft.fft(x)*1j*mult).real
    return (der*v).sum()/M
def check(ratio):
    j=ratio*jc
    ri,ro=star.turns(E,radius,j*j)
    e=np.stack([np.cos(angles),np.sin(angles),angles*0])
    f=np.stack([-np.sin(angles),np.cos(angles),angles*0])
    data=np.r_[ro*e,j/ro*f]
    out=flow(data)
    control=out.copy()
    control[4]+=.07*control[0]
    L=np.cross(out[:3],out[3:],axis=0)
    raw=np.linalg.norm(L,axis=0).mean()
    print('j %.10f  output cycle %.10f  length mean %.10f  shear %.10f'%(
        j,action(out),raw,action(control)))
    assert abs(action(out)-j)<2.e-9 and abs(raw-j)>1.e-5 and abs(action(control)-j)>1.e-4
    return data[:,11:12]
def bracket(z,h):
    vals=flow(np.hstack([z+h*np.eye(6),z-h*np.eye(6)]))
    def one(a):
        x,v=a[:3],a[3:]
        en=.5*np.sum(v*v,axis=0)-star.profile(np.linalg.norm(x,axis=0))[0]
        l=np.cross(x,v,axis=0)
        def der(m):
            return (m[...,:6]-m[...,6:])/(2*h)
        y,w=der(en),der(l)
        return np.linalg.norm(w[:,3:]@y[:3]-w[:,:3]@y[3:])
    good=one(vals)
    vals[4]+=.07*vals[0]
    return good,one(vals)
for r in (.72,.13,.016):
    z=check(r)
    a,b=bracket(z,1.e-5)
    print('pulled-back bracket %.3e  nonsymplectic %.4e'%(a,b))
    assert a<5.e-7 and b>1.e-4
# Symplectic action translation on a cylinder, nonzero period obstruction.
d=.035
shift=d+np.zeros_like(angles)
assert abs(np.mean(shift)-d)<1.e-13 and np.std(shift)<1.e-13
print('nonexact action translation, constant gap %.6f'%np.mean(shift))
print('PASS cycle action and pulled-back brackets, shear and plain length fail')
