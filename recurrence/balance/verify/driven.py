"""Check actual work and both action drifts on a driven, tilted eccentric orbit.
Cartesian integration with a rotating compact time pulse. The integrated
quantities are recovered separately by high-order quadrature in scaled time.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp, cumulative_simpson
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
star=Star(1.7)
E0=-.45
rc,jc=star.circle(E0)
j0=jc*.64
ri,ro=star.turns(E0,rc,j0*j0)
T,ang=star.orbit(E0,j0)
delta=.25
d=.12
def matrix(s,x):
    f=9*s
    a,b=np.cos(f),np.sin(f)
    u=.24+0*a
    M=np.array([[a,b,.18*b],[b,-a,u],[.18*b,u,.15*a]])
    return -np.einsum('ij...,j...->i...',M,x)*(.75*(1-s**2)**3)
init=[ri,0.,0.,0.,.8*j0/ri,.6*j0/ri]
def evolve(drive):
    def rhs(s,z):
        x=z[:3]
        r=np.linalg.norm(x)
        return np.r_[z[3:]/delta,-star.profile(r)[1]*x/(r**3*delta)+drive*matrix(s,x)]
    return solve_ivp(rhs,(-1.,1.),init,method='DOP853',rtol=2.e-13,atol=1.e-14,
                     max_step=.012,dense_output=True).sol
def inputs(sol,s):
    vals=sol(s)
    x,v=vals[:3],vals[3:]
    L=np.cross(x,v,axis=0)
    j=np.linalg.norm(L,axis=0)
    E=.5*np.sum(v*v,axis=0)-star.profile(np.linalg.norm(x,axis=0))[0]
    w=.7+.9*E-.2*j
    C=w*L[2]
    F=matrix(s,x)
    b1=np.sum(v*F,axis=0)
    torque=np.cross(x,F,axis=0)
    b2=np.sum(torque*L,axis=0)/j
    bc=-w*torque[2]-L[2]*(.9*b1-.2*b2)
    return np.stack([E,j,C,b1,b2,bc])
true=evolve(d)
free=evolve(0.)
s,w=leggauss(112)
data=inputs(true,s)
final=inputs(true,np.array([-1.,1.]))
drift=(final[:3,1]-final[:3,0])*[1.,1.,-1.]/d
calc=data[3:]@w
off=inputs(free,s)[3:]@w
print('drift and direct quadrature (E, j, -C) / d')
for x,y,z in zip(drift,calc,off):
    print('%.9f %.9f  free %.9f'%(x,y,z))
assert np.max(abs(calc-drift))<1.e-10 and np.linalg.norm(off-drift)>5.e-3
# Work with the invariant subtraction retained, avoiding phase-ensemble cancellation.
weighted=w@(data[2]*data[3])
rhs=(final[2,0]*(final[0,1]-final[0,0])/d-weighted)/d
grid=np.linspace(-1.,1.,16001)
b1,b2,bc=inputs(true,grid)[3:]
def ordered(b,c):
    prim=cumulative_simpson(b,x=grid,initial=0)
    return cumulative_simpson(c*prim,x=grid,initial=0)[-1]
value=ordered(bc,b1)
wrong=ordered(b1,bc)
print('endpoint work %.10f ordered %.10f transposed %.10f'%(rhs,value,wrong))
assert abs(rhs-value)<2.e-9 and abs(value-wrong)>1.e-4
print('PASS driven orbital work, free substitution and transpose controls fail')
