"""Low-band and material controls. Finite radial Galerkin systems only.
The orbit measures are those of the displayed subdomains. No spectral
gap, existence result, or long-time property of the PDE is inferred.
"""
import numpy as np
from numpy import pi
from scipy.special import beta, gamma, roots_legendre
from scipy.linalg import block_diag, solve_triangular
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scattering import star

def matrix(k):
    U,fr=star(k)
    c=3/(4*pi)/(4*pi*np.sqrt(2)*beta(1.5,k+1))
    g,gw=roots_legendre(4)
    n=11
    theta=2*pi*np.arange(n)/n
    f=np.fft.fftfreq(n)*n
    D=np.fft.ifft(1j*f[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0).real
    alpha=np.array([.31,1.,2.6,6.1])
    G=2*np.outer(alpha,alpha)*gamma(2.5)/(alpha[None,:]+alpha[:,None])**2.5
    orth=np.linalg.cholesky(G)
    samples=[]
    blocks=[]
    for a,wa in zip(.395*g+.48,.395*gw):
        for b,wb in zip(.47*g+1.47,.47*gw):
            ell=2*(U(b)-U(a))/(a**-2-b**-2)
            E=U(a)+ell/(2*a**2)
            assert 0<E<1
            def rhs(t,Y):
                r,v=Y
                return v,ell/r**3-r*fr(r)
            def pericenter(t,Y):
                return Y[1]
            pericenter.direction=1
            tr=solve_ivp(rhs,(0,18),[a,0],method="DOP853",events=pericenter,
                         rtol=1.e-12,atol=1.e-14,max_step=.06,dense_output=True)
            T=tr.t_events[0][1]
            r=tr.sol(theta*T/(2*pi))[0]
            dEda=a*fr(a)-ell/a**3
            dEdb=b*fr(b)-ell/b**3
            jac=abs(2*dEda*dEdb/(1/a**2-1/b**2))
            wt=4*pi*pi*wa*wb*T*jac/n
            p=c*k*(1-E)**(k-1)
            basis=solve_triangular(orth,np.exp(-alpha[:,None]*r**2),lower=True)
            samples.append(basis.T*np.sqrt(wt*p))
            blocks.append(D*2*pi/T)
    B=np.vstack(samples)
    grad=block_diag(*blocks)
    N=len(B)
    P=block_diag(*([np.ones((n,n))/n]*len(samples)))
    Q=np.eye(N)-P
    linear=-grad@(np.eye(N)-B@B.T)
    # Direct evolution generator, projected by spectral decomposition.
    vals,vecs=np.linalg.eig(linear)
    zero=abs(vals)<1.e-8
    assert sum(zero)==len(samples)
    assert max(abs(vals.real))<1.e-8
    h0=np.sin(np.arange(N)*.041)+.54*np.cos(np.arange(N)*.63)
    late=(vecs[: ,zero]@np.linalg.solve(vecs,h0)[zero]).real
    # Independent static prescription from the orbit means.
    M=B.T@Q@B
    b=-np.linalg.solve(np.eye(len(M))-M,B.T@(P@h0))
    predict=P@h0-Q@B@b
    denom=np.linalg.norm(b)
    err=np.linalg.norm(late-predict)/np.linalg.norm(late)
    plain=np.linalg.norm(B.T@(P@h0)+b)/denom
    wrong=np.linalg.norm(np.linalg.solve(np.eye(len(M))+M,B.T@(P@h0))+b)/denom
    # A mean-free drive. Compare a frequency below the first nonzero
    # eigenvalue with a drive near the pole.
    freq=min(abs(vals[~zero]))
    forcing=grad@h0
    def transfer(q):
        return np.linalg.norm(B.T@np.linalg.solve(1j*q*freq*np.eye(N)-linear,forcing))
    low=transfer(.04)
    high=transfer(.99999)
    assert err<1.e-9 and min(plain,wrong)>.01 and high>10*low
    print(f"k={k:.2f} modes={N} static error <1e-9, "
          f"bare {plain:.4f} wrong-sign {wrong:.4f} "
          f"forced near-edge/low {high/low:.1f}")

def clipping(k):
    U,fr=star(k)
    # The initial phase value is transported through a modulated radial well.
    def rhs(t,Y):
        x,y,v,w=Y
        a=fr(np.hypot(x,y))*(1+.25*np.cos(1.52*t))
        return v,w,-a*x,-a*y
    t=np.linspace(0,20,6001)
    tr=solve_ivp(rhs,(0,20),[.72,0,.1,.23],method="DOP853",
                 rtol=1e-12,atol=1e-14,max_step=.02,t_eval=t)
    x,y,v,w=tr.y
    r=np.hypot(x,y)
    assert max(r)<2.2
    E=.5*(v*v+w*w)+U(r)
    top=min(max(E)*.91,.75)
    s=(1-E[0])**k
    dE=-.25*np.cos(1.52*t)*fr(r)*(x*v+y*w)
    changes=np.abs(s-np.maximum(1-E,0)**k)*abs(dE)*(E<=top)
    cost=cumulative_trapezoid(changes,t,initial=0)[-1]
    u=np.minimum(E,top)
    # Exact optimal squared variation of the sampled path, reduce to extrema.
    i=np.r_[0,np.where(np.diff(np.sign(np.diff(u)))!=0)[0]+1,len(u)-1]
    a=u[i]
    best=np.zeros(len(a))
    for j in range(1,len(a)):
        best[j]=max(best[:j]+(a[j]-a[:j])**2)
    assert cost>.001 and cost>=s*best[-1]/32 and best[-1]>1.1*(a[-1]-a[0])**2
    print(f"k={k:.2f} transported-height cost {cost:.6f} "
          f"vs lower {s*best[-1]/32:.6f} "
          f"partition {best[-1]:.5f}, endpoints {(a[-1]-a[0])**2:.5f}")

for k in (1.05,2.,3.45):
    matrix(k)
    clipping(k)

def window():
    # Use a fourth power of a sinc as the finite-moment bandlimited base.
    # The proof uses a Schwartz base. This one has the same needed bounds.
    a=1.
    y,v=roots_legendre(512)
    for L in (24,48,96,192):
        t=y*L/2
        base=np.sinc(a*t/(4*pi))**4
        fine=base*np.sinc(a*t/(L*pi))**(2*L)
        w=fine*v
        z=np.exp(3.6j*t)
        err=abs((w@z)/w.sum())
        control=abs((v@z)/v.sum())
        first=w@abs(t)/w.sum()
        assert first<3 and err<.2*control and control>1.e-5
        if L==192:
            assert err<1.e-9
        print(f"length {L:3d} first moment {first:.4f} "
              f"stopband <{10.**np.ceil(np.log10(max(err,1.e-14))):.0e}, rectangular {control:.5f}")
window()
