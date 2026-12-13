"""Finite convolutions. No infinite-line conclusions are inferred from these tests."""
import numpy as np
from scipy.special import roots_legendre

# Exact discrete convolution of lattice analogues of width 1/(j log(ej)).
# The characteristic function and differentiated measures are evaluated
# independently. Avoid products so small that roundoff dominates.
h=1./2400
size=24
j=np.arange(1,size+1)
L=1+np.log(j)
r=np.floor(1/(h*j*L)).astype(int)
d=(r+.5)*h
def law(der):
    out=np.ones(1)
    for i,a in enumerate(r):
        if i<der:
            kernel=np.zeros(2*a+2)
            kernel[0]=1/(2*d[i]);kernel[-1]=-kernel[0]
        else:
            kernel=np.ones(2*a+1)/(2*a+1)
        out=np.convolve(out,kernel)
    return h*(np.arange(len(out))-(len(out)-1)/2),out

x,b=law(0)
assert abs(sum(b)-1)<2.e-13
ts=np.array([.7,4.3,9.,13.,22.])
p=np.prod(np.sinc(ts[:,None]*d/np.pi)/np.sinc(ts[:,None]*h/(2*np.pi)),axis=1)
base=(np.exp(-1j*np.outer(ts,x))@b).real
assert np.max(abs(base-p))<2.e-13
for order in (1,2,3,4):
    x,u=law(order)
    M=np.prod(1/d[:order])
    tv=np.sum(abs(u))
    assert tv<=M*(1+1.e-12)
    err=np.max(abs(np.exp(-1j*np.outer(ts,x))@u-(2j*np.sin(ts*h/2)/h)**order*p))
    assert err<1.e-9
    m=5
    tail=sum(abs(u[abs(x)>=d[:m].sum()+.09]))
    bound=2*M*np.exp(-.09**2/(2*sum(d[m:]**2)))
    assert 0<tail<bound
    print('j %d variation fraction %.9f tail fraction %.9f'%(order,tv/M,tail/bound))

# Test the continuous derivative envelope by direct Fourier inversion with
# 24 boxes and a meromorphic factor with two close imaginary poles.
# Its Fourier transform is a convolution with the two-sided exponential.
from scipy.integrate import quad
a=.42
def boxes(t):
    return np.sinc(t*d/np.pi).prod()
def spectrum(z):
    return quad(lambda t:boxes(t)*np.cos(z*t),0.,100.,
                epsabs=5.e-13,limit=300)[0]/np.pi
nodes,wts=roots_legendre(320)
sig=nodes*d.sum()
vals=np.array([spectrum(t) for t in sig])
mass=wts@vals*d.sum()
assert abs(mass-1)<2.e-9
for t in (2.,7.,15.,27.):
    direct=wts@(vals*np.cos(t*sig)*a*a/(a*a+sig*sig))*d.sum()
    conv=a/2*quad(lambda u:np.exp(-a*abs(t-u))*boxes(u),
                  -100.,100.,points=[t],limit=400,epsabs=2.e-13,epsrel=1.e-12)[0]
    print('t %2d Fourier %.10f convolution %.10f'%(t,direct,conv))
    assert abs(direct-conv)<2.e-9
print("PASS finite variation, tails, Fourier signs and analytic multiplier.")
