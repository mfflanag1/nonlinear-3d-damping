"""Compare radial integration and orbit quadrature for the response form in M=R=1 units.
Use polynomial trials inside and harmonic continuation outside. This is a finite projection.
"""
from dynorbit import Star,np,roots_legendre,beta,brentq
from scipy.special import eval_legendre,roots_jacobi
from scipy.linalg import eigvalsh
def quadrature(n):
    x,w=roots_legendre(n)
    return (x+1)/2,w/2
def check(k,l):
    star=Star(k)
    central=-1-1/star.g
    C=star.c/(16*np.pi**2*np.sqrt(2)*beta(1.5,k+1))
    p=np.arange(l,l+8,2)
    degree=p[:,None]+p
    D=(p[:,None]*p+l*(l+1))/(degree+1)+l+1
    r,w=quadrature(360)
    W=w*star.n*star.c*r**2*(-1-star.U(r))**(star.n-1)
    vals=r[:,None]**p
    local=vals.T@(W[:,None]*vals)
    energy=np.zeros_like(D)
    orbit=np.zeros_like(D)
    def circular(r):
        return star.U(r)-.5*r*star.R/star.g*star.sol(star.R*r)[1]
    x,we=roots_jacobi(80,k-1,0.)
    x,we=(1+x)/2,we/(2**k*(.5-.5*x)**(k-1))
    y,wj=quadrature(16)
    a,wr=quadrature(52)
    phi=np.pi*a/2
    for E,w0 in zip(central+x*(-1-central),we*(-1-central)):
        rc=brentq(lambda r:circular(r)-E,1.e-9,1.)
        jc=star.j(E,rc)
        for j,w1 in zip(jc*y,jc*wj):
            def gap(r):return 2*r*r*(E-star.U(r))-j*j
            lo=brentq(gap,0.,rc,xtol=1.e-15)
            hi=brentq(gap,rc,1.,xtol=1.e-15)
            r=lo+(hi-lo)*np.sin(phi)**2
            clock=wr*np.pi*(hi-lo)*np.sin(2*phi)*r/np.sqrt(gap(r))
            mass=8*np.pi**2*w0*w1*j*k*C*(-1-E)**(k-1)
            V=r[:,None]**p
            energy+=mass*V.T@(clock[:,None]*V)
            orbit+=mass*np.outer(clock@V,clock@V)/clock.sum()
    err=np.max(abs(energy/local-1))
    projected=energy-eval_legendre(l,0)**2*orbit
    top=eigvalsh(projected,D)[-1]
    topo=eigvalsh(energy,D)[-1]
    def amplitude(A):return np.linalg.solve(D-A,A[:,0]).sum()
    withproj=amplitude(projected)
    wrong=amplitude(energy)
    print('k %.2f l %d form %.3g projected %.6f unprojected %.6f edge %.6g control %.6g'%(
        k,l,err,top,topo,withproj,wrong))
    assert err<1.e-7 and 0<top<topo<1 and 0<withproj<wrong*.96
for args in [(1.15,4),(2.,4),(3.,2),(3.2,2)]:
    check(*args)
print('PASS trial response forms and independent phase measure, omitting orbit projection changes response')
