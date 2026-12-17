"""Angular integration in a genuine eccentric Kepler chart.
Measure dyadic decay at both simple turning points and compare a quartic turn.
The fourth-order turn is a deliberately invalid orbit geometry.
"""
import numpy as np
from scipy.special import roots_legendre
def amplitude(n,degree):
    # theta = E-e sin(E) in the physical clock; integrate in eccentric anomaly E.
    ecc=.25
    # Use a bump isolating an endpoint; cosine weight alone is not smooth at its cutoff.
    def response(a):
        s=1-np.cos(a)
        return np.exp(1-1/(1-(a/1.2)**2))*(1-ecc*np.cos(a))*np.exp(1j*n*s**degree)
    x,w=roots_legendre(32)
    d=1.2/max(15,n//4)
    ang=(np.arange(max(15,n//4))[:,None]+(x+1)/2)*d
    return abs(np.sum(response(ang)@w)*d/2)
ns=2**np.arange(7,14)
for h in (1,2):
    values=np.array([amplitude(n,h) for n in ns])
    slope=-np.polyfit(np.log(ns[-4:]),np.log(values[-4:]),1)[0]
    print('turn',h*2,'slope %.6f gain ratio %.5f'%(slope,values[-1]/values[0]*np.sqrt(ns[-1]/ns[0])))
    assert abs(slope-.5/h)<.006
    if h==2:assert slope<.3
# Verify fractional gain from both signs of velocity in the current observation.
# A jump at the two endpoints costs a logarithm already at order 1/2.
def norm(p,wrong):
    count=2**p
    points=np.linspace(-2,2,count,endpoint=False)+2/count
    mask=abs(points)<1
    a=np.arccos(points[mask])
    fx=np.zeros(count)
    theta=a-.25*np.sin(a)
    fx[mask]=np.cos(3*theta) if wrong else np.sin(3*theta)
    ft=np.fft.fft(fx)/count
    return np.sqrt((abs(ft)**2)@((1+np.fft.fftfreq(count,1/count)**2)**.64))
for wrong in (False,True):
    ratio=norm(19,wrong)/norm(12,wrong)
    print('frequency resolution ratio %.6g wrong sign %d'%(ratio,wrong))
    assert (ratio>1.5 if wrong else abs(ratio-1)<.01)
print('PASS quadratic-turn gain and continuity across turns, quartic and unsigned controls fail')
