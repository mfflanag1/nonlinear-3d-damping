"""Check the Abel surface cancellation using a sharp finite cutoff.
Differentiate the exact integral values, not the asymptotic coefficients.
"""
from orbits import Star
import mpmath as mp

mp.mp.dps=44
def finite(a,x):
    if x>0:
        return mp.hyp2f1(.5,a+1,a+2,-1/x)/((a+1)*mp.sqrt(x))
    return 2*mp.sqrt(1+x)*(-x)**a*mp.hyp2f1(-a,.5,1.5,(1+x)/x)

def model(a,j,side):
    c=mp.rf(mp.mpf('.5'),j) if side>0 else mp.ff(a,j)
    return (-1)**j*c*mp.beta(a+1 if side>0 else .5,j-a-.5)

for k in ('1.17','1.5','2','2.91','3.42'):
    star=Star(float(k))
    a=mp.mpf(k)+mp.mpf('2.5')
    d=2*star.R/star.M*(a+2)/(a+1)
    shift=(a+mp.mpf('1.5'))/(2*(a+1))
    assert d>shift
    for side in [-1,1]:
        j=9
        x=side*mp.mpf('1e-8')
        def mixed(y):
            return y*finite(a,y)/2+d*finite(a+1,y)
        val=mp.diff(mixed,x,j)*abs(x)**(j-a-mp.mpf('1.5'))
        predict=(d-shift)*model(a+1,j,side)
        if not predict:
            # The interior jet is analytic for integral a.
            assert abs(val)<mp.mpf('1e-14')
            print('k',k,'interior analytic, rescaled derivative',mp.nstr(val,3))
            continue
        ctrl=d*model(a+1,j,side)
        err=abs(val/predict-1)
        wrong=abs(val/ctrl-1)
        assert err<mp.mpf('1e-9') and wrong>mp.mpf('1e-4')
        print('k',k,'side',side,'relative error',mp.nstr(err,3),
              'omitted product shift',mp.nstr(wrong,4))
print('PASS two-sided Abel jet with integer, fractional and log cases')
