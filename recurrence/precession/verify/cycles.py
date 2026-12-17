"""Check the precession response by advancing an ensemble in a time-dependent orbit-averaged field."""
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
E,mass=rule(5,-.31,.002)
J,wm=rule(8,1.,.009)
v,ww=roots_legendre(7)
phi=(np.arange(520)+.5)*np.pi/520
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
print('quadratic coefficient %.10g'%c4)
assert c4>0
# Evaluate Legendre functions by quadrature, then interpolate the angle by Fourier modes.
t=2*np.pi*np.arange(16)/16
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

def reading(angle):
    return Q[ix,iz,0]*np.cos(2*angle)+Q[ix,iz,1]*np.cos(4*angle)
def C(t):
    return np.cos(2*np.asarray(t)[...,None]*J**5)@wm
def D(t):
    return np.cos(2*np.asarray(t)[...,None]*J**5)@(wm*5*J**4)
# Recover the derivative in coupling from two finite solutions of the angular equations.
times=np.sort(np.r_[.4,1.11,2.21,3.53,np.arange(1,7)*np.pi/4])
accel=2*A[ix,iz,0]*kappa(star,E)[ix]
def traj(sign):
    def drift(t,y):
        beta,U=np.split(y,2)
        return np.r_[U**5,sign*accel*np.sin(2*beta)*C(t)]
    sol=solve_ivp(drift,[0.,times[-1]],np.r_[init,J[ij]],method='DOP853',
                  t_eval=times,rtol=2e-12,atol=1e-14)
    assert sol.success
    return np.array([weight@reading(beta) for beta in sol.y[:len(init)].T])
epsilon=.00035
obs=(traj(epsilon)-traj(-epsilon))/(2*epsilon)
x,w=roots_legendre(72)
coefficient=2*c4/Cd
predicted=[]
frozen=[]
for s in times:
    u=.5*s*(1+x)
    values=.5*s*w*(s-u)*D(2*s-u)*coefficient
    predicted.append(C(u)@values)
    frozen.append(np.sum(values))
predicted=np.array(predicted)
for s,x1,y1 in zip(times,obs,predicted):
    print('time %.5f observed % .8e predicted % .8e'%(s,x1,y1))
assert np.max(abs(obs-predicted))<1.e-6
assert np.max(abs(frozen-predicted))>.001
for n,s in enumerate(np.arange(1,7)*np.pi/4,1):
    assert (-1)**n*obs[np.argmin(abs(times-s))]>.0001
    assert abs(C(s))<.25 if n%2 else abs(C(s))>.75
print('max error %.2g frozen discrepancy %.3g'%(max(abs(obs-predicted)),max(abs(frozen-predicted))))
print('PASS first variation over six visits and intermediate phases, frozen quadrupole fails')
