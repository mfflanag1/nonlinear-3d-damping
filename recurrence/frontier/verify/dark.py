"""A test potential dark at a real stellar minimum and visible off the point.
No claim that the test lies in the isotropic response kernel.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import cumulative_simpson
from numpy.polynomial.legendre import leggauss
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star

star=Star(2.)
c0,jc=star.circle(0.)
p,m=6,-1
def direct(E,j):
    t,d=star.orbit(E,j)
    return (p*2*np.pi+m*d)/t
jstar=minimize_scalar(lambda j:direct(0.,j),bounds=(.57*jc,.69*jc),method='bounded',
                      options=dict(xatol=3.e-8)).x
ref=direct(0.,jstar)
assert .63<jstar/jc<.64
print('k=2   j/jc %.7f  digitized minimum %.9f'%(jstar/jc,ref))

def orbit(E,j,points=512):
    # Direct simple-turn quadrature, with analytically evaluated endpoint limits.
    c=star.circle(E)[0]
    a,b=star.turns(E,c,j*j)
    theta=np.linspace(0,np.pi,points+1)
    r=(a+b)/2+(b-a)/2*np.cos(theta)
    y,M=star.profile(r)
    v2=2*(E+y)-(j/r)**2
    dt=np.empty_like(r)
    dt[1:-1]=.5*(b-a)*np.sin(theta[1:-1])/np.sqrt(v2[1:-1])
    dt[[0,-1]]=np.sqrt((b-a)/np.abs((2*(j**2/r-M)/r**2)[[0,-1]]))
    t=cumulative_simpson(dt,x=theta,initial=0.)
    phi=cumulative_simpson(j*dt/r**2,x=theta,initial=0.)
    freq=(p*np.pi+m*phi[-1])/t[-1]
    ratio=r/c0
    profiles=np.array([ratio*np.exp(-z*ratio**2) for z in [.4,2.5]])
    def projection(d):
        arg=m*(phi-d*t/t[-1])-p*np.pi*t/t[-1]
        return cumulative_simpson(np.cos(arg)*dt*profiles,x=theta,axis=1)[:,-1]/t[-1]
    return freq,projection(phi[-1]),projection(0.)
freq,base,wrong=orbit(0.,jstar)
selector=base[::-1]*np.array([1.,-1.])/np.linalg.norm(base)
print('frequency error %.2e corrected trace %.2e raw %.6e'%
      (abs(freq-ref),abs(selector@base),abs(selector@wrong)))
assert abs(freq-ref)<2.e-8 and abs(selector@wrong)>1.e-6
assert abs(orbit(0.,jstar,256)[1]@selector)<1.e-7

q,w=leggauss(28)
def solve(e):
    def gap(j):
        return orbit(0.,j)[0]-freq-e
    ja=brentq(gap,.565*jc,jstar,xtol=3.e-9)
    jb=brentq(gap,jstar,.70*jc,xtol=3.e-9)
    b=.5*(jb+ja+(jb-ja)*q)
    E=np.array([brentq(lambda z:orbit(z,j)[0]-freq-e,-e,0.,xtol=1.e-12) for j in b])
    raw=np.array([orbit(z,j)[1] for z,j in zip(E,b)])
    v=raw@selector
    measure=(-E)*w*(jb-ja)
    dark=np.sqrt((measure@v**2)/sum(measure))
    bright=np.sqrt(measure@raw[:,0]**2/sum(measure))
    freeze=np.max(abs(v))
    assert np.all(E<0) and v[0]*v[-1]<0
    return dark,bright,freeze
entries=[]
for level in [3.e-5,1.5e-5,7.5e-6,3.75e-6]:
    data=solve(level)
    print('inward %.3e weighted rms %.6e nonzero control %.6e sup %.6e'%(level,*data))
    entries.append(data)
powers=np.log2(np.array(entries[-2])/entries[-1])
print('one step exponents %.5f %.5f %.5f'%tuple(powers))
assert abs(powers[0]-.5)<.06 and abs(powers[1])<.08
assert abs(powers[2]-.5)<.12 and min(np.array(entries)[:,2])>1.e-6
print('PASS nonzero displaced trace, point substitution and raw azimuth rejected')
