"""The time-position dilation of the zero fast mode, checked by flights in Cartesian space."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
from scipy.special import roots_legendre
from orbits import Star,pi

def circle(star,x,v):
    E=.5*(v@v)+star.W(np.linalg.norm(x))
    L=np.cross(x,v)
    H,B,*_=star.periods(E,np.linalg.norm(L))
    def rhs(t,z):
        r=np.linalg.norm(z[:3])
        a=star.phi(r,1)/r if r>1.e-12 else 1.
        return np.r_[z[3:],-a*z[:3]]
    sol=solve_ivp(rhs,[0.,2*H],np.r_[x,v],dense_output=True,
                  method="DOP853",rtol=3.e-12,atol=2.e-14)
    t,w=roots_legendre(240)
    time=H*(1.+t)
    z=sol.sol(time)
    pos=Rotation.from_rotvec(-np.outer(time*B/H,L)).apply(z[:3].T)
    vel=Rotation.from_rotvec(-np.outer(time*B/H,L)).apply(z[3:].T)
    return B/H,pos,vel,w*.5

def obs(table,angle):
    _,x,v,w=table
    inv=Rotation.from_rotvec(angle)
    x=inv.apply(x)
    v=inv.apply(v)
    return w@(np.sin(1.8*x[:,0]+.4*v[:,2]+.9)*np.cos(.8*v[:,0]-.6*v[:,1])+x[:,1]*v[:,2])

for k in (1.16,2.77):
    star=Star(k)
    v=np.array([.3,.72,-.16])
    y=np.array([1.1,-.22,.84])
    zero=circle(star,np.zeros(3),v)
    err=[]
    for b in (.04,.02,.01,.005):
        tab=circle(star,b*y,v)
        other=circle(star,2*b*y,v)
        L=np.cross(y,v)
        a=[]; paired=[]; wrong=[]
        for q in np.linspace(.32,.82,21):
            phi=-q*b**(-.5)*L
            u=obs(tab,phi*tab[0])
            a.append(u-obs(zero,phi*zero[0]))
            paired.append(u-obs(other,phi*other[0]))
            # Changing y while keeping time fixed destroys the paired leading term.
            wrong.append(u-obs(other,2*phi*other[0]))
        rms=lambda u:np.sqrt(np.mean(np.square(u)))
        out=(rms(a),rms(paired),rms(wrong))
        print(f"k={k:.2f} b={b:.4f} radial={out[0]:.6f} paired={out[1]:.6f} unchanged time={out[2]:.6f}")
        err.append(out)
    vals=np.array(err)
    assert np.max(vals[:,:2]/np.array([.04,.02,.01,.005])[:,None])<4
    assert vals[-1,0]<.35*vals[0,0] and vals[-1,2]>6*vals[-1,1]
print("PASS corrected Cartesian average with paired dilation and an unmatched clock")
