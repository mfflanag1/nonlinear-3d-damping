"""Exact comparison of b-powers and an orbit test of the static potential correction."""
from dynorbit import Star,chart,np,solve_ivp
import sympy as sy
k=sy.Symbol('k')
q=sy.Rational
for rho,lo,hi in [((k-1)/8,1,q(9,5)),(q(1,10),q(9,5),q(7,2))]:
    T=-k-3
    l=1-T
    mu=l/4
    eta=mu+rho/4
    H=T/2-eta
    s=H-T
    goal=eta+rho
    goal0=s+2*goal
    pairs={
        'energy flux':(1+2*rho-T-3*eta,goal),
        'angular flux':(2+rho-T-3*eta,goal),
        'source constant':(-T,goal0),
        'endpoint':(rho-H-eta,goal),
        'derivative':(-q(1,4)-T-2*eta,goal),
        'physical change':(s,2*rho),
        'angle shift':((s-q(1,4))/2,rho),
        'near component':(1+k/2,eta+2*rho),
        'frame contribution':(s+1-q(1,4),goal),
        'frame rotation':(2*s-q(1,4),goal),
        'mean work':(s,2*rho),
        'nonzero work':(H+goal0,2*rho),
        'phase residual':(s+goal,2*s),
        'support':(s+1,q(3,2))}
    for key,(a,b) in pairs.items():
        m=sy.expand(a-b)
        assert sy.diff(m,k,2)==0
        if key in ('energy flux','nonzero work'):
            assert m==0
        else:
            assert m.subs(k,lo)>=0 and m.subs(k,hi)>0,(key,m)
    # Retaining the O(1) static energy forcing loses a factor 1/d.
    assert sy.expand(1+rho-T-3*eta-goal+rho)==0
    if hi>2:
        assert sy.expand(-H/(k+3)).subs(k,2)==q(161,200)
    print('exact powers checked',len(pairs),'interval',lo,hi,'uncorrected loss exponent',-rho)
star=Star(2.)
p=.81
_,H,_,j=chart(star,-.31,1-p)
# Force of a fixed pair of smooth sources, plus an explicitly time-dependent test force.
sites=np.array([[1.32,.32],[-1.32,-.32]])
def frozen(x):
    y=x-sites
    r2=np.sum(y*y,axis=1)+.28
    return -.5*np.sum(r2**(-.5)),-.5*np.sum(y/r2[:,None]**1.5,axis=0)
lam=.00055
def step(t,y):
    x,v=y[:2],y[2:4]
    r=np.linalg.norm(x)
    m=1. if r>=1. else -star.R*r*r*star.sol(star.R*r)[1]/star.g
    variable=.035*np.array([np.sin(.54*t),np.cos(.19*t)])
    return np.r_[v,-m*x/r**3+lam*(frozen(x)[1]+variable),v@variable]
res=solve_ivp(step,(0,3*H),[p,0,0,j/p,0],method='DOP853',atol=2.e-15,rtol=6.e-14,
              t_eval=np.linspace(0,3*H,901))
assert res.success
Y=res.y
E=.5*(Y[2]**2+Y[3]**2)+star.U(np.hypot(Y[0],Y[1]))
W=np.array([frozen(x)[0] for x in Y[:2].T])
gap=(E-E[0])/lam-Y[4]
error=np.max(abs(gap+W-W[0]))
wrong=np.max(abs(gap-W+W[0]))
print('integrated normalized work error %.2g, omitted %.3f, wrong sign %.3f'%(error,np.max(abs(gap)),wrong))
assert error<3.e-7 and np.max(abs(gap))>.2 and wrong>.4
print('PASS improved horizon ledger and modified energy, static drift control fails')
