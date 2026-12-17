"""Imaginary radius test for a polytrope. The resonance test uses a model pole,
not a numerical approximation to the full stellar potential."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
for k in (1.1,1.5,2.,2.5,3.3):
    n=k+1.5
    Y,V=solve_ivp(lambda s,y:[y[1],y[0]**n-2*y[1]/s],
                    [1.e-6,.5],[1.+1.e-12/6,1.e-6/3],method='DOP853',
                    rtol=1.e-12,atol=1.e-14).y[:,-1]
    # use log Y as the independent variable to avoid a numerical blowup
    def rhs(u,x):
        s,W=x
        z=np.exp(-(n-1)*u/2)
        return [z/W,1/W-(n+1)*W/2-2*z/s]
    run=solve_ivp(rhs,[np.log(Y),30.],[.5,V*Y**(-(n+1)/2)],
                  method='DOP853',rtol=1.e-12,atol=1.e-14,t_eval=[16.,30.])
    assert run.success
    s,W=run.y[:,-1]
    limit=np.sqrt(2/(n+1))
    alt=np.sqrt(2/n)
    print('k %.2f imaginary radius %.6f speed error %.3g wrong power %.3g'%(
          k,s,abs(W-limit),abs(W-alt)))
    assert 1<s<8 and s-run.y[0,0]<1.e-4 and abs(W-limit)<1.e-8 and abs(W-alt)>.03

# Sample the genuine line integrals for a model simple pole U = 1/(1+r^2)
# and a polynomial b with b(i)=b'(i)=b'''(i)=0, b''(i)=-8i.
# No derivatives of U beyond its gradient are used in the quadrature.
x,w=roots_legendre(100)
def line(q,T):
    C=np.sqrt(1+q*q)
    h=np.sqrt(C*C-T)
    z=1j*h
    y=np.array([q,z])
    N=np.array([0,1])
    f=T**2+T**3
    first=2*T+3*T*T
    second=2+6*T
    d1=first*2*z
    d2=second*(2*z)**2+2*first
    d3=6*(2*z)**3+12*z*second
    B2=y*d2+2*N*d1
    B3=y*d3+3*N*d2
    a2=-2*z/T**2*(-f-6*(T-1)*first)
    H=np.log(C*(C+h)/T)
    delta=C*np.exp(-H*(1+x)/2)
    delta_end=T/(C+h)
    u=C-delta
    grad=-2*np.vstack([np.full_like(u,q),1j*u])/(delta*(C+u))**2
    du=1j*w*delta*H/2
    I0=grad@du
    I1=grad@(du*1j*(delta-delta_end))
    return np.imag(a2-3*B2@I0-B3@I1),np.imag(a2-3*B2@I0)
def slope(q):
    # Fit a log slope allowing a constant, T log T and T errors.
    T=np.geomspace(.0003,.000001,30)
    M=np.array([np.ones_like(T),np.log(T),T*np.log(T),T]).T
    return np.linalg.lstsq(M,np.array([line(q,t) for t in T]),rcond=None)[0][1]
for q in [0.,.45,.9,1.6]:
    c,control=slope(q)
    target=24*q*q/np.sqrt(1+q*q)
    print('simple pole line %.2f log slope %.6f predicted %.6f omit I1 %.6f'%(
        q,c,target,control))
    assert abs(c-target)<.0002
    if q:assert abs(control-target)>1
print('PASS imaginary blowup scaling and transverse logarithm, radial-only and one-integral tests miss the coefficient')
