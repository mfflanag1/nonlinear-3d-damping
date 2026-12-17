"""Compute the conditional interior quadrupole by integrating physical orbits."""
from outside import Star,np,solve_ivp
from scipy.special import roots_legendre

def flight(star,E,d):
    p=1-d
    j=star.j(E,p)
    if not d:
        H=2*np.pi*(-2*E)**(-1.5)
        g=0.
    else:
        H,D=star.orbit(E,j)
        g=(2*np.pi-D)/H
    def rhs(t,Y):
        r=np.linalg.norm(Y[:2])
        m=1. if r>=1 else -star.R*r*r*star.sol(star.R*r)[1]/star.g
        return np.r_[Y[2:],-m*Y[:2]/r**3]
    tr=solve_ivp(rhs,(0.,H),[p,0.,0.,j/p],method='DOP853',dense_output=True,rtol=2.e-13,atol=2.e-15)
    assert tr.success
    u,w=roots_legendre(480)
    t=(1+u)*H/2
    x,y=tr.sol(t)[:2]
    r=np.hypot(x,y)
    beta=np.arctan2(y,x)+g*t
    coeff=np.cos(2*beta)
    kernel=lambda s: .5*w@(coeff*np.minimum(r,s)**2/np.maximum(r,s)**3)
    # The physical residence time must not be replaced by uniform polar angle.
    wrong=(w@(coeff*j/r**5))/(w@(j/r**2))
    test=.5*w@(coeff*np.exp(-((r-(-1/E-1))/.16)**2))
    return abs(kernel(.9)),abs(wrong),test

for k in (1.19,2.42):
    star=Star(k)
    for E in (-.35,-.24):
        vals=[flight(star,E,d) for d in (.16,.08,.05,0)]
        a,b,c,d=[v[0] for v in vals]
        print(f'k={k:.2f} E={E:.2f} inner kernels',*(f'{v[0]:.3e}' for v in vals),
              'false clock %.5f outer %.4f'%vals[-1][1:])
        assert a>b>c>100*d and d<5e-10 and vals[-1][1]>.005 and vals[-1][2]>.05
print('PASS quadrupole cancellation in the interior and visible apocenter reading')
