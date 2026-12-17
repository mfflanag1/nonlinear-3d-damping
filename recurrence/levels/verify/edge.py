"""Edge division near off-shell resonances. Integrate in logarithmic layers
with both a transverse and a stationary edge.
"""
import numpy as np
from scipy.integrate import quad
def integral(U,k,order):
    # log v = -u. Evaluate the transverse coordinate integral on [0,1]
    # after the substitution x=v**(1/order) tan(theta).
    def layer(u):
        v=np.exp(-u)
        hi=np.arctan(v**(-1/order))
        def inner(x):return (1+np.tan(x)**order)**(-2)/np.cos(x)**2
        return np.exp(-(k-2+1/order)*u)*quad(inner,0,hi,epsabs=3e-12)[0]
    return quad(layer,0,U,epsabs=3e-10)[0]
for k in [1.,1.25,1.5,2.1,3.4]:
    a,b,c=(integral(t,k,1) for t in [10,20,40])
    target=quad(lambda u:np.exp(-(k-1)*u)/(1+np.exp(-u)),0,40)[0]
    ratio=(c-b)/max(1.e-12,b-a)
    print('k %.2f transverse %.8g analytic error %.3g late/early %.3g'%(k,c,abs(c-target),ratio))
    assert abs(c-target)<1.e-9
    if k==1.:assert ratio>1.99
    if k==1.25:
        assert ratio<.11
        tangent=integral(40,k,2)/integral(10,k,2)
        print('k %.2f stationary edge growth %.5g'%(k,tangent))
        assert tangent>1000
print('PASS transverse edge integral, k=1 and tangency controls expose nonintegrable variants')
