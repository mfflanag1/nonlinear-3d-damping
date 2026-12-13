"""Test opposite-time projections against a solvable reversible nonlinear
saddle plus a neutral variable. This is a check of integration directions
and estimates, not a Vlasov-Poisson simulation."""
import numpy as np
from scipy.integrate import cumulative_simpson
lam=.83
beta=.55
def solve(T,a,b,n=240,wrong=False):
    # x'=lam*x+x^2, y'=-lam*y-y^2, w'=x^2-y^2
    # x(T)=a, y(-T)=b, w(0)=x(0)+y(0)
    t=np.linspace(-T,T,2*T*n+1)
    row=T*n
    pos=np.exp(lam*(t-T))
    neg=pos[::-1]
    def integ(z):
        return cumulative_simpson(z,dx=1/n,initial=0)
    def update(x,y):
        X=pos*(a+(-1 if not wrong else 1)*integ((x*x/pos)[::-1])[::-1])
        Y=neg*(b-integ(y*y/neg))
        return X,Y
    x,y=a*pos,b*neg
    for it in range(100):
        X,Y=update(x,y)
        loss=max(abs(X-x)/pos+abs(Y-y)/neg)
        x,y=X,Y
        if loss<2.e-14: break
    assert loss<2.e-14
    q=integ(x*x-y*y)
    w=x[row]+y[row]+q-q[row]
    exact=lambda a,p:lam*a*p/(lam+a*(1.-p))
    U,V=exact(a,pos),exact(b,neg)
    primitive=lambda x:x-lam*np.log1p(x/lam)
    A=primitive(U)+primitive(V)
    W=U[row]+V[row]+A-A[row]
    err=max(np.max(abs(x-U)),np.max(abs(y-V)),np.max(abs(w-W)))
    shadow=max(np.max(abs(w[row:]-primitive(U[row:]))),np.max(abs(w[:row+1]-primitive(V[:row+1]))))
    if not wrong:
        assert err<5e-11
        if a==b:
            assert np.max(abs(x-y[::-1]))<1.e-12 and np.max(abs(w-w[::-1]))<1.e-12
        ratio=(abs(x)+abs(y)+abs(w))*np.exp(beta*(T-abs(t)))
        assert max(ratio)<.36
    return err,shadow,abs(x[row])+abs(y[row])
for a,b in [(.082,.082),(.09,-.043)]:
    for T in (3,6,12,18):
        err,shadow,mid=solve(T,a,b)
        print("a %+.3f b %+.3f T %d exact error %.2g shadow %.4g midpoint %.4g"%(a,b,T,err,shadow,mid))
        if T==3:
            first=shadow
        if T==18:
            assert shadow<first*1.e-5 and mid<1.e-6
    bad=solve(6,a,b,wrong=True)[0]
    print("wrong future orientation %.4g"%bad)
    assert bad>1.e-3
print("PASS reversible and independent endpoints, central forcing, exponential matching and sign control.")
