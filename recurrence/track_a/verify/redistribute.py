"""Compare two distinct derivatives of the redistributed density against direct quadrature."""
from lane_emden import Star,quad,np,pi
from scipy.interpolate import CubicSpline

def check(k):
    st=Star(k)
    n=st.n
    # Work in the real, unperturbed star and perturb its density without adding mass.
    # f=G(E)[1+a*(theta-massmean)+b*x.v]. Keep W=Ustar as the measuring well
    # for the transport test. The initial physical force comes from this f.
    a=.21
    b=.025
    r,w=quad(0,st.R,430)
    mu=np.dot(w,r**2*st.y(r)**(n+1))/st.mass
    assert a+st.R*b*np.sqrt(2)<.90
    grid=np.linspace(0,st.R,7001)
    vals=st.y(grid).clip(min=0)
    pert=grid**2*vals**n*a*(vals-mu)
    prim=CubicSpline(grid,pert).antiderivative()
    assert abs(prim(st.R)-prim(0))<2e-10
    z,w=quad(.000001,.999999,126)
    x,dx,u=st.pts(z,74)
    vv=2*u
    y=st.y(x)
    Fextra=-(prim(x)-prim(0))/x**2
    Ftrue=Fextra+st.yp(x)
    K=4*pi*dx*np.sqrt(vv)
    dK=K/vv
    f=st.G(z)[:,None]*(1+a*(y-mu))
    D=K.sum(axis=1)
    M=lambda q:(K*q).sum(axis=1)/D
    def phi(r):return (1+.72*r*r)**(-1)
    p=phi(x)
    m=M(p)
    dm=np.sum(dK*(p-m[:,None]),axis=1)/D
    h=y**2
    # First variation along a well at fixed f. Both the energy and its rank move.
    fixed=-np.dot(w*M(f),np.sum(dK*(p-m[:,None])*(h-M(h)[:,None]),axis=1))
    moving=np.dot(w*dm,np.sum(K*h*(f-M(f)[:,None]),axis=1))
    assert abs(moving/fixed)>1e-3
    def tested_mean(Z,t):
        # W_t=e0-theta+t theta^2. Solve the new shell exactly for theta of its outer turn.
        v=1-Z
        target=2*v/(1+np.sqrt(1-4*t*v))
        rad=st.radius(1-target)
        # This quadrature never differentiates a mean or an inverse.
        q,g=quad(0,pi/2,61)
        r=rad[...,None]*np.sin(q)
        theta=st.y(r)
        energy=Z[...,None]-1+theta-t*theta**2
        assert np.min(energy)>-1.5e-14
        dens=r*r*np.sqrt(energy.clip(min=0))*np.cos(q)*g
        return (dens*phi(r)).sum(axis=-1)/dens.sum(axis=-1)
    def displaced(t):
        return np.sum(w[:,None]*K*f*tested_mean(z[:,None]+t*h,t))
    def differentiate(fn,t):
        return (8*(fn(t)-fn(-t))-(fn(2*t)-fn(-2*t)))/(12*t)
    actual=differentiate(displaced,.00042)
    shift_err=abs(actual/(fixed+moving)-1)
    frozen_err=abs(actual/fixed-1)
    print(f'k={k} varying W ref {actual:+.8e} fixed-law {fixed:+.8e} label {moving:+.8e}')
    print(f'  relative {shift_err:.3e}, frozen control {frozen_err:.3e}')
    assert shift_err<6e-7 and frozen_err>2e-3
    # Independent movement in the fixed well, displaying the stellar-force cancellation.
    common=w[:,None]*K*st.G(z)[:,None]*b*x*vv/3
    # Accelerate using the full self-consistent initial field. Euler drift and kick suffice
    # for a derivative at zero. Resolve the relative angle independently on the velocity sphere.
    # Restrict both versions to a compact subset in E to avoid a second moving cutoff at infinity.
    selection=(z>.015)&(z<.97)
    common=common[selection]
    pred=np.sum(common*Fextra[selection]*dm[selection,None])
    wrong=np.sum(common*Ftrue[selection]*dm[selection,None])
    def particle(t):
        q,wq=quad(-1,1,5)
        result=0.
        for c,bw in zip(q,wq):
            rv=np.sqrt(vv)*c
            old=x[selection]
            position=np.sqrt(old**2+2*t*old*rv[selection]+t*t*vv[selection])
            speed2=(vv+2*t*Ftrue*rv+t*t*Ftrue**2)[selection]
            Z=1-st.y(position)+.5*speed2
            law=(f+st.G(z)[:,None]*b*x*rv)[selection]
            result+=bw/2*np.sum(w[selection,None]*K[selection]*law*tested_mean(Z,0.))
        return result
    direct=differentiate(particle,.0012)
    err=abs(direct/pred-1)
    control=abs(wrong/pred-1)
    print(f'  moving f ref {direct:+.8e} work {pred:+.8e} relative {err:.2e}, full-force control {control:.3e}')
    assert err<4e-6 and control>1.
for k in (1.1,1.5,2.):check(k)
print('PASS changing the well and moving the population, with separate wrong-law and wrong-force controls')
