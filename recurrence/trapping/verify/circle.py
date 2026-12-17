"""Test a forced circle that transmits an entire resting circle EXACTLY
but does not transmit all speeds. Check Jacobi and Riccati signs."""
import numpy as np
from scipy.integrate import solve_ivp

def test(p):
    # u=b(t) cos(q), potential -u_t - u_q^2/2.
    # The graph p=u_q goes from rest to rest.
    x=np.linspace(0,2*np.pi,61,endpoint=False)
    def rhs(t,data):
        q,v,Y,Z,S,P=data.reshape(6,-1)
        b=.7*np.exp(-t*t)
        db=-2*t*b
        F=-db*np.sin(q)+b*b*np.sin(q)*np.cos(q)
        Fq=-db*np.cos(q)+b*b*np.cos(2*q)
        return np.array([v,F,Z,Y*Fq,(Z/np.where(Y>.01,Y,1.))**2,Fq]).ravel()
    z=np.zeros_like(x)
    data=np.array([x,z+p,z+1,z,z,z])
    sol=solve_ivp(rhs,[-7,7],data.ravel(),method='DOP853',
                  rtol=2e-12,atol=3e-14,max_step=.08)
    assert sol.success
    q,v,Y,Z,S,P=sol.y[:,-1].reshape(6,-1)
    m=np.min(sol.y.reshape(6,len(x),-1)[2])
    err=np.max(np.abs(v-p))
    print('incoming %.2g mismatch %.5g min Jacobi %.5g'%(p,err,m))
    if p==0:
        assert m>.1 and err<1.e-9 and np.max(abs(Z))<1.e-8
        defect=np.max(np.abs(S+Z/Y-P))
        wrong=np.max(np.abs(S+Z/Y+P))
        print('Riccati residual %.3g sign control %.4g angle stretch %.5g'%(defect,wrong,np.max(Y)))
        assert defect<1.e-8 and wrong>.2 and np.max(Y)>2.
    elif p==.7:
        assert err>.2 and m<0
    else:
        assert err<.01 and m>.5
for p in [0.,.7,14.]:
    test(p)
print('PASS rest transmission alone misses a forced circle with a fold and nonzero scattering.')
