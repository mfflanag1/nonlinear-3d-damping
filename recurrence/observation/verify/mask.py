"""Test an analytic mask with a shrinking spike stronger than the target.
Unlike an indicator mask use a rational analytic extension with at least
the desired attenuation in the inner half of the boundary arc.
"""
import numpy as np
M=2**19
x=2*np.pi*(np.arange(M)-M//2)/M
z=np.exp(-1j*x)
H=1+.25*np.cos(x)
for inv in (4,8,16,24):
    eps=1./inv
    h=eps**3
    L=2/eps
    mask=np.exp(-L*h/(1-(1-h)*z))
    pulse=(abs(x)<.45*h).astype(float)
    # The identity is divided by the target eps*S^2. The unwanted
    # concentrated term after division has L1 norm eps^-2.
    pulse*=eps**(-2)/pulse.mean()
    late=z**int(inv)*inv/(1-.97*z)
    signal=np.mean(mask*H)
    residual=abs(np.mean(mask*pulse))
    one=abs(np.mean(mask*late))
    reverse=abs(np.mean(mask.conj()*late))
    print(f"eps=1/{inv} retained={signal.real:.6f} spike={residual:.3g} "
          f"late<1e-8={one<1.e-8} reverse={reverse:.4f}")
    assert abs(np.mean(mask)-np.exp(-L*h))<1.e-9
    assert np.max(abs(mask[abs(x)<.45*h])) < np.exp(-inv) and one<1.e-8
    assert residual<eps**(-2)*np.exp(-inv)
assert abs(signal-1)<.008 and reverse>.04 and np.mean(pulse)>500
print("PASS normalized concentration, late one-sided modes and reversed analytic mask control")
