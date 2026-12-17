"""An integration-by-parts test on a folded canonical map of a cylinder.
Use a shear, momentum kick and shear. The density of volume and the angular
primitive of the second test both vary on the momentum axis.
"""
import numpy as np
from scipy.special import roots_legendre
d=.14

def one(n):
    x,w=roots_legendre(n)
    t,wt=roots_legendre(84)
    x=x[:,None]
    t=t[None,:]*d
    wt=wt*d
    # theta' = theta + a*x. Apply X=x+b*sin(theta') then Theta=theta'+c*X.
    a,b,c=4.,.57,6.
    u=t+a*x
    X=x+b*np.sin(u)
    out=u+c*X
    DX=1+b*a*np.cos(u)
    DS=a+c*DX
    assert DS.min()<0 and DS.max()>0
    z=(out+np.pi)%(2*np.pi)-np.pi
    g=np.maximum(0.,1-(z/d)**2)
    A=t/d*np.maximum(0.,1-(t/d)**2)**5
    B=z/d*g**5
    P=-d*g**6/12
    W=(1-x*x)**4*(1+.4*x)
    dW=-8*x*(1-x*x)**3*(1+.4*x)+.4*(1-x*x)**4
    G=1+.4*np.sin(12*X+.9)
    beta=4.8*np.cos(12*X+.9)
    # Regularized reciprocal. It vanishes at the folds.
    h=DS/(1+DS*DS)
    hx=(1-DS*DS)/(1+DS*DS)**2*(-c*b*a*a*np.sin(u))
    def integral(y):
        return w@(y@wt)
    direct=integral(A*W*B*G)
    pieces=np.array([integral(A*W*B*G*(1-h*DS)),
                     -integral(A*dW*h*P*G),
                     -integral(A*W*hx*P*G),
                     -integral(A*W*h*beta*DX*P)])
    return direct,pieces,integral(abs(A*W*B*G))
for n in (1200,2400,4800):
    value,parts,raw=one(n)
    err=abs(value-parts.sum())
    print(n,"work %.9g unsigned %.8g residual %.3g omitted x derivative %.3g omitted output frequency %.3g"%
         (value,raw,err,abs(parts[2]),abs(parts[3])))
assert err<1.e-10 and raw>abs(value)*4
assert min(abs(parts[2:]))>max(1.e4*err,.05*abs(value))
print("PASS multiple folds and both product-rule controls")
