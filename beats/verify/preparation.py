"""Audit the scalar vacuum preparation by direct convex costs. The density-of-states
factor on each energy layer is computed on a Lane-Emden star by velocity integration."""
import numpy as np
import mpmath as mp
mp.mp.dps=48
from scipy.optimize import brentq
from star import Star,gauss
def test(k):
    star=Star(k)
    depth=-1-star.U(0.)
    x,w=gauss(52)
    def volume(t):
        if t>=1: return 0.
        r=brentq(lambda a:-1-star.U(a)-t*depth,0.,2.)
        y=r*(1+x)/2
        return .5*r*np.dot(w,y*y*np.sqrt(np.maximum(0.,(-1-star.U(y))/depth-t)))
    # Integration over a velocity shell gives sqrt(E-U). The constant prefactor cancels.
    def eval_cost(eta):
        eps=eta**3
        edges=np.array([-2*eps,-eps,0.,eps,2*eps,eta,2*eta,3*eta,6*eta,.5,1.])
        z=[];q=[]
        for a,b in zip(edges[:-1],edges[1:]):
            z.extend(a+(b-a)*(x+1)/2)
            q.extend((b-a)*w/2)
        cost=np.zeros(2)
        eps=mp.mpf(eps)
        K=mp.mpf(k)
        for e0,weight in zip(z,q):
            v=volume(e0)
            e=mp.mpf(float(e0))
            cut=min(1,max(0,e/eta-2))
            cut=cut**2*(3-2*cut)
            starval=max(e,0)**k
            p=k*max(e,0)**(k-1)
            for sign in (-1,1):
                d=e+sign*eps
                G=max(d,mp.mpf('0'))**K
                f=[starval+sign*eps*p*c for c in (cut,0)]
                assert min(f)>=0
                # Exterior penalty included. Work at high precision before scaling.
                for i,F in enumerate(f):
                    scaled=(K/(K+1)*(F**(1+1/K)-G**(1+1/K))-d*(F-G))/eps**2
                    cost[i]+=v*weight*float(scaled)
        return cost
    c1,c2=eval_cost(.03/depth),eval_cost(.015/depth)
    powers=np.log2(c1/c2)
    print("k %.2f depth %.4g halving exponent %.5f control %.5f"%(k,depth,*powers))
    assert powers[0]>.77 and abs(powers[1])<.02 and c2[0]<c2[1]*.5
for k in (1.05,1.5,2.4,3.25):
    test(k)
print("PASS direct Lane-Emden vacuum preparation costs and omitted first variation control.")
