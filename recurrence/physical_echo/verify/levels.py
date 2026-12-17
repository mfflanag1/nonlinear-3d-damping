"""Inverse contour vs oriented-height quadrature on actual fixed-L Lane--Emden sections.
The manufactured single Fourier component is used only to test the layer substitution.
"""
import numpy as np
from osc import Model
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

def test(k):
    mod=Model(k,.01)
    a,c=.11,1.43
    mid=mod.Eder(a,c)[0]
    ell=2*a*mid-mod.B(a)
    def omega(E):
        def f(u):
            return 2*u*E-mod.B(u)-ell
        return 2*np.pi/mod.period(brentq(f,0.,.5),brentq(f,.5,3.5),True)[0]
    e=mid+np.linspace(-.032,.032,41)
    o=CubicSpline(e,[omega(x) for x in e])
    act=CubicSpline(e,1/o(e)).antiderivative()
    def inv(x):
        t=mid+(x-act(mid))*o(mid)
        for _ in range(5):
            t-=(act(t)-x)/act(t,1)
        return t
    x0=act(mid)
    h=.017
    th=(np.arange(36)+.37)[None,:]*2*np.pi/36
    z,w=leggauss(120)
    x=x0+h*z[:,None]
    vx,wx=leggauss(18)
    L=2.7
    maxerr=mxarea=0.
    wrong=[]
    for T in (34.,68.,136.):
        eps=.19/T
        d=2*T+L
        def shift(y):
            O=o(inv(y))
            u=(y-x0)/h
            A=.14*np.maximum(0.,1-u*u)**6
            return eps*A*(np.sin(th-L*O)+.83*np.cos(2*(th+T*O)))/O
        def weight(y):
            return (mod.e0-inv(y))**k
        def testfield(y,t):
            return (1+.4*(y-x0)/h)*np.cos(th+t*o(inv(y)))
        # Recover the label from the graph, then use the physical phase point
        # for the amplitude and the intervening heights for the rapid phase.
        label=x
        for _ in range(22):
            label=x-shift(label)
        assert np.max(abs(label+shift(label)-x))<2.e-14
        base,top=weight(x),weight(label)
        midval=.5*(top+base)
        half=.5*(top-base)
        integ=0.
        for u,b in zip(vx,wx):
            fa=midval+u*half
            integ+=b*np.cos(th+d*o(mod.e0-fa**(1/k)))
        def integrate(v):
            return h*w@np.mean(v,axis=1)
        direct=integrate(half*(1+.4*(x-x0)/h)*integ)
        shifted=shift(x)
        mxarea=max(mxarea,np.max(abs(shifted.mean(axis=1)))/eps)
        # Swap the integration order. Integrate the linear amplitude exactly.
        pred=integrate(k*(mod.e0-inv(x))**(k-1)/act(inv(x),1)*shifted*
                 (1+.4*(x+.5*shifted-x0)/h)*np.cos(th+d*o(inv(x))))
        naive=integrate((top-base)*testfield(x,d))
        scale=eps*h*k*(mod.e0-mid)**(k-1)
        maxerr=max(maxerr,abs(direct-pred)/scale)
        wrong.append(abs(direct-naive)/scale)
    print(f"k={k:.2f} layer_error={maxerr:.2e} mean_shift={mxarea:.2e} frozen_height_defect={max(wrong):.2e}")
    assert maxerr<2.e-9 and mxarea<2.e-14 and max(wrong)>1.e-5
for k in (1.5,2.65,3.3):
    test(k)
print("PASS contour inversion against layer integration, preserved action areas and frozen-height control")
