"""Direct Fourier test on the velocity line for the time-tested source
v times a one-sided energy power. The compact support is |v|<1.
"""
import numpy as np
def check(k):
    N=2**19
    v=6*(np.arange(N)/N-.5)
    v+=.2*(6/N)
    # X-directed force on the line through the center of the velocity sphere.
    def measure(extra):
        func=v*np.maximum(1-v*v,0)**(k-1+extra)
        r=np.fft.rfft(func)/N
        xi=2*np.pi*np.fft.rfftfreq(N,d=6/N)
        weighted=np.abs(r)**2*(1+xi*xi)**(k-.5)
        return np.array([weighted[2**i:2**(i+1)].sum() for i in (7,9,11,13)])
    e=measure(0.)
    ctrl=measure(.5)
    print("k %.3f edge band ratios"%k,*(round(h,4) for h in e[1:]/e[0]),
          "smoother control final %.4f"%(ctrl[-1]/ctrl[0]))
    assert max(abs(e/e[0]-1))<.08 and ctrl[-1]<ctrl[0]/30
for k in [1.05,1.5,2.,2.5,3.125,3.49]:check(k)
print("PASS cutoff singularity in the time-integrated source and smoother control.")
