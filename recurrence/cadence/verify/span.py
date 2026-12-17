"""Fourier cancellation, real nonzero time jets and rescaling in the quadrupole."""
import numpy as np
from scipy.special import roots_legendre, factorial
from orbits import Star,pi


def spectral():
    x,d=roots_legendre(1920)
    z=12*(x+1)
    d=12*d
    def test(carrier,n):
        u=np.cos(carrier*z)*np.sinc(z/pi)**16
        g=(1j**n)*z**(4+n%2)*u
        phase=np.exp(-1j*z[:,None]*np.linspace(0.,1.6,21))
        return np.max(abs(np.real((d*g)@phase))),np.max(abs(np.real((d*z*g)@phase)))
    for n in [0,1]:
        a,wrong=test(19,n)
        ctrl,_=test(2,n)
        print(f"parity {n}, exterior {a:.2e}, wrong measure {wrong:.2e}, close carrier {ctrl:.2e}")
        assert a<1.e-10 and wrong>1.e-7 and ctrl>.008


def jets():
    model=Star(1.5)
    x,d=roots_legendre(144)
    theta=pi*(x+1)/4
    tau=np.linspace(0.,2.,33)
    def c(E):
        H,B,*_=model.periods(E,0.,n=46)
        return 2*np.sqrt(2*E)*B/H
    for n in [0,1,2,3]:
        def integral(R,scale,C=None):
            z=R*np.sin(theta)
            t=z/scale
            g=(1j**n)*t**(4+n%2)*np.cos(19*t)*np.sinc(t/pi)**16
            weights=pi/(4*R)*d*np.cos(2*theta)
            if C is None:
                return np.real(weights@(g*(-1j*z)**n))
            phase=np.exp(-1j*C[:,None,None]*z[None,:,None]*tau[None,None,:])
            return np.real(np.einsum("j,ijk->ik",weights*g,phase))
        centers=np.array([.46,.69,.88,1.07,1.31])
        A=np.array([integral(R,1.) for R in centers])
        dilation=1.8
        B=np.array([integral(R*dilation,dilation) for R in centers])
        rel=np.linalg.norm(B/dilation**(n-1)-A)/np.linalg.norm(A)
        assert rel<1.e-11 and np.linalg.norm(A)>.001
        errors=[]
        for h in [.085,.0425,.02125]:
            freq=np.array([c((i*h)**2/2) for i in range(1,n+2)])
            weights=factorial(n)/np.prod(freq[:,None]-freq[None,:]+np.eye(n+1),axis=1)
            observed=np.array([weights@integral(r,1.,freq) for r in centers])
            target=A[:,None]*tau**n
            errors.append(np.linalg.norm(observed-target)/np.linalg.norm(target))
        # One angular index without cancellations across different speeds.
        single=integral(centers[np.argmax(abs(A))],1.,freq[:1])[0]
        lost=np.linalg.norm(single-target[np.argmax(abs(A))])/np.linalg.norm(target[np.argmax(abs(A))])
        print(f"jet {n}, norm {np.linalg.norm(A):.4e}, scale err {rel:.1e}, "
              f"divided diff {np.array(errors)}, single {lost:.3e}")
        assert errors[-1]<.02 and errors[-1]<.15*errors[0]
        if n:
            assert lost>.6


if __name__=="__main__":
    spectral()
    jets()
    print("PASS gapped real moments and actual low-energy differences through degree three")
