"""Check both frequency substitutions against an independent action integral.
The second integral crosses zero frequency in the observed near-radial cap.
"""
from orbits import Star,pi
from scipy.special import roots_legendre
from scipy.interpolate import CubicSpline
import numpy as np

def check(k):
    star=Star(k)
    def frequencies(E,j):
        H,B,*_=star.periods(E,j,80)
        return pi/H,j*B/H
    E,j=.47,.012
    nu,om=frequencies(E,j)
    # The n=1 sector only uses odd p since the two half-turns agree.
    hi=-(2*round((nu/om-1)/2)+1)
    assert hi%2==1
    for tag,p,interval in [('energy',3,(.18,.74)),('angular',hi,(.003,.021))]:
        def field(x):
            args=(x,j) if tag=='energy' else (E,x)
            a,c=frequencies(*args)
            return a+p*c
        a,b=interval
        grid=np.linspace(a,b,147)
        val=np.array([field(x) for x in grid])
        assert np.max(np.diff(val))<0
        inv=CubicSpline(val[::-1],grid[::-1])
        z,w=roots_legendre(112)
        # Compare pushing a physical integral forward with pulling back a
        # frequency quadrature using numerical derivatives of the inverse.
        h=(val[0]-val[-1])/2
        fmid=.5*(val[0]+val[-1])
        def test(y):
            return np.exp(-((y-fmid)/(.32*h))**2)*(1+.24*y*y)
        x=(b-a)*z/2+(a+b)/2
        q=np.array([field(u) for u in x])
        one=.5*(b-a)*sum(w*x*test(q))
        y=fmid+h*z
        two=h*sum(w*inv(y)*test(y)*abs(inv(y,1)))
        wrong=h*sum(w*inv(y)*test(y))
        print(f"k={k:.2f} {tag} p={p} relative mismatch {abs(one/two-1):.2e} missing Jacobian factor {wrong/one:.4f}")
        assert abs(one/two-1)<2.e-6 and abs(wrong/one-1)>.03
        if tag=='angular':
            assert val[0]>0>val[-1] and a<inv(0)<b
            root=inv(0)
            actual=field(root)
            no_plane=frequencies(E,root)[0]
            print(f"  root j={root:.8f} residual {abs(actual):.2e} radial-only {no_plane:.5f}")
            assert abs(actual)<1.e-6 and no_plane>.25
for k in (1.16,2.78):
    check(k)
print("PASS energy and angular momentum substitutions at ordinary and resonant frequencies")
