"""Compare actual Lane-Emden orbits to the Plummer limiting sweep.
Probe the logarithmic-derivative shortcut separately including a
counterexample outside the occupied set. No enclosure is claimed.
"""
from resonance import Deep, test, require, np, sig, roots_legendre
X,W=roots_legendre(84)
w=W/2
x=(X+1)/2

def angle(u,v):
    # Plummer, integrated using analytic averages of the reciprocal mass
    z=np.sin(np.pi*x/2)**2
    q=u+z*(v-u)
    h=lambda y:y/np.sqrt(1+y*y)
    C=(h(q)-h(u))/(h(v)-h(u))
    D=(C-z)/(z*(1-z))
    return 2*np.pi*(w@(1+(v+u)/(v-u)*D)**(-.5))

def slope(u,v):
    h=.00025
    # include u=0 by a one-sided fourth-order stencil
    def f(a,b):return angle(u+a,v+b)
    deriv=lambda fn:(-25*fn(0)+48*fn(h)-36*fn(2*h)+16*fn(3*h)-3*fn(4*h))/(12*h)
    return deriv(lambda x:f(x,0)),deriv(lambda x:f(0,x))
samples=[]
for u in [0,.025,.195,.5,1,1.7]:
    for d in [.35,.7,1.6,4.]:
        a,b=slope(u,u+d)
        require(max(a,b)<0,(a,b,u,d))
        samples.append([a,b])
print('largest sampled reciprocal derivatives',np.max(samples,axis=0))
print('infinite apocenter at v=1',angle(0,1),*slope(0,1))

for k in [3,3.2,3.4]:
    h=Deep(k)
    # Deliberately beyond the occupied orbit set. The pointwise
    # inequality fails even though the sampled resonance is regular.
    r=.99999*h.R
    l=.79*r
    value=test(h,r,l)
    e=(r*r*h.ym(r)[0]-l*l*h.ym(l)[0])/(r*r-l*l)
    require(e<0 and value<0,(k,e,value))
    print('over cutoff',k,'energy deficit, normalized test',e,value)
errs=[]
for k in [3.2,3.4,3.49,3.499]:
    star=Deep(k)
    L=np.sqrt(3/star.g)
    # u,v are dimensionless reciprocal radii, u=0 replaced by
    # a fixed small positive value in the finite stars.
    errs.append(max(abs(angle(u,v)-sig(star,(L/v)**2,(L/u)**2))
                    for u,v in [(.11,.82),(.36,1.2),(.6,1.8),(.25,2.6)]))
    print('k, max sweep discrepancy',k,errs[-1])
require(max(np.diff(errs))<0 and errs[-1]<1e-3,errs)
print('PASS limit comparison and countercheck to unrestricted pointwise sign')
