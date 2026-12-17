"""Check the nonlinear energy identities on canonical dilations, including the edge.
Direct potential/velocity quadrature, primitive quadrature, and Poisson field
comparison are performed separately with the physical normalization of star.py.
"""
import numpy as np
from scipy.special import beta,roots_legendre
from star import Star

def segment(a,b,n):
    x,w=roots_legendre(n)
    return (b+a+(b-a)*x)/2,w*(b-a)/2

def dilation(k,factor):
    star=Star(k)
    r,wr=segment(.00001,max(1.,factor)*star.R,600)
    U,M,D=star.values(r)
    oldU,oldM,_=star.values(r/factor)
    radial=wr*r*r
    norm2=np.sum(wr*((M-oldM)/r)**2)
    speed,w=segment(0.,1.,384)
    # Integrate to the larger cutoff. Resolve the edge of each population.
    v1=np.sqrt(2*np.maximum(star.e0-U,0))
    v2=np.sqrt(2*np.maximum(star.e0-oldU,0))/factor
    lo=np.minimum(v1,v2)[:,None]
    hi=np.maximum(v1,v2)[:,None]
    v=np.column_stack([lo*speed,lo+(hi-lo)*speed])
    dv=np.column_stack([lo*w,(hi-lo)*w])
    E=U[:,None]+.5*v*v
    initial=oldU[:,None]+.5*(factor*v)**2
    measure=radial[:,None]*v*v*dv/(np.sqrt(2)*beta(1.5,k+1))
    a=np.maximum(star.e0-initial,0.)
    b=np.maximum(star.e0-E,0.)
    change=a**k-b**k
    direct=np.sum(measure*E*change)
    # Integral from Ein to E of (E-u) a_*(u). The factor E-e0 uses
    # the actual E also outside the initial support.
    local=(E-star.e0)*change+k/(k+1)*(a**(k+1)-b**(k+1))
    triangular=np.sum(measure*local)
    without_edge=np.sum(measure*local*((a>0)&(b>0)))
    bound=2*k*np.maximum(a,b)**(k-1)*local
    assert np.min(bound-change**2)>-1.e-12
    kinetic=np.sum(measure*b**k*.5*v*v)
    # Under this map kinetic and potential energy scale differently.
    hdiff=kinetic*(factor**-2-1)-.5*(np.sum(wr*(M/r)**2)+star.M**2/radial_limit(star,factor))*(1/factor-1)
    rel=abs(triangular/direct-1)
    relh=abs((direct-.5*norm2)/hdiff-1)
    ratio=norm2/(2*direct)
    print("k %.2f  stretch %.3f  ratio %.5f  primitive %.2g  Hamiltonian %.2g  lost boundary %.3g" %
          (k,factor,ratio,rel,relh,1-without_edge/direct))
    assert direct>0 and hdiff>0 and .01<ratio<.75
    assert max(rel,relh)<1.e-5
    assert 1-without_edge/direct>1.e-7
    assert abs((direct+.5*norm2)/hdiff-1)>.1

def radial_limit(star,factor):
    return max(1.,factor)*star.R

for k in (1.09,1.5,2.5,3.1):
    for factor in (.86,1.12):
        dilation(k,factor)
print("PASS nonlinear energy, phase primitive, wrong sign and vacuum truncation controls")
