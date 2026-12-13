"""Test projection by independent integrations in angle and squared turn phase."""
from model import np,td,coeff,inner,Q,solve_ivp,S
def arc(a,b,n,m,sigma):
    e,j=coeff(a,b)
    T,D=td(a,b)
    def rhs(phi,v):
        s=a+(b-a)*np.sin(phi/2)**2
        g=1/np.sqrt(Q(a,b,np.array([s]))[0])
        cos=np.cos(m*v[1]-sigma*v[0])
        return (g/2,j*g/(2*s),cos*g,cos*g/s)
    iv=solve_ivp(rhs,[0,np.pi],[0.]*4,rtol=2.e-12,atol=2.e-14,method='DOP853')
    assert iv.success
    z=iv.y[:,-1]
    assert max(abs(z[:2]*2-[T,D]))<4.e-9
    return z[2:]
def samples(a,b,sigma,L):
    from model import eq
    e,j=coeff(a,b)
    T,D=td(a,b)
    # Integrate from apocenter in physical azimuth using the Binet equation.
    def rhs(theta,z):
        u,p,t=z
        mass=eq.sol(1/u)[1]
        return p,mass/j**2-u,1/(j*u**2)
    th=np.arange(L)*D/L
    iv=solve_ivp(rhs,[0,D],[1/np.sqrt(b),0.,0.],method="DOP853",t_eval=th,
                 rtol=1.e-13,atol=1.e-15,max_step=.012)
    assert iv.success
    u,p,t=iv.y
    assert abs(1/u[L//2]**2-a)<1.e-9
    return np.exp(-1j*sigma*(t-T*th/D))/u**2
if __name__=='__main__':
    b=.9999*S
    a=inner(b,26/25)
    T,D=td(a,b);e,j=coeff(a,b)
    sig=2*np.pi/(25*T)
    L=26*512
    f=samples(a,b,sig,L)
    for n0,m0 in ((-1,2),(-14,27)):
        avg=sum(np.exp(-2j*np.pi*n0*d/26)*np.roll(f,-d*(L//26)) for d in range(26))/26
        h=np.fft.fft(avg)/L
        out=abs(h[np.arange(L)%26!=n0%26]).max()
        assert out<1.e-12
        for ell in (-1,0,1):
            n,m=n0-26*ell,m0+50*ell
            assert 25*n+13*m==1
            v=arc(a,b,n,m,sig)[0]
            assert abs(D*h[n]-(-1.)**n*j*v)<2.e-7 and abs(h[n])>1.e-6
            print("m %+4d n %+4d projected %+.8f independent %+.8f"%(
                m,n,D*h[n].real,(-1.)**n*j*v))
    print('PASS root-of-unity filter and Fourier normalization for both parities.')
