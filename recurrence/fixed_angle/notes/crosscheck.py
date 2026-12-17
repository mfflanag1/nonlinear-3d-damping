"""Author cross-check of the two polynomial population files.
Uses real longitudes and SciPy latitude recurrences. No imported project code.
Not an interval proof. Run from the root of the review packet.
"""
from pathlib import Path
import json
from math import factorial
import numpy as np
from scipy.special import lpmv,eval_legendre,roots_legendre
from numpy.polynomial.chebyshev import chebvander,chebder

p=Path('verify')
omega=np.sqrt(31/32)/20
T=np.pi/4
z,w=roots_legendre(58)
phi=2*np.pi*np.arange(117)/117
t,v=roots_legendre(48)
def unpack(folder):
    s=json.loads((p/folder/'population.json').read_text())
    y=np.array([r[2] for r in s["modes"]],float)
    return np.array([r[:2] for r in s['modes']]).T,y[...,0]+1j*y[...,1]
indices,a=unpack('data')
idx,b=unpack('second')
assert np.array_equal(indices,idx)
l,m=map(lambda x:x.astype(int),idx)
norm=np.array([np.sqrt((2*int(i)+1)*factorial(int(i-j))/factorial(int(i+j))) for i,j in zip(l,m)])
A=norm*lpmv(m,l,z[:,None])
Az=((l+1)*z[:,None]*A-norm*(l+1-m)*lpmv(m,l+1,z[:,None]))/(1-z[:,None]**2)
dipole=(l==1)&(m==0)
assert np.max(abs(Az[:,dipole]-np.sqrt(3)))<5.e-11
# Independent recurrence from the preceding degree.
lower=(norm*(l+m)*lpmv(m,l-1,z[:,None])-l*z[:,None]*A)/(1-z[:,None]**2)
assert np.max(abs(lower-Az))<2.e-9
Y=np.exp(1j*phi[:,None]*m[None,:])*(1+(m!=0))
dphi=Y*(1j*m)
def vec(B,C):return (B[:,None,:]*C[None,:,:]).reshape(len(z)*len(phi),len(l))
M,Mp,Mz=vec(A,Y),vec(A,dphi),vec(Az,Y)
# Build both radial rows afresh, including the ratio of angular momenta.
x=np.array([1.,2.])
lo=np.minimum.outer(x,x)
hi=np.maximum.outer(x,x)
S=-(eval_legendre(l,0.)**2/(2*l+1)/omega)[:,None,None]
S=S*(lo/hi)**l[:,None,None]/hi
S=S*np.array([1.,8.])[None,None,:]/(x*x)[None,:,None]
assert np.max(abs(S[l%2==1]))<1.e-27
def norm2(y):
    y=y.reshape(len(z),len(phi),len(t),2)
    return np.einsum('z,t,zpti->i',w/2,v/2,y*y)/len(phi)
def residual(a,deriv=True):
    dc=chebder(a,axis=-1)*2/T
    h=np.einsum('lik,lkt->lit',S,a)
    q=chebvander(t,23)
    def calc(B,c):
        return (B@((c@q[:,:c.shape[-1]].T).transpose(0,2,1).reshape(len(l),-1))).real
    u=calc(M,dc) if deriv else 0.
    first=calc(Mp,a)*calc(Mz,h)
    second=calc(Mz,a)*calc(Mp,h)
    good=np.sqrt(norm2(u+first-second))
    print('rms',good)
    if deriv:
        wrong=np.sqrt(norm2(u-first+second))
        half=np.sqrt(norm2(u+.5*(first-second)))
        print('opposite sign',wrong,'half field',half)
        assert min(wrong)>.01 and min(half)>.003 and max(good)<5.e-13
    return good
np.set_printoptions(precision=5)
residual(a)
residual(b)
d=residual(a-b,False)
assert abs(d[0]/1.95699e-7-1)<1.e-4 and abs(d[1]/1.27220e-12-1)<1.e-4
# Integrate the terminal population against its reflected copy by direct evaluation.
back=vec(A,np.exp(1j*(2*np.pi/3-phi[:,None])*m[None,:])*(1+(m!=0)))
def terminal(y):return ((M-back)@y[:,0,:].sum(axis=1)).real.reshape(len(z),-1)
def inner(f,g):return np.sum(w[:,None]*f*g)/(2*len(phi))
f,g=terminal(a),terminal(a-b)
theta=inner(f,g)/inner(g,g)
miss=np.sqrt(inner(f-theta*g,f-theta*g))
print(f'minimizer {theta:.10f} minimum {miss:.10e}')
assert abs(theta-.00434468144)<1.e-8 and abs(miss-.000132627598843)<1.e-14
print('PASS direct sphere grid and rejected sign/scale controls')
