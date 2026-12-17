"""A hidden w moment. Compare the coefficient to direct velocity integration
with both turning points, finite observational radius and nonzero momentum.
All stellar energies here are relative to the surface.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
from scipy.interpolate import RectBivariateSpline

def grid(n,lo,hi):
    x,w=leggauss(n)
    return (x+1)*(hi-lo)/2+lo,w*(hi-lo)/2

def window(x,lo,hi):
    u=(x-lo)/(hi-lo)
    return np.exp(4-1/np.maximum(1e-100,u*(1-u)))

# Remove moments 0 and 2. The odd powers vanish by reflection.
r,rw=grid(44,.48,.96)
w,ww=grid(110,.10,.96)
weights=ww*window(w,.10,.96)
X=np.array([np.ones_like(w),w*w])
c=np.linalg.solve((X*weights)@X.T, X@(weights*w**4))
def hidden(s):
    return window(s,.10,.96)*(s**4-c[0]-c[1]*s*s)
assert np.max(abs(X@(ww*hidden(w))))<1e-13
assert np.min(X@(ww*window(w,.10,.96)*w**4))>.005
print('max initial moment (even half) %.2e  uncorrected %.5f'%(
 np.max(abs(X@(ww*hidden(w)))),np.max(X@(ww*window(w,.10,.96)*w**4))))
B=rw*window(r,.48,.96)
nodes,pw=grid(64,0.,np.pi/2)
def period(E,L):
    f=lambda x: 2*x*x*(E+star.profile(x)[0])-L
    # A point strictly between both roots on this grid
    mid=np.sqrt(2*(1+E))
    assert f(mid)>0
    ri=brentq(f,1.e-7,mid,xtol=5e-15) if L>0 else 0.
    ro=brentq(f,mid,star.R,xtol=5e-15)
    t=ri*ri+(ro*ro-ri*ri)*np.sin(nodes)**2
    P=(2*t*(E+star.profile(np.sqrt(t))[0])-L)/((t-ri*ri)*(ro*ro-t))
    return 2*pw@(P**(-.5))
for k in (1.04,2.,3.28):
    star=Star(k,1.e-7)
    energies=np.linspace(-.97,-.36,84)
    Ls=np.linspace(0.,.00055,6)
    T=RectBivariateSpline(energies,Ls,[[period(E,L) for L in Ls] for E in energies])
    yr=star.profile(r)[0]
    E=.5*w[None,:]**2-yr[:,None]
    assert E.min()>energies[0] and E.max()<energies[-1]
    pred=(16*np.pi/3)*B@((2*E+2)**1.5/T.ev(E,0.))@(ww*hidden(w))
    # Independent outer speed, direction and radius integral for P h.
    ss,sw=grid(400,.20,1.15)
    angle,aw=grid(12,-1.,1.)
    def observed(d,y):
        J2=(y*ss[None,:])**2*(1-angle[:,None]**2)
        L=d*d*J2
        E=ss**2/2-star.profile(d*y)[0]
        a=2*(E[:,None]+yr)-L[:,:,None]/r**2
        u=np.sqrt(np.maximum(a,1.e-30))
        time=(hidden(u)/u)@B
        mask=(np.abs(time)>1.e-16)
        assert np.all((L[mask]<Ls[-1])&
                     ((E>energies[0])&(E<energies[-1]))[None,:].repeat(len(angle),0)[mask])
        return 4*np.pi*aw@(J2*time/T.ev(E[None,:],L))@(sw*ss**2)
    err=[]
    for y in (.4,.88):
        ratios=np.array([observed(d,y)/(pred*y**2) for d in (.018,.009,.0045)])
        ext=(4*ratios[2]-ratios[1])/3
        err.append(abs(ext-1))
        print('k %.2f  y %.2f coefficient %+.6e ratios %.7f %.7f %.7f  limit %.8f'%(
            k,y,pred,*ratios,ext))
        assert abs(ext-1)<.0002 and abs(ext/2-1)>.45
    assert abs(pred)>1.e-9
print('PASS hidden initial moments and central quadratic density, no projection and half factors rejected')
