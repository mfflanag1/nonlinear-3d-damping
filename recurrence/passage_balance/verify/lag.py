"""Long-lag cancellations on star slices and a smooth measure preserving refocusing.
Resolve every narrow overlap separately to avoid aliasing a fixed time grid.
Use true angular frequencies from a Lane-Emden potential.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.interpolate import CubicSpline
from orbits import Orbit
def bumps(u):
    return np.maximum(1-u*u,0.)**5
def test(k,d,lag,n):
    st=Orbit(k)
    ell=1.45*d*d
    E=st.u0+np.linspace(.36,.64,161)
    freqs=np.array([st.freq(e,ell) for e in E])
    assert np.all(np.diff(freqs)<0)
    inv=CubicSpline(freqs[::-1],E[::-1])
    a,b=freqs[-1],freqs[0]
    z,w=roots_legendre(n)
    xg,wg=roots_legendre(n+3)
    s=z[:,None,None]
    # Pull back (theta, theta+lag*x) to small arcs around zero.
    m=np.arange(int(a*lag/(2*np.pi))-1,int(b*lag/(2*np.pi))+3)
    u=xg[None,:,None]
    x=(d*(u-s)+2*np.pi*m[None,None,:])/lag
    weight=w[:,None,None]*wg[None,:,None]
    # A nonconstant, asymmetric weight, vanishing at both endpoints.
    def chart(x):
        e=inv(x)-st.u0
        return (1.+e)*np.maximum((x-a)*(b-x)/(b-a)**2,0)*(-inv(x,1))/np.maximum(x,.01)
    W=weight*chart(x)*bumps(s)*bumps(u)/lag
    signed=np.sum(W*s*u)
    unsigned=np.sum(W*abs(s*u))
    # Identity or reversed velocity gives a large correlation, even with
    # exact conservation of energy and preservation of angular measure.
    xx=(a+b+(b-a)*z)/2
    locked=np.dot(w,(z*bumps(z))**2)*(b-a)/2*np.dot(w,chart(xx))/d
    return signed,unsigned,locked

for k in (1.12,1.8,3.2):
    for lag in (57.,239.,997.):
        signed,even,control=test(k,.052,lag,36)
        refined=test(k,.052,lag,52)[0]
        print(f"k {k:.2f} lag {lag:4.0f} signed {signed:.3e} unsigned {even:.3e} refocused {control:.4e}")
        assert abs(signed-refined)<2.e-10
        assert abs(signed)<.002*even and control>10*even>0
print("PASS directed stellar returns, unsigned and refocused controls")
