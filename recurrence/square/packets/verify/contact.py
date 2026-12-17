"""Vacuum cost in a local model. The root sits outside the occupied
column, including exact contact. Use original differentiated quotients
and geometric quadrature of the double pole, without triangle bounds."""
import numpy as np
from numpy.polynomial.legendre import leggauss
nodes,weights=leggauss(26)

def cost(k,y,r,x,gap,layer,broken=False):
    # Physical frequency t=b+gap. An unoccupied root permits u_t=1.
    # The test is (1+b)/(b+gap-x+i*y), divided by x-i*y.
    left,right=(-y,r) if layer else (r,.5)
    g=y*2.**np.arange(55)
    knots=np.r_[0.,g,x-gap,x-gap+g,x-gap-g]
    pieces=np.unique(np.r_[left,knots[(left<knots)&(knots<right)],right])
    w=np.diff(pieces)[:,None]/2
    b=pieces[:-1,None]+w*(nodes+1)
    z=x-1j*y
    f=(gap-z-1)/((b+gap-z)**2*z)
    pr=(np.maximum(0.,b)+y)**(k-1)
    mass=pr**2 if layer and not broken else pr
    norm=np.sqrt(np.sum(w*weights*mass*abs(f)**2))
    return norm*y**1.5/r**(k-2 if layer else -max(0.,3-k)/2)

for k in [2.22,2.33,2.6,3.1]:
    worst=[0.,0.]
    wrong=[]
    for y in [1e-5,1e-7,1e-9,1e-11]:
        r=y**.64
        for layer in [False,True]:
            for x in [y,r/2,1.5*r,-2*r]:
                for gap in [0.,y,.2*r,1.2*r,.02]:
                    val=cost(k,y,r,x,gap,layer)
                    worst[layer]=max(worst[layer],val)
        wrong.append(cost(k,y,r,r/2,0.,True,True))
    print("k %.2f outer %.4f thin %.4f wrong-weight growth %.2f"%
          (k,*worst,wrong[-1]/wrong[0]))
    assert max(worst)<4 and min(worst)>1e-6
    assert wrong[-1]>50*wrong[0]
print("PASS 640 divided derivative integrals, boundary contact and lost weight control")
