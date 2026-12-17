"""Sparse spectral calculation in actual Lane--Emden frequencies. Compute the cross terms exactly
in the angular arc by quadrature, without assuming independent phases. This tests the leading
kick formula, not an evolution of Vlasov matter.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from orbits import Orbit

st=Orbit(1.9)
def integrate(n,d=.003,z=.16,m=6):
    E=st.u0+np.linspace(.285,.68,121)
    grid=np.array([st.freq(e,d*d*z) for e in E])
    assert np.all(np.diff(grid)<0.)
    e=CubicSpline(grid[::-1],E[::-1])
    s,w=roots_legendre(n)
    x=.5*((grid[0]-grid[-1])*.9*s+grid[-1]+grid[0])
    jac=-1/e(x,1)
    assert np.min(jac)>0.
    dist=(1-s*s)**5*w
    dist/=dist.sum()
    v=np.sqrt(2*(e(x)-st.u0))
    # Isolated response on y>0 with finite pulse width.
    y,wy=roots_legendre(196)
    y=2.25*(y+1.)
    wy=2.25*wy
    q,wq=roots_legendre(28)
    wq=wq*(1-q*q)**5
    wq/=wq.sum()
    B=0.
    for tt,wt in zip(.15*q,wq):
        delta=y[None,:]/x[:,None]+tt
        r=np.sqrt(z/v[:,None]**2+(v[:,None]*delta)**2)
        B+=wt*np.maximum(1-(2*r-3)**2,0.)**6*v[:,None]**2*delta/r
    Q0=15.
    p0=Q0/d
    lag=.69*p0
    pulse=.34*p0+np.arange(m)
    k=.165
    sigma=k*lag/d
    alpha=-.082*jac[:,None]*k*d*(lag-pulse[None,:])/Q0
    modes=np.rint(-sigma/pulse).astype(int)
    assert np.max(abs(modes*pulse+sigma))<1./d**2
    assert np.min(abs(modes*d+k))>.1
    def core(j):
        # Integrate both halves of the signed pulse.
        arg=d*j*y
        out=[]
        for i in range(m):
            y0=alpha[:,i,None]*B
            out.append(2*((np.cos(y0)-1)@(np.cos(arg)*wy)+np.sin(y0)@(np.sin(arg)*wy)))
        return np.array(out)
    rows=[]
    for i,j in enumerate(modes):
        amp=core(j)
        match=(amp*dist*np.exp(1j*j*(pulse-pulse[i])[:,None]*x)).sum()
        switched=(core(-j)*dist*np.exp(-1j*j*(pulse-pulse[i])[:,None]*x)).sum()
        adjacent=(amp*dist*np.exp(1j*j*(pulse-pulse[i]+.83)[:,None]*x)).sum()
        wrong=(amp*dist*np.exp(1j*j*(pulse-pulse[i]+8.)[:,None]*x)).sum()
        self_term=amp[i]@dist
        rows.append([match.real,self_term,abs(match-self_term),abs(wrong),switched.real,abs(adjacent)])
    return np.array(rows)
old=integrate(420)
new=integrate(820)
print("columns: packet real, isolated, cross modulus, detuned, reversed angular sign, adjacent")
for row in new:
    print("%.8e %.8e %.3e %.3e %.8e %.3e"%tuple(row))
print("mesh drift %.2e"%np.max(abs(old-new)))
assert np.min(new[:,0])>1.e-4 and np.max(new[:,4])<-1.e-4
assert np.max(new[:,2:4])<.004*np.min(new[:,1])
assert new[0,5]<1.e-6 and np.min(new[1:,5])>3.e-4
assert np.max(abs(old-new))<1.e-7
print("PASS six deterministic packets, mutual terms, detuning and angular reversal")
