"""A radial canonical dilation preserves every angular momentum histogram.
Compute rearrangement cost directly in phase space and compare with the
field and virial identity from radial quadratures."""
import numpy as np
from scipy.special import beta
from star import Star,gauss
def calc(k):
    g=Star(k)
    x,w=gauss(400)
    r=(1+x)*.5
    # independent kinetic integral through isotropic pressure
    K=3*np.pi*np.dot(w,g.rho(r)*r*r*(-1-g.U(r))/(g.n+1))
    assert abs(K-1.5/(5-g.n))<4e-8*K
    a=g.rc**3/(4*np.pi*g.mc)*(g.mc/g.rc)**g.n/(4*np.pi*np.sqrt(2)*beta(1.5,k+1))
    for scale in [.885,1.029,1.115]:
        R=max(1.,scale)
        rr=r*R
        field=R/4*np.dot(w,((g.mass(rr/scale)-g.mass(rr))/rr)**2)
        # Pull back integration in energy to the original compact support.
        # Velocity quadrature is raw, with no use of the pressure formula.
        y,q=gauss(320)
        v=(y[None,:]+1)*np.sqrt((-1-g.U(r))[:,None]/2)
        eu=g.U(r)[:,None]+v*v/2
        de=(g.U(r*scale)-g.U(r))[:,None]+(1/scale**2-1)*v*v/2
        f=a*np.maximum(-1-eu,0)**k
        jac=8*np.pi**2*(w*r**2*np.sqrt((-1-g.U(r))/2))[:,None]*q[None,:]*v*v
        I=np.sum(jac*f*de)
        defect=K*(1/scale-1)**2
        err=abs(I-field-defect)/defect
        wrong=abs(I+field-defect)/defect
        print("k %.3f dilation %.3f I %.8g field/I %.7f relerr %.2e reversed %.3f"%
              (k,scale,I,field/I,err,wrong))
        assert abs(np.sum(jac*f)-1)<2e-7
        assert 0<field<I and err<2e-6 and wrong>.1
for k in [1.06,1.5,2.55,3.28]:
    calc(k)
print("PASS phase-volume cost, energy sign, coercivity samples and reversed sign control.")

