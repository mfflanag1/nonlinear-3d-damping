"""Hamiltonian model with a quadratic coupling and an exact spin.
The outgoing branch selected by both constraints is curved."""
import numpy as np
from scipy.integrate import solve_ivp,quad
la=.62-.73j
mu=.43+.31j
chi=.51
a=.24+.39j
v=.18-.12j
part=chi*v**2/(2*mu-la)
# Real Hamiltonian Re(la*x*y + mu*u*w + chi*y*u^2),
# canonical real coordinates (Re x, Im x, Re y,-Im y), similarly u,w.
def ode(t,r):
    x,y,u,w=r
    return [la*x+chi*u*u,-la*y,mu*u,-mu*w-2*chi*y*u]
def charges(state):
    x,y,u,w=state
    return np.array([np.real(la*x*y+mu*u*w+chi*y*u*u),np.real(-2j*x*y-1j*u*w)])
def state(T,x):
    r=solve_ivp(ode,[0,T],[x,a,v*np.exp(-mu*T),0j],rtol=2e-12,atol=5e-15,method='DOP853')
    assert r.success
    return r.y[:,0],r.y[:,-1]
for T in (4,8,12,16):
    # Solve the exact constraints by measuring the two initial responses.
    base=charges(state(T,0j)[0])
    mat=np.stack([charges(state(T,d)[0])-base for d in (1,1j)],axis=1)
    x=np.array([1,1j])@np.linalg.solve(mat,-base)
    st,en=state(T,x)
    assert np.linalg.norm(charges(en))<2.e-10
    z=.23+.14j
    # Independent terminal shooting by the two real responses.
    end0=state(T,0j)[1][0]
    responses=np.array([state(T,d)[1][0]-end0 for d in (1,1j)])
    goal=part+z-end0
    start=np.array([1,1j])@np.linalg.solve(np.array([responses.real,responses.imag]),[goal.real,goal.imag])
    initial,final=state(T,start)
    assert abs(final[0]-part-z)<1.e-9
    pred=np.real(a*np.exp(-la*T)*np.array([la,-2j])*z)
    err=np.linalg.norm(charges(initial)-pred)*np.exp(la.real*T)
    print('T %2d selected graph error %.5g scaled charge error %.5g linear control %.5g'%
          (T,abs(en[0]-part),err,abs(en[0])))
    if T==16:
        assert abs(en[0]-part)<.002 and err<.002 and abs(en[0])>.01
def mass(rate,T):
    return quad(lambda t:np.exp(la.real*(T-t))*np.exp(2*rate*(t-T)),0,T)[0]
ratios=[mass(c,60)/mass(c,30) for c in (.2,la.real/2,mu.real)]
print("weighted cost doubling ratios", ' '.join('%.6g'%x for x in ratios))
assert ratios[0]>100 and abs(ratios[1]-2)<1e-10 and abs(ratios[-1]-1)<.001
print('PASS constrained matching, charge asymptotic and half-rate cutoff in a Hamiltonian model.')
