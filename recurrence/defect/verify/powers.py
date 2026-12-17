"""Exponents of the small-defect argument and an explicit division test."""
import numpy as np
from fractions import Fraction as F
def ledger(b):
    gamma=(b-1)/3
    return dict(
        work=F(1,3)+2*gamma-2,
        jump=gamma-1+F(2,3)*F(3,10),
        circle=2*gamma-F(3,2),
        diameter=(b-2)/3-F(45,100),
        exterior=2*gamma-1,
        slice=F(45,100)-F(1,10)-F(5,2)*F(101,1000)/F(4,5))
for b in (F(35001,10000),F(18,5),F(7,2),F(17,5)):
    r=ledger(b)
    print('b=%.5f '%b+' '.join('%s=%.8f'%(x,r[x]) for x in r))
    if b>F(7,2):
        assert min(r.values())>0
    else:
        assert r['work']<=0
# An angular Fourier packet at several transverse widths. The function
# is nonzero almost exclusively in the region cut out of the pairing.
t=np.linspace(-10.,10.,8193)
for width in (.08,.28,.8):
    f=lambda u:np.exp(-.5*(u/width)**2)
    df=lambda u:-u*f(u)/width**2
    full=np.trapezoid(f(t)**2,t)
    off=np.trapezoid(f(t)**2*(abs(t)>2),t)
    moved=np.trapezoid(f(t+5)**2*(abs(t)<2),t)
    diff=np.trapezoid((f(t)-f(t+5))**2*(abs(t)<2),t)
    paid=25*np.trapezoid(df(t)**2,t)
    assert full<=3*off+2*diff+1.e-9 and moved<=off+1.e-9 and diff<=paid
    print('width %.2f  divided/full %.4e  moved %.4e  difference/full %.7f'%(
        width,off/full,moved,diff/full))
    assert off<.01*full
print('PASS power margins, equality loses work absorption, omitted central strip fails')
