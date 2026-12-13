"""Endpoint transfer by testing a half derivative against actual chord integrals."""
import numpy as np
from scipy.special import roots_legendre

# normalized N=3 Lane--Emden. Series solution on 0 <= s <= .46.
def star(order):
    y=np.zeros(order+1)
    y[0]=1.
    for i in range(1,order+1):
        y[i]=-3*np.convolve(np.convolve(y[:i],y[:i]),y[:i])[i-1]/(2*i*(2*i+1))
    return -2*y[1:]

C=star(34)
def Q(a,b,s):
    # Complete homogeneous polynomials by recurrence in the three roots
    p=a+b+s; q=a*b+s*(a+b); r=a*b*s
    f,g,h=0.,0.,1.
    acc=C[0]
    for c in C[1:]:
        f,g,h=g,h,p*h-q*g+r*f
        acc=acc+c*h
    return acc

x0=.065
y0=.44
ang=(np.arange(48)+.5)*np.pi/48
def T(x,y):
    x=np.asarray(x)[...,None];y=np.asarray(y)[...,None]
    s=x+(y-x)*np.sin(ang/2)**2
    return np.pi*np.mean(Q(x,y,s)**(-.5),axis=-1)
T0=T(x0,y0)
def deriv(x,y):
    return np.imag(T(x+1.e-16j,y))/1.e-16
slope=-deriv(x0,y0)/deriv(y0,x0)
k0=1/np.sqrt((y0-x0)*Q(x0,y0,x0))
def chord(x):
    y=y0+slope*(x-x0)
    for _ in range(4):
        y=y-(T(x,y)-T0)/deriv(y,x)
    assert np.max(abs(T(x,y)-T0))<2.e-14
    return y
# The n=1, m=0 period level. Compute the physical phase independently
# from the cosine interpolant of the outgoing time derivative.
def data(x,y,order=512):
    from scipy.fft import dct
    a=x[:,None]; b=y[:,None]
    theta=(np.arange(order)+.5)*np.pi/order
    s=a+(b-a)*np.sin(theta/2)**2
    z=Q(a,b,s)**(-.5)
    coeff=dct(z,type=2,axis=1)/order
    p=np.arange(1,27)
    tau=.5*(coeff[:,0:1]*theta/2+(coeff[:,1:27]/p)@np.sin(p[:,None]*theta))
    return s,z*np.cos(2*np.pi*tau/T0)*np.pi/order

def pairing(order):
    h=.055
    g,w=roots_legendre(order)
    t=(1+g)*np.sqrt(h)/2
    t0=np.r_[0.,t]
    x=x0+t0*t0
    y=chord(x)
    s,K=data(x,y)
    # d_+=h_+'/pi. Subtract the value at zero, then include the tail.
    # smooth taper equal to 1 through h/3 and 0 from 2h/3
    z=np.clip(3*t0**2/h-1,0,1)
    def flat(r):return np.exp(-1/np.maximum(r,1.e-15))
    cut=flat(1-z)/(flat(z)+flat(1-z))
    out=[]
    for eps in (.004,.001,.00025,.0000625):
        row=[]
        for at in (x0,y0):
            J=cut*np.sum(K*np.exp(-((s-at)/eps)**2),axis=1)
            val=(J[0]/np.sqrt(h)-(w@((J[1:]-J[0])/t**2))*np.sqrt(h)/2)/(np.pi*k0)
            row.append(val)
        out.append(row)
    return np.array(out)

target=np.array([1.,-np.sqrt(abs(slope)*Q(x0,y0,x0)/Q(x0,y0,y0))])
print('period %.9f slope %.9f target %.9f %.9f'%(T0,slope,*target))
a=pairing(160); b=pairing(260)
for u in b:print('corner pair % .9f % .9f'%tuple(u))
print('refinement %.3g max discrepancy %.3g'%(np.max(abs(a-b)),np.max(abs(b[-1]-target))))
assert np.max(abs(a-b))<2.e-5
assert np.max(abs(b[-1]-target))<.002
assert np.max(abs(b[-1]-target))<.15*np.max(abs(b[0]-target))
print("PASS independent two-endpoint mass and reflection sign test.")
