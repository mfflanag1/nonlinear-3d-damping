"""Slow transport with imposed s^(-2/5) interior torque. A discrete ring experiment."""
from scipy.special import roots_legendre,eval_legendre
from scipy.integrate import solve_ivp
from turns import Star,kappa,np

def clock(E):
    phi=np.arange(4096)*2*np.pi/4096
    e=1+2*E
    r=(1+e)/(1+e*np.cos(phi))
    def C(l,p):
        return np.sum(r**(1-l)*np.cos(p*phi))/np.sum(r**2)
    return C(4,2),C(6,2),C(6,4)
def coefficient(l,p,z):
    beta=np.arange(32)*2*np.pi/32
    return 2*np.mean(eval_legendre(l,np.sqrt(1-z[:,None]**2)*np.cos(beta))*np.cos(p*beta),axis=1)
star=Star(2.)
E1,E2=-.35,-.29
z,w=roots_legendre(15)
E,z,beta=np.meshgrid([E1,E2],z,2*np.pi*np.arange(48)/48,indexing='ij')
aw=np.broadcast_to(w[None,:,None]/(4*48),E.shape).ravel()
E,z,beta=(u.ravel() for u in (E,z,beta))
X=1-z*z
eps=.6
weight=aw*(1+eps*X*np.cos(2*beta))
kap=np.where(E==E1,kappa(star,E1),kappa(star,E2))
H42,H62,H64=(np.where(E==E1,f,g) for f,g in zip(clock(E1),clock(E2)))
p42,p44,p62,p64=(coefficient(l,p,z) for l,p in [(4,2),(4,4),(6,2),(6,4)])
def modes(b):
    U,V=2*np.sin(2*b),4*np.sin(4*b)
    return -kap*eps*X*U,kap*p42*H42*U,kap*(p62*H62*U+p64*H64*V)
def reading(b,derivative=False):
    u,v=(2*np.sin(2*b),4*np.sin(4*b)) if derivative else (np.cos(2*b),np.cos(4*b))
    return np.stack([np.where(E==E1,p42*u,0),np.where(E==E2,p42*u,0),p44*v])
matrix=(np.stack(modes(beta))*weight)@reading(beta,True).T
x=np.r_[np.linalg.solve(matrix[1:,:2],-matrix[1:,2]),1.]
control=x.copy()
control[0]+=.5
expected=-2.5*matrix[0]@x
assert expected>.1
print('reference curvature / 2',f'{expected:.7f}','cancelled rows',*(f'{v:.2e}' for v in abs(matrix[1:]@x)))
def flow(t,y):
    b,J=np.split(y,2)
    V,W4,W6=modes(b)
    return np.r_[5*t**4*np.maximum(J,0.)**5,5*(t**4*V+t**2*(2*W4+3*W6))]
s=np.geomspace(1.e-5,1.e-2,4)
sol=solve_ivp(flow,(0,s[-1]**.2),np.r_[beta,np.ones_like(beta)],
    rtol=2.e-13,atol=5.e-16,method='DOP853',t_eval=s**.2,max_step=.004)
assert sol.success
res=[]
for t,b in zip(s,sol.y[:len(beta)].T):
    dif=(reading(b)-reading(beta))@weight/t**2
    good=x@dif/expected
    bad=control@dif/expected
    print(f's={t:.2e} normalized quadratic signal {good:.6f} unscreened {bad:.6f}')
    res.append((abs(good-1),abs(bad-1)))
assert res[0][0]<.003 and res[0][0]<res[-1][0] and res[0][1]>10*res[-1][1]
print('PASS second-order signal under singular prescribed torque, mistuned observation fails')
