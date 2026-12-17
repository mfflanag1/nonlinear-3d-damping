"""Check the single-band acceleration by advancing an ensemble in a frozen orbit-averaged field."""
from dynorbit import Star,beta,np,roots_legendre,solve_ivp
from scipy.special import eval_legendre
def kappa(star,E):
    e=1+2*E
    H=2*np.pi*(-2*E)**(-1.5)
    c=star.c/(star.n+1)/e*np.sqrt(2*(1+e)/e)*beta(.5,star.n+2)
    return (c/H)**(1/(star.n+1.5))*np.sqrt(1+e)/e
def bump(x):
    return np.exp(1-1/np.maximum(1.e-7,1-x*x))
def rule(n,mid,width):
    x,w=roots_legendre(n)
    w*=bump(x)
    return mid+x*width,w/sum(w)

eps=.65
star=Star(2.)
E,mass=rule(9,-.31,.002)
J,wm=rule(6,1.,.085)
v,ww=roots_legendre(10)
phi=(np.arange(800)+.5)*np.pi/800
ecc=1+2*E[:,None]
r=(1+ecc)/(1+ecc*np.cos(phi))
time=r*r/(r*r).sum(axis=1)[:,None]
# Signed quadrupole interaction on radial shells via direct summation.
source=mass[:,None]*time*np.cos(2*phi)
def radial_potential(x):
    y=r.ravel()[None,:]
    x=x[:,None]
    return -.2*(np.minimum(x,y)**2/np.maximum(x,y)**3)@source.ravel()
V=np.array([radial_potential(t) for t in r])
test=bump((r-(-1/(-.31)-1))/.058)
C4=np.sum(test*time*np.cos(4*phi),axis=1)
vE=np.sum(V*time*np.cos(2*phi),axis=1)/5/(4/15)
assert max(vE)<0 and min(C4)>0
Cd=(5*J**4)@wm
c4=-35/32*Cd*eps**2*np.sum(mass*kappa(star,E)*vE*C4)*(64/315)
print('predicted coefficient %.10g'%c4)
assert c4>0
# Evaluate Legendre functions by quadrature, then interpolate the angle by Fourier modes.
t=2*np.pi*np.arange(24)/24
a=np.sqrt(1-v**2)
orient=a[:,None,None]*np.cos(t[:,None]-phi)
back=a[:,None,None]*np.cos(t[:,None]+phi)
def project(l,radial):
    P=(eval_legendre(l,orient)+eval_legendre(l,back))*.5
    values=(P@((radial*time).T)).transpose(2,0,1)
    return (values@np.cos(t[:,None]*np.array([2,4])))*2/len(t)
Q=project(4,test)
A=project(2,eps*V)
idx,z,j,ang=np.meshgrid(np.arange(len(E)),np.arange(len(v)),np.arange(len(J)),t,indexing='ij')
ix,iz,ij,init=map(np.ravel,(idx,z,j,ang))
weight=mass[ix]*.5*ww[iz]*wm[ij]*(1+eps*a[iz]**2*np.cos(2*init))/len(t)
assert abs(sum(weight)-1)<1.e-12
def field(t,y):
    angle,u=np.split(y,2)
    return np.r_[u**5,2*A[ix,iz,0]*np.sin(2*angle)*kappa(star,E)[ix]]
def reading(angle):
    return Q[ix,iz,0]*np.cos(2*angle)+Q[ix,iz,1]*np.cos(4*angle)
values=np.array([.0008,.002,.006,.018])
traj=solve_ivp(field,[0.,values[-1]],np.r_[init,J[ij]],method='DOP853',t_eval=values,atol=1.e-14,rtol=1.e-12)
assert traj.success
for s,angle in zip(values,traj.y[:len(init)].T):
    result=weight@(reading(angle)-reading(init))/(s*s*c4)
    free=weight@(reading(init+s*J[ij]**5)-reading(init))/(s*s*c4)
    print('s %.5f ratio %.7f free %.2g'%(s,result,free))
    assert abs(result-1)<.01 and abs(free)<1.e-5
print('PASS one-band fourth degree acceleration with physical clock, free rotation fails')
