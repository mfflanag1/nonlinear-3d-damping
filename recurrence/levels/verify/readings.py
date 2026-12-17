"""Test the two readings on the density derivative from a shear and show how
rigid alignments act on longitudinal Fourier spectra of this same star.
"""
from stars import Star,np,roots_legendre
from scipy.special import spherical_jn
def trial(k):
    st=Star(k)
    x,w=roots_legendre(680)
    r=st.R*(x+1)/2
    dr=st.R*w/2
    y,yp=st.sol(r)
    p=y**st.n
    pp=st.n*y**(st.n-1)*yp
    I=dr@(r**4*p)
    # Impulse velocity x. The derivative of the Eulerian mass is also the
    # integral of the density advection and compression terms.
    z,u=roots_legendre(80)
    q=r[:,None]*(z+1)/2
    a,b=st.sol(q.ravel())
    adv=st.n*a**(st.n-1)*b*q.ravel()
    def field(source):
        return ((source.reshape(q.shape)*q**2)@u)/(2*r)
    raw=field(adv+3*a**st.n)
    omit=field(adv)
    err=abs(dr@(raw*r**3)/I-1)
    bad=abs(dr@(omit*r**3)/I-1)
    assert err<3.e-6 and bad>.3
    # Dilation of a radial vector. Measure the translated force difference
    # by angular quadrature and by the exact 3D sinc multiplier.
    xi=np.linspace(.1,5.,91)
    C=spherical_jn(1,xi[:,None]*r)@(dr*r**2*raw)
    D=spherical_jn(1,xi[:,None]*r)@(dr*r**2*(-.9*raw))
    def calc(shift):
        explicit=.5*(abs(C[:,None]-D[:,None]*np.exp(1j*xi[:,None]*shift*z))**2)@u
        sinc=C**2+D**2-2*C*D*np.sinc(xi*shift/np.pi)
        wrong=C**2+D**2-2*C*D*np.cos(xi*shift)
        assert max(abs(explicit-sinc))<2.e-9
        assert np.linalg.norm(wrong-explicit)>.05*np.linalg.norm(explicit)
        return (xi**2@explicit)/(xi**2@(C-D)**2)
    ratios=[calc(shift) for shift in [.8,1.6,2.4,4.8]]
    print('k %.2f moment error %.3g omit compression %.4g minimum squared ratio %.6g'%(
         k,err,bad,min(ratios)))
    assert .25<min(ratios)<.95
for k in [1.08,1.5,2.5,3.2]:trial(k)
print('PASS radial impulse and 3D alignment, omitting divergence or replacing sinc by a cosine fails')
