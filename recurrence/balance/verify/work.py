"""Orbit-level work symmetry on a noncircular Lane--Emden orbit.
Compare ordered quadrature and half a product independently. Rotate the orbit
over all normals, for both stellar radial phases and azimuths. Inputs sample
a time-dependent nonaxisymmetric potential. No VP solution is inferred.
"""
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star

def run(k0,E,ratio,dim=64):
    star=Star(k0)
    rc,jc=star.circle(E)
    j=jc*ratio
    period,angle=star.orbit(E,j)
    peri=star.turns(E,rc,j*j)[0]
    def rhs(t,z):
        pos=z[:2]
        r=np.linalg.norm(pos)
        return np.r_[z[2:],-star.profile(r)[1]*pos/r**3]
    sol=solve_ivp(rhs,[0.,2.8*period],[peri,0.,0.,j/peri],method='DOP853',
                  atol=1.e-13,rtol=1.e-12,dense_output=True)
    step=2*np.pi*np.arange(9)/9
    co,sw=leggauss(5)
    c,a,b=np.meshgrid(co,step,step,indexing='ij')
    c,a,b=[item.reshape(-1,1) for item in (c,a,b)]
    s=np.sqrt(1-c*c)
    # columns e1,e2 in xy, rotated by b in the orbital plane
    m=np.stack([c*np.cos(a),c*np.sin(a),-s],axis=0)
    n=np.stack([-np.sin(a),np.cos(a),np.zeros_like(a)],axis=0)
    a1=m*np.cos(b)+n*np.sin(b)
    a2=-m*np.sin(b)+n*np.cos(b)
    wE,wj,w=.7,-.4,.8
    wt=np.repeat(sw,81)[:,None]/(162*dim)
    phases=np.arange(dim)*period/dim
    times,tw=leggauss(18)
    t=period*(.3+.24*times)
    tw=tw*.24*period
    def inputs(time):
        x,y,vx,vy=sol.sol(phases+time)
        r=a1*x+a2*y
        v=a1*vx+a2*vy
        f=3.1*time/period+.16
        M=np.array([[np.cos(f),np.sin(f),.5], [np.sin(f),-np.cos(f),.7*np.cos(f)],
                    [.5,.7*np.cos(f),.6*np.sin(f)]])
        grad=np.einsum("ij,jak->iak",M,r)
        b1=-np.sum(grad*v,axis=0)
        jorb=np.sum(grad*(-a1*y+a2*x),axis=0)
        jlab=r[0]*grad[1]-r[1]*grad[0]
        bc=c*j*(-wE*b1+wj*jorb)+w*jlab
        bad=c*j*(-wE*b1+wj*jorb)-w*jlab
        return [x.reshape(-1) for x in (b1,bc,bad)]
    B,C,D=map(np.array,zip(*(inputs(time) for time in t)))
    weights=np.broadcast_to(wt,(wt.size,dim)).reshape(-1)
    K=(C*weights)@B.T
    W=(D*weights)@B.T
    def ordered(K):
        return tw@(np.triu(K,1)+.5*np.diag(K.diagonal()))@tw
    symmetric=.5*((tw@C)*weights)@(tw@B)
    err=np.max(abs(K-K.T))/np.max(abs(K))
    asym=abs(ordered(K)-symmetric)/abs(symmetric)
    sign=abs(ordered(W)-symmetric)/abs(symmetric)
    print('k %.3f j/jc %.3f   order %.7e product %.7e  asym %.3e  factor error %.3e  sign control %.5f'%(
            k0,ratio,ordered(K),symmetric,err,asym,sign))
    return err,asym,sign
for k,E,r in [(1.25,-.48,.74),(2.,-.55,.55),(3.1,-.33,.84)]:
    err,asym,sign=run(k,E,r,96)
    assert max(err,asym)<1.e-7 and sign>.03
print('PASS full-plane free triangle, missing half and reversed axial torque rejected')
