"""Slice of the long-delay echo kernel with the actual moving
indicator. Evaluate at fixed source r,w by elliptic anomaly. Test
absolute integrated response and a velocity-independent-frequency control.
"""
import numpy as np
from scipy.integrate import trapezoid
r0,w0=1.17,.046
R=1.22
u=(np.arange(3000)+.5)/3000
ell=1.005+.305*u
weights=(u*(1-u))**2
weights/=weights.sum()
axis=1/(2/r0-w0*w0-ell/(r0*r0))
om=axis**(-1.5)
ecc=np.sqrt(1-ell/axis)
E=np.arctan2(r0*w0/np.sqrt(axis),1-r0/axis)
theta=E-ecc*np.sin(E)
# Direct geometric angular length up to the moving boundary.
cap=np.arccos(np.clip((1-R/axis)/ecc,-1,1))
p=cap-ecc*np.sin(cap)
def measure(t,f):
    tgrid=np.linspace(0,t,int(8*t)+1)
    rows=[]
    for chunk in np.array_split(tgrid,len(tgrid)//80+1):
        s=chunk[:,None]
        phase=(theta+(t-s)*f+np.pi)%(2*np.pi)-np.pi
        active=(np.abs(phase)<=p)
        rows.extend(abs((active*np.exp(1j*(theta-s*f)))@weights))
    return trapezoid((1+tgrid)*np.array(rows),tgrid)
data=[]
for t in (128,256,512):
    moving=measure(t,om)
    flat=measure(t,np.full_like(om,om[1500]))
    print("delay %d moving %.4f control %.4f normalized %.5f %.5f"%
          (t,moving,flat,moving/t**2,flat/t**2))
    data.append((moving/t**2,flat/t**2))
assert data[2][0]<.42*data[0][0]
assert .92<data[2][1]/data[0][1]<1.08
# Check that the Fejer approximation acts on allowed angles,
# including an empty interval, full interval and a thin chord.
for N in (24,120):
    a=(np.arange(10000)+.5)*np.pi/10000
    error=[]
    for pc in (0.,.013,.3,1.6,np.pi):
        k=np.arange(1,N+1)
        coeff=np.sin(k*pc)/(np.pi*k)*(1-k/(N+1))
        fejer=pc/np.pi+2*(coeff@np.cos(np.outer(k,a)))
        error.append(abs(fejer-(a<pc)).mean())
    print("degree",N,"max L1 error %.6f"%max(error))
    if N==24:q=max(error)
    else:assert max(error)<q*.4
print("PASS moving indicator and frozen-frequency control.")
