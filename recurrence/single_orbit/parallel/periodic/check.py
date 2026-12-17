"""Local algebra controls. No Vlasov evolution or theorem is certified here."""
import numpy as np

# W(x)=x²-B x³. Divided difference = 1-B(x_-+x+x_+).
def coords(s, d, B):
    lo, hi = s*(1-d), s*(1+d)
    E = lo+hi-B*(lo**2+lo*hi+hi**2)
    J = lo*hi*(1-B*(lo+hi))
    return np.array([E, J])


def period(s, d, B):
    y = np.cos(np.pi*(np.arange(256)+0.5)/256)
    H = 1-B*s*(3+d*y)
    return np.pi*np.mean((2*H)**(-0.5))


# Finite-difference test against a direct change-of-parameters determinant.
step, B = 1.e-6, 0.4
errs, slopes = [], []
for s in [0.02, 0.08, 0.15]:
    for d in [0.03, 0.4, 0.95, 0.9999]:
        lo, hi = s*(1-d), s*(1+d)
        E, J = coords(s, d, B)
        Wp = lambda x: 2*x - 3*B*x**2
        pred = 2*s*(E-Wp(lo))*(Wp(hi)-E)/(hi-lo)
        ds = (coords(s+step,d,B)-coords(s-step,d,B))/(2*step)
        dd = (coords(s,d+step,B)-coords(s,d-step,B))/(2*step)
        errs.append(abs(abs(np.linalg.det([ds,dd]))/pred-1))
        slopes.append((period(s+step,d,B)-period(s-step,d,B))/(2*step))
        assert period(s+step,d,0) == period(s-step,d,0)  # harmonic control
assert max(errs)<1.e-6 and min(slopes)>0
print(f"slow chart: Jacobian max relative error {max(errs):.3g}; "
      f"min period derivative {min(slopes):.5f}; harmonic derivative 0")

# s times a source can be divided at s=0. Interior nonvanishing
# instead makes the squared quotient diverge under refinement.
def ratios(N):
    s = (np.arange(N)+.5)/N
    z = s-.5
    f = s*(1-s)*z
    df = (1-2*s)*z+s*(1-s)
    good = np.mean((f/z)**2)/np.mean(df**2)
    bad = np.mean((s*(1-s)/z)**2)
    return good, bad


coarse, fine = ratios(1024), ratios(16384)
assert fine[0] < 4 and fine[1] > 15*coarse[1]
print(f"Hardy: squared norm ratio {fine[0]:.5f}; "
      f"nonvanishing control growth {fine[1]/coarse[1]:.3f}")

# Recovering g from a higher power costs an inverse cutoff weight.
for k in [1.001,1.1,1.5,2,3.49]:
    ell = (max(k,1.5)+k+.5)/2
    assert 2*ell-4 > -1 and 2*(k-ell)>-1
assert 2*1.5-4 == 2*(1.-1.5) == -1
print("power test: strict margins for k>1; both endpoints logarithmic at k=1")

# Verify absolute Fourier summability gain of a short source arc;
# its nonzero coefficients have modulus sin(pi*l*a)/(pi*l).
l = np.arange(1, 100001, dtype=float)
def gain(a):
    square = (np.sin(np.pi*l*a)/(np.pi*l))**2
    return 2*np.sum(square/l**2)/a, 2*np.sum(square)/a


coarse, fine = gain(.02), gain(.001)
assert fine[0] < .06*coarse[0] and fine[1] > .99
print(f"arc test: divided ratio {fine[0]:.5f}; undivided {fine[1]:.5f}")
