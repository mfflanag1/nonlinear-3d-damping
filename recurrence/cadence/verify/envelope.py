"""Late envelope at the inner shell by direct polar-angle quadrature."""
import numpy as np
from scipy.special import roots_legendre,beta,eval_legendre,jv,gamma
from orbits import Star,pi


def test(k):
    star=Star(k)
    E=.24
    H,B,*_=star.periods(E,0.)
    rate=np.sqrt(2*E)*B/H
    c=4*rate
    root=.96
    radius=1/(c*root)
    # p=2 never hits this shell. p=4 crosses the observing direction.
    assert 2*rate*radius<.95
    coeff=np.cos(4*np.arcsin(root))/(np.sqrt(1-root**2)*radius**2)
    print(f"k {k}, R {radius:.5f}, collapsed coefficient {coeff:.7f}")
    assert abs(coeff)>.1
    phi=2*pi*np.arange(32)/32
    phase=np.exp(-4j*phi)
    const=(eval_legendre(4,np.cos(phi))@phase).real/len(phi)
    assert abs(const-35/128)<1.e-14
    x,w=roots_legendre(240)
    # Independent envelope via the analytic Bessel transform of (1-u^2)^6.
    sig=np.array([.15,2.,6.,9.,21.,36.])
    theory=gamma(7.5)*(2/sig)**6.5*jv(6.5,sig)
    err=[]
    for width in [.025,.0125,.00625,.003125]:
        a,h=np.arcsin(root*(1+width*np.array([-1.,1.])))
        theta=a+(h-a)*(x+1)/2
        u=c*radius*np.sin(theta)
        tau=sig/width
        p4=(eval_legendre(4,np.cos(theta[:,None]+phi))@phase)/(len(phi)*const)
        # Pair the two polar angles at equal sin(theta).
        p4=(p4+np.conj(p4))*.5
        bump=c*(1-((u-1)/width)**2)**6/(width*beta(.5,7))
        weights=w*(h-a)*bump/(2*radius)
        val=(weights*p4)@np.exp(-1j*np.outer(u,tau))
        measured=val*np.exp(1j*tau)/coeff
        err.append(max(abs(measured-theory)))
        missing=max(abs(measured-1.))
        print(f"width {width:.6f}, max complex error {err[-1]:.3e}, "
              f"last amplitude {abs(measured[-1]):.3e}, frozen envelope miss {missing:.3f}")
        assert missing>.9 and abs(measured[-1])<1.e-4
    assert err[-1]<.043 and err[-1]<err[0]*.16


if __name__=="__main__":
    test(1.5)
    test(2.7)
    print("PASS phase and decay over the inverse bandwidth by angular orbit averaging")
