"""Check orientation coefficients by integrating actual harmonic polynomials."""
from scipy.special import eval_legendre, roots_legendre
import numpy as np
from math import comb,pi
def check(ok,x):
    if not ok:raise ArithmeticError(x)
def mean(A):return np.mean(A,axis=(0,1))
# First test conditional tensor identities, with no analytic formulas for
# the orientation averages. Use an oblique zonal harmonic for the test.
n=96
b=2*pi*np.arange(n)[:,None]/n
a=2*pi*np.arange(n)[None,:]/n
D=0.39
B=np.sqrt(1-D*D)
err=[]
for ell in [2,4,6,10,18,26]:
    f=eval_legendre(ell,D*np.cos(b)+B*np.sin(b)*np.cos(a))
    d=B*ell*(eval_legendre(ell-1,D)-D*eval_legendre(ell,D))/(1-D*D)
    def c(m):return comb(ell+m,(ell+m)//2)*comb(ell-m,(ell-m)//2)/4**ell
    for m in range(0,ell+1,2):
        w=f*np.exp(1j*m*b)
        e=max(abs(mean(w)/c(m)-eval_legendre(ell,D)),
              abs(mean(w*np.cos(a))/c(m)-1j*m*d/(ell*(ell+1))),
              abs(mean(w*np.sin(a))/c(m)))
        err.append(e)
print('orientation error',max(err))
check(max(err)<1e-12,err)
# Differentiate the projected average of a phase-space observable along
# stellar trajectories by signed changes of the initial angular momentum.
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'verify'))
from star import Star
from scipy.optimize import brentq
g=Star(1.5)
a=2*pi*np.arange(36)[None,:]/36
b=2*pi*np.arange(36)[:,None]/36
v,weight=roots_legendre(92)
e=.49
jc=g.jc(e)[1]
ell=6
def evaluate(j):
    T=g.orbit(e,abs(j))[0]
    r=np.sqrt(g.roots(e,abs(j))[1])
    # Get precession from the endpoint of an independent trajectory.
    P=g.traj(np.array([r,0.,0.,0.,j/r,0.]),T,False,True)
    last=P(T)
    eps=np.arctan2(-last[1],-last[0])
    y=P(T*(v+1)/2)
    xx=y[0][:,None]+0*a
    yy=y[1][:,None]
    rho=xx**2+yy**2
    # xyz direction of a fixed axis in each apocenter frame
    q=((D*xx+B*yy*np.cos(a))**6+.15*(D*y[3][:,None]+B*y[4][:,None]*np.cos(a))**6)*np.exp(-2*rho)
    Y=eval_legendre(ell,D*np.cos(b)+B*np.sin(b)*np.cos(a))
    vals=[]
    for m in [2,4,6]:
        Ym=np.mean(Y*np.exp(1j*m*b),axis=0)
        vals.append((weight*np.exp(-1j*m*eps*(v+1)/2))@(q@Ym)/2/a.size/(1j*c(m)*m))
    return np.array(vals)
errors=[]
for step in [.01,.005,.0025]:
    j=jc*step
    L=(evaluate(j)-evaluate(-j))/(2*j)
    errors.append(np.max(abs(L/L[0]-1)))
    print('relative j, normalized derivatives and relative spread',step,L.real,errors[-1])
check(errors[-1]<.002 and errors[-1]<.16*errors[0],errors)
print('PASS equatorial averages and first-variation proportionality on the Lane-Emden flow')
