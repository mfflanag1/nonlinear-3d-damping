"""Compute the pointwise convex conjugate by inverse-level quadrature and,
independently, by shifting the energy. Test its two-scale weak average.
"""
from actions import table,np,roots_legendre,CubicSpline
from scipy.optimize import brentq
def trial(k):
    _,E,om,_,_=table(k)
    J=np.linspace(.02,.12,801)
    O=CubicSpline(E(J),om(J))
    e=E(.067)
    amp=.61
    tau=.63/(amp*abs(O(e,1)))
    p=.67
    h,w=roots_legendre(48)
    eps=.0005
    theta=O(e)*tau/eps+.7
    def law(x):return (-x+amp*eps*np.sin(theta-O(x)*tau/eps))**k
    f=law(e)
    end=law(e-eps*p)
    Y=f+.5*(end-f)*(1+h)
    inv=np.array([brentq(lambda v:law(v)-y,e-2*eps,e+eps,xtol=1.e-15) for y in Y])
    primal=.5*(end-f)*(w@(e-inv))
    dual=.5*(p*eps)*(w@(law(e-eps*p*(1+h)/2)-f))
    err=abs((eps*p*(end-f)-primal)/dual-1)
    wrong=abs((eps*p*(end-f)+primal)/dual-1)
    assert err<1.e-7 and wrong>.5
    # Average at fixed angle over energy using actual rapid phases.
    a,b=E(.038),E(.11)
    x=np.linspace(a,b,24001)
    z=(x-a)/(b-a)
    window=np.sin(np.pi*z)**4
    slope=k*(-x)**(k-1)
    test=.71+.28*z
    target=.5*(window@(slope*test**2))
    def ratio(eps,lock):
        speed=O(x)
        phase=(speed*tau/eps if lock else 0.)
        base=(-x+amp*eps*np.sin(phase-speed*tau/eps))**k
        total=0
        for j,d in zip(h,w):
            X=x-.5*(1+j)*eps*test
            shifted=(-X+amp*eps*np.sin(phase-O(X)*tau/eps))**k
            total+=d/2*(window@(test*(shifted-base)))/eps
        return total/target
    good=ratio(2.e-4,False)
    locked=ratio(2.e-4,True)
    print('k %.2f conjugate %.3g wrong sign %.3g averaged %.7f locked %.7f'%(
          k,err,wrong,good,locked))
    assert abs(good-1)<.002 and abs(locked-1)>.25
for k in [1.12,1.5,2.5,3.3]:trial(k)
print('PASS convex conjugate sign and averaged cost, phase-locked tests do not see the averaged coefficient')
