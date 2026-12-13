"""Normalized equilibrium with continuation through s=0 by its central jet."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre

alpha=4+np.sqrt(2.)/3
N=alpha-1
def series(n):
    y=np.zeros(n+1);f=y.copy()
    y[0]=f[0]=1.
    # f=y^N gives y f'=N y' f.
    for k in range(1,n+1):
        y[k]=-3*f[k-1]/(2*k*(2*k+1))
        f[k]=sum(((N+1)*l-k)*y[l]*f[k-l] for l in range(1,k+1))/k
    return y
co=series(55)
def rhs(r,y):return (-y[1]/r**2,3*r**2*max(y[0],0.)**N)
def edge(r,y):return y[0]
edge.terminal=True
r0=1.e-6
eq=solve_ivp(rhs,[r0,20.],[1-r0**2/2,r0**3],events=edge,dense_output=True,
             method='DOP853',rtol=3.e-14,atol=2.e-16,max_step=.009)
assert eq.success and len(eq.t_events[0])==1
R=eq.t[-1]
S=R**2
def polynomial(s,der=False):
    z=np.atleast_1d(s)
    out=np.zeros(z.shape)
    i=z<.20
    assert np.all(z>-.28)
    if np.any(i):
        if der:out[i]=2*np.polynomial.polynomial.polyval(z[i],np.arange(1,len(co)+1)*co)
        else:out[i]=2*z[i]*np.polynomial.polynomial.polyval(z[i],co)
    if np.any(~i):
        r=np.sqrt(z[~i])
        u,m=eq.sol(r)
        out[~i]=2*u-m/r if der else 2*z[~i]*u
    return out if np.ndim(s) else float(out[0])
P=polynomial
def Q(a,b,s):
    def dd(c):
        close=abs(c-s)<2.e-5*max(1.,abs(c))
        q=(P(c)-P(s))/np.where(close,1.,c-s)
        if np.any(close):
            d=c-s[close]
            mid=(c+s[close])/2
            # Two-node average of the derivative on the short interval.
            q[close]=(P(mid+d/np.sqrt(12.),True)+P(mid-d/np.sqrt(12.),True))/2
        return q
    return (dd(a)-dd(b))/(b-a)
xi,wt=roots_legendre(92)
def period(a,b):
    s=a+(b-a)*np.sin(np.pi/4*(1+xi))**2
    q=Q(a,b,s)
    assert np.min(q)>0
    return np.pi/2*(wt@q**(-.5))
def energy(a,b):return (P(b)-P(a))/(2*(b-a))

