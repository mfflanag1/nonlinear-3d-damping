"""Time-domain test with an independently assembled angular evolution.

Launch using only the first three coefficients from detune.py.
Integrate in lab longitude, measure terminal reflection against the
detuned angle, repeat with the nonzonal correction removed and both
spin and the two cubic solvability conditions solved again.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammaln, lpmv
from detune import assemble, test, gauss


def experiment(cells,L):
    data=assemble(1.5,cells,20)
    K,b,j,lam,x,y,_=data
    ratio=6.
    launches=test(data,L,ratio,launches=True)
    delta=lam*ratio
    time=np.pi/(4*lam)
    z,w=gauss(45,-1.,1.)
    w/=2
    basis=[(m,l) for l in range(1,L+2) for m in range(-l,l+1)
           if (2*l-m)%4==2]
    m,l=np.array(basis).T
    mm=np.abs(m)
    # Real latitude factors for both signs. Use the l+1
    # recurrence for the derivative, unlike the shooting setup.
    def lat(m,l):
        norm=np.exp(.5*(np.log(2*l+1)+gammaln(l-m+1)-gammaln(l+m+1)))
        a=lpmv(m,l,z[:,None])
        up=lpmv(m,l+1,z[:,None])
        return norm*a,norm*((l+1)*z[:,None]*a-(l-m+1)*up)/(1-z[:,None]**2)
    H,D=lat(mm,l)
    assert np.max(np.abs((H.T@(w[:,None]*H)-np.eye(len(m)))*(m==m[:,None])))<1.e-11
    idx,r,s=np.where((m[:,None,None]==m[None,:,None]+m[None,None,:])&
                     (l[None,None,:]%2==0))
    coeff=(w[:,None]*H[:,idx]*(m[r]*H[:,r]*D[:,s]-m[s]*H[:,s]*D[:,r])).sum(axis=0)
    take=np.abs(coeff)>2.e-11
    idx,r,s,coeff=[a[take] for a in (idx,r,s,coeff)]
    mats=np.stack([-K(t) if t%2==0 else np.zeros((len(j),len(j))) for t in l])
    from scipy.sparse import csr_matrix
    collect=csr_matrix((coeff,(idx,np.arange(len(idx)))),shape=(len(m),len(idx)))
    def fun(_,arr):
        q=arr.reshape(len(m),len(j))
        f=np.einsum('mab,mb->ma',mats,q)
        return (-1j*(collect@(q[r]*f[s]))/j).ravel()
    def measure(eta,launch):
        u,v=launch
        state=np.zeros((len(m),len(j)),dtype=complex)
        state[basis.index((0,1))]=b*j/np.sqrt(3.)
        for k,(p,t) in enumerate(basis):
            if t==2:
                state[k]+=eta*b*(x+y)*np.dot(w*H[:,k],1-z*z)/2
            state[k]+=eta**2*u.get((abs(p),t),0.)+eta**3*v.get((abs(p),t),0.)
        assert abs(np.dot(state[basis.index((0,1))],j))<1.e-14
        sol=solve_ivp(fun,(0.,time),state.ravel(),method='DOP853',atol=3.e-17,rtol=1.e-13)
        assert sol.success
        q=sol.y[:,-1].reshape(state.shape)
        assert abs(np.linalg.norm(q)-np.linalg.norm(state))<2.e-14
        residual=2*(q*np.exp(1j*m[:,None]*(np.pi/4+delta*time*eta**2))).imag
        return np.linalg.norm(residual),np.linalg.norm(residual[mm==4])
    rows=[]
    for eta in [.04,.02,.01,.005]:
        out=np.array([measure(eta,launch) for launch in launches])
        rows.append(out)
        print(f" eta={eta:.3f} full/4th corrected {out[0,0]:.4e} {out[0,1]:.4e} "
              f"zonal only {out[1,0]:.4e} {out[1,1]:.4e}")
    power=np.log2(rows[-2]/rows[-1])
    print(" final exponents (corrected, zonal)"," ".join(f"{v:.3f}" for v in power.ravel()))
    assert abs(power[0,0]-5)<.12 and abs(power[0,1]-6)<.12
    assert abs(power[1,1]-4)<.1 and rows[-1][0,1]<.02*rows[-1][1,1]


experiment(160,5)
experiment(260,9)
print("PASS lab-frame time integration and recomputed zonal control")
