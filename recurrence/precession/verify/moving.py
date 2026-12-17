"""Check the explicit time derivative in the orbital energy on a real stellar orbit."""
from dynorbit import Star,chart,np,solve_ivp
def test(k):
    star=Star(k)
    p=.81
    _,H,_,j=chart(star,-.31,1-p)
    R=2.2
    def data(s,x):
        ep=np.array([np.cos(s),np.sin(s)])
        sites=R*np.array([ep,-ep])
        speeds=sites[:,::-1]*np.array([-1.,1.])
        y=x-sites
        r2=np.sum(y*y,axis=1)+.23
        F=-.5*y/r2[:,None]**1.5
        return -.5*np.sum(1/np.sqrt(r2)),np.sum(F,axis=0),np.sum(F*speeds)
    lam=.00037
    T=H*1.27
    def step(t,y):
        x,v=y[:2],y[2:4]
        r=np.linalg.norm(x)
        m=1. if r>=1. else -star.R*r*r*star.sol(star.R*r)[1]/star.g
        W,f,dt=data(t/T,x)
        extra=.013*np.array([np.sin(.25*t),np.cos(.35*t)])
        return np.r_[v,-m*x/r**3+lam*(f+extra),v@extra,dt/T]
    sol=solve_ivp(step,(0,4*H),[p,0.,0.,j/p,0.,0.],method='DOP853',
                rtol=6.e-14,atol=2.e-15,t_eval=np.linspace(0,4*H,501))
    assert sol.success
    y=sol.y
    E=.5*(y[2]**2+y[3]**2)+star.U(np.hypot(y[0],y[1]))
    W=np.array([data(t/T,x)[0] for t,x in zip(sol.t,y[:2].T)])
    residual=(E-E[0])/lam+W-W[0]-y[4]
    okay=np.max(abs(residual-y[5]))
    missing=np.max(abs(residual))
    wrong=np.max(abs(residual+y[5]))
    print(f'k {k} full {okay:.2g} frozen {missing:.4f} reversed {wrong:.4f}')
    assert okay<2.e-7 and missing>.04 and wrong>.08
for k in (1.08,2.,3.24):
    test(k)
print('PASS changing energy on three Lane-Emden stars, missing and reversed time derivative fail')
