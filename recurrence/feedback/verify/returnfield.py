"""Second variation by synchronous differentiation of a ring ensemble, including changing source.
The discrete dynamics use all even degrees through 6 and measured trigonometric coefficients.
Only the prediction uses the closed time formula and analytic orientation integrals.
"""
from dynorbit import Star,beta,np,roots_legendre,solve_ivp
from scipy.special import eval_legendre
def surface(star,e):
    period=2*np.pi*(1-e)**(-1.5)
    d=star.c/(star.n+1)/e*np.sqrt(2*(1+e)/e)*beta(.5,star.n+2)
    return (d/period)**(1/(star.n+1.5))*np.sqrt(1+e)/e
n=900
phi=np.pi*(np.arange(n)+.5)/n
def shells(e,l):
    r=(1+e)/(1+e*np.cos(phi))
    T=r**2/np.sum(r**2)
    kernel=np.minimum.outer(r,r)**l/np.maximum.outer(r,r)**(l+1)
    basis=np.cos(np.outer(np.arange(0,l+1,2),phi))*T
    return basis@kernel@basis.T,basis@r**(-l-1)
expected=-12/(35*np.pi**2)
for e in [.08,.008,.0008]:
    val=shells(e,4)[0][1,2]/e
    print('eccentricity %.4f K24/e %.8f asymptote %.8f'%(e,val,expected))
assert abs(val/expected-1)<.002
assert abs(val/(-4/(35*np.pi**2))-1)>1 # control uses quadrupolar cusp
e=.2
star=Star(2.)
kappa=surface(star,e)
alpha=star.n+1.5
eps=.45
z,wz=roots_legendre(11)
angle=2*np.pi*np.arange(24)/24
flat_z=np.repeat(z,len(angle))
inc=np.sqrt(1-flat_z**2)
b0=np.tile(angle,len(z))
D2=inc**2*np.cos(2*b0)
quadrature=np.repeat(wz/2/len(angle),len(angle))
probe=2*np.pi*np.arange(48)/48
terms=[]
for l in (2,4,6):
    R,B=shells(e,l)
    m=np.arange(0,l+1,2)[:,None]
    ring=eval_legendre(l,inc[None,:]*np.cos(probe[:,None]))
    poly=(np.cos(m*probe)@ring)/len(probe)
    poly[1:]*=2
    terms.append((m,R,poly))
    if l==4:
        obs=m,poly,B
        K24,B42=R[1,2],B[1]
    if l==2:
        v=-R[1,1]*.75/5
assert K24<0 and v<0
# Compute the predicted coefficient by a separate angular integration.
x=1-z*z
c2=5*x*(7*x-6)/16
astar=-35/32*kappa*v*(wz@x**4/2)
coef=2*(wz@c2**2/2)*kappa*B42*K24*astar
print('kappa %.7g v %.7g K24 %.7g B42 %.7g B4 %.8g'%(kappa,v,K24,B42,coef))
t=np.sort(np.r_[.37,1.1,1.91,np.arange(3,7)*np.pi/4])
point=alpha**2*(-5*t*t*np.cos(4*t)/144+41*t*np.sin(4*t)/864-
        t*np.sin(2*t)/216+(31*np.cos(4*t)+9)/1152-5*np.cos(2*t)/144)
pred=coef*point
def response(amplitude,case):
    weights=quadrature*(1+amplitude*D2)
    def rhs(s,state):
        b1,j1,b2,j2=state.reshape(4,-1)
        torque,variation=0.,0.
        for m,R,poly in terms:
            a=m*(b0+s)
            f=poly*np.cos(a)
            df=-m*poly*np.sin(a)
            ddf=-m*m*f
            source=R@(f@weights)
            delta=R@(df@(weights*b1))
            if case=='frozen':delta*=0
            if case=='diagonal':delta=np.diag(R)*(df@(weights*b1))
            torque+=source@df
            variation+=delta@df+(source@ddf)*b1
        return np.r_[alpha*j1,kappa*torque,alpha*j2+.5*alpha*(alpha-1)*j1**2,kappa*variation]
    sol=solve_ivp(rhs,[0,t[-1]],np.zeros(4*len(b0)),t_eval=t,method='DOP853',
                  rtol=2.e-11,atol=2.e-14)
    assert sol.success
    m,poly,B=obs
    out=[]
    for s,state in zip(t,sol.y.T):
        b1,j1,b2,j2=state.reshape(4,-1)
        a=m*(b0+s)
        out.append(B@((-m*poly*np.sin(a)*b2-.5*m*m*poly*np.cos(a)*b1**2)@weights))
    return np.array(out)
def even(case):
    return (response(eps,case)+response(-eps,case))/(2*eps**2)
obs2=even('live')
for row in zip(t,obs2,pred):print('s %.5f ensemble % .9e formula % .9e'%row)
norm=max(abs(pred))
err=max(abs(obs2-pred))/norm
frozen=max(abs(even('frozen')-pred))/norm
diag=max(abs(even('diagonal')-pred))/norm
print('relative max error %.3g frozen %.3g diagonal %.3g'%(err,frozen,diag))
assert err<3.e-6 and min(frozen,diag)>.95
assert np.all(pred[-3:]*pred[-4:-1]<0)
print('PASS second variation with live Newton field, frozen and diagonal responses fail')
