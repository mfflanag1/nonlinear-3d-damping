"""Outer mask for a unit-mass concentrating error and a high, one-sided train.
The wrong orientation and an absolute-value projection are controls.
"""
import numpy as np
N=2**17
x=2*np.pi*(np.arange(N)-N//2)/N
z=np.exp(-1j*x)
for l in (5,7,9,11):
    h=2.**(-l)
    L=-1.8*np.log(h)
    M=np.exp(-L*h/(1-(1-h)*z))
    E=(np.abs(x)<h).astype(float)
    E/=np.mean(E)
    k=round(.5/h)
    P=z**k/(h*(1-.99*z))
    fixed=1+.3*np.cos(x)
    center=np.mean(M*fixed)
    two=np.mean(E*M)
    late=abs(np.mean(M*P))
    reverse=abs(np.mean(M.conj()*P))
    bad=abs(np.mean(np.abs(M)*P))
    print(f"width={h:.6f} fixed={center.real:.6f} spike={abs(two):.5g} late={late:.3g}"
          f" reverse={reverse:.5f} real_mask={bad:.5f}")
    assert abs(np.mean(M)-np.exp(-L*h))<1.e-10 and late<2.e-8
    assert abs(np.mean(E+P)-1.)<2.e-8
assert center.real>.97 and abs(two)<.003 and reverse>.1 and bad>.05
print("PASS concentrated unit mass, one-sided annihilation and two wrong masks")
