"""Finite Galerkin check for the linear future response on a Lane-Emden star.
No continuum spectral conclusions are drawn from this model.
"""
from stars import Star,np,brentq,roots_legendre
from scipy.special import beta
from scipy.integrate import cumulative_simpson,trapezoid
from scipy.linalg import expm
def trial(k,nn):
    st=Star(k)
    x,w=roots_legendre(nn)
    # Position grid, dr times r^2 absorbed into the field coordinates.
    r=np.linspace(.01,min(6.,st.R),350)
    scale=r*np.sqrt(r[1]-r[0])
    const=k/(16*np.pi**2*np.sqrt(2)*beta(1.5,k+1))
    cols=[]; freq=[]; current=[]
    p=np.linspace(0.,np.pi,1201)
    for a,wa in zip((x+1)*st.rc**2/2,w*st.rc**2/2):
        bc=brentq(lambda b:b*st.sol(np.sqrt(b))[0]-a*st.y(np.sqrt(a)),st.rc**2,st.R**2)
        # Use only pairs in interpolation range. Full for this k.
        assert bc<64
        for b,wb in zip(a+(1+x)*(bc-a)/2,w*(bc-a)/2):
            E,l=st.pair(a,b)
            Qa=(2*E-st.dB(a))/(b-a)
            Qb=(st.dB(b)-2*E)/(b-a)
            s=a+(b-a)*(1-np.cos(p))/2
            Q=np.r_[Qa,(2*E*s[1:-1]-st.B(s[1:-1])-l)/((b-s[1:-1])*(s[1:-1]-a)),Qb]
            assert Q.min()>0 and E<0
            clock=cumulative_simpson(1/np.sqrt(Q),x=p,initial=0.)
            theta=np.pi*clock/clock[-1]
            omega=2*np.pi/clock[-1]
            vol=8*np.pi**3*wa*wb*(b-a)*Qa*Qb*const*(-E)**(k-1)/(2*omega)
            angle=np.interp(r*r,s,theta)
            psi=r*np.exp(-r)
            # w dV/dr integrated directly along each outgoing half-period.
            rp=np.sqrt(s)
            vel=np.sqrt((s-a)*(b-s)*Q/s)
            for n in [1,2,3]:
                cols.append(-np.sqrt(2*vol)/np.pi*np.sin(n*angle)/n*scale/r**2)
                freq.append(n*omega)
                current.append(np.sqrt(2*vol)*trapezoid(np.sin(n*theta)*rp*np.exp(-rp)*vel,theta)/np.pi)
    C=np.array(cols).T
    m=C.shape[1]; Z=np.zeros_like(C); I=np.eye(m); N=np.zeros_like(I); R=np.diag(freq)
    A=np.block([[N,R],[-R,N]])
    P=np.c_[C,Z]
    K=P.T
    J=A@K
    H=np.eye(2*m)-K@P
    L=A-J@P
    # A consistency check with an independently integrated velocity moment.
    Jerr=np.linalg.norm((J@(scale*psi))[m:]-current)/np.linalg.norm(current)
    gap=np.linalg.eigvalsh(H)[0]
    t=3.7
    q=np.arange(2*m)*.314
    y=np.cos(q)
    y/=np.linalg.norm(y)
    def diff(L):
        z=expm(L*t)@y
        return abs(z@H@z-y@H@y)
    err=diff(L)
    wrong=diff(A+J@P)
    # Direct future convolution identity L1=L0+L0*L1 for an imposed field.
    l0=lambda t,x:-P@expm(A*t)@J@x
    l1=lambda t,x:-P@expm(L*t)@J@x
    z,w=roots_legendre(22)
    f=scale*psi
    conv=sum(b*l0(t-a,l1(a,f)) for a,b in zip(t*(1+z)/2,w*t/2))
    volterr=np.linalg.norm(l1(t,f)-l0(t,f)-conv)/np.linalg.norm(l1(t,f))
    signerr=np.linalg.norm(l1(t,f)-l0(t,f)+conv)/np.linalg.norm(l1(t,f))
    print('k %.2f modes %d margin %.5f current error %.3g energy %.2g wrong %.3g Duhamel %.2g wrong %.3g'%(
          k,2*m,gap,Jerr,err,wrong,volterr,signerr))
    assert .05<gap<.95 and Jerr<.01 and err<1.e-11 and wrong>1.e-5
    assert volterr<1.e-10 and signerr>.01
for k in [1.15,1.6]: trial(k,6)
print('PASS discrete gravitational energy and future inverse against separate current integrals, both sign controls fail')
