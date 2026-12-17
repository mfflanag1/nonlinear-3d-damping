"""Compare the two-root work law with an enclosed-mass measurement in radius.
Locate intersections by an independent sign scan and bisection on the two legs.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

def pair(v, a, y, u):
    b = y @ u
    gap = v*v-u@u
    det = b*b + gap*(y@y-a*a)
    if det<=0:
        return 0.
    s=(b+np.array([-1.,1.])*np.sqrt(det))/gap
    x=np.hypot(a,v*s)
    return 1/x[0]-1/x[1]

def legs(v, a, y, u):
    uv = np.sqrt(u@u)
    M = 1.2*(1+a+np.linalg.norm(y))/(1-uv/v)
    mesh = a+(M-a)*np.linspace(0.,1.,4001)**2
    def test(r, sign):
        t=sign*np.sqrt((r-a)*(r+a))/v
        return np.linalg.norm(y+t[...,None]*u,axis=-1)-r
    edges = [a,M]
    for sign in [1.,-1.]:
        obs=test(mesh,sign)
        for i in np.flatnonzero(obs[:-1]*obs[1:]<0):
            edges.append(brentq(lambda r: test(np.asarray(r),sign),
                                mesh[i],mesh[i+1],xtol=1.e-14))
    edges.sort()
    result=0.
    for lo,hi in zip(edges,edges[1:]):
        r = np.asarray((lo+hi)/2.)
        inside = int(test(r,-1.)<0.)-int(test(r,1.)<0.)
        if inside:
            result+=inside*quad(lambda q: 1/(q*q),lo,hi,epsabs=1.e-12)[0]
    return result

rng=np.random.default_rng(236112)
for a in [0.,.22,.9,1.4]:
    err=wrong=reverse=0.
    counts=[0,0,0]
    for j in range(84):
        v=1.7
        y,u=rng.normal(size=(2,3))
        y*=rng.uniform(.21,2.4)/np.linalg.norm(y)
        u*=rng.uniform(.23,1.56)/np.linalg.norm(u)
        predicted=pair(v,a,y,u)
        work=legs(v,a,y,u)
        counts[int(np.sign(predicted))+1]+=1
        err=max(err,abs(predicted-work))
        wrong=max(wrong,abs(predicted+work))
        reverse=max(reverse,abs(2*(y@u)/(v*(y@y))-work))
        assert abs(pair(v,a,y,-u)+work)<3.e-10
    print("impact %.2f  (negative,zero,positive)=%s  error %.2g  sign control %.3f  diameter mismatch %.3g" %
          (a,counts,err,wrong,reverse))
    assert err<3.e-10 and wrong>.05
    assert (a==0 and reverse<3.e-10) or (a>0 and reverse>.005)
assert counts[1]>5
# The speed hypothesis matters even on a diameter.
y=np.array([1.,0.,0.])
u=np.array([2.,0.,0.])
# Here |1+2t|<|t| only on (-1,-1/3).
overtake=quad(lambda t: 1/t**2,-1,-1/3)[0]
assert abs(overtake-2.)<1.e-10 and abs(overtake-2*y@u)>1.
print('PASS independent two-leg test, sign, finite impact and speed-gap controls')
