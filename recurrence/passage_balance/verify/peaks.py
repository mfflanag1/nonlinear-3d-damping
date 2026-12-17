"""Time concentration, ordering and fourth powers for actual sampled waveforms."""
import numpy as np
from scipy.fft import rfft, rfftfreq
# Hold d fixed while increasing the duration of an individual block.
d=1/24
step=d/16
def statistics(H,packet):
    t=np.arange(int(H/step))*step
    s=t/H
    # Scaled frequency omega=2 pi. Two legs use an odd packet.
    if packet:
        tau=((t%1)-.5)/d
        y=np.exp(-.5*(tau/.63)**2)*tau
    else:
        y=np.sin(np.pi*s)**4*np.cos((t+t*s/2)/d)
    y/=np.sqrt(np.mean(y*y))
    force=y*d**3
    # The spatial profile is a unit vector of X on [d,2d].
    M=48*len(t)
    xi=rfftfreq(M,step)*2*np.pi
    X=abs(rfft(force,M)*step)
    delta=xi[1]
    assert abs(delta*(X[0]**2+X[-1]**2+2*np.sum(X[1:-1]**2))/(2*np.pi*H*d**6)-1)<2.e-10
    band=(xi*d>.2)&(xi*d<4.)
    aligned=band & (abs(xi-2*np.pi*np.rint(xi/(2*np.pi)))<=1./H)
    detuned=band & (abs(xi-5.731*np.rint(xi/5.731))<=1./H)
    den=H*d**6
    return [delta*np.sum(X[keep]**2)/(np.pi*den) for keep in (band,aligned,detuned)]+[
        delta*np.sum(X[band]**4)/(H**3*d**13),np.mean((abs(y)>2)*y**2)]
for pulses in (False,True):
    rows=np.array([statistics(H,pulses) for H in (8,16,32,64,128)])
    print("pulses",pulses,"columns = band, aligned, detuned, fourth statistic, peak share")
    print(np.round(rows,5))
    assert (rows[:,0]>.75).all()
    if pulses:
        # 1/H half width captures part of a line. Compare to its sinc-squared mass.
        edge=np.linspace(-1.,1.,2049)
        fraction=np.trapezoid(np.sinc(edge/(2*np.pi))**2,edge)/(2*np.pi)
        assert np.max(abs(rows[:,1]/rows[:,0]-fraction))<.02 and rows[-1,2]<.02
        assert rows[-1,3]/rows[0,3]>.96 and rows[-1,4]>.8
    else:
        assert rows[-1,3]/rows[0,3]<.1 and rows[-1,1]<.03
# Moving spacings. A single fixed trial frequency cannot follow the sweep.
ratios=[]
for period in np.linspace(.92,1.08,13):
    T=110*period
    t=(np.arange(110*128)+.5)*T/(110*128)
    tau=((t/period)%1-.5)*period/d
    y=np.exp(-tau*tau/.8)*tau
    def energy(w):
        values=np.exp(-1j*w*np.arange(1,10)[:,None]*t)@y
        return np.sum(abs(values)**2)
    ratios.append(energy(2*np.pi)/energy(2*np.pi/period))
assert np.median(ratios)<.01 and abs(max(ratios)-1.)<1.e-8
print("median fixed-clock share %.6f"%np.median(ratios))
print('PASS diffuse versus pulsed force, fourth integral and detuned clocks')
