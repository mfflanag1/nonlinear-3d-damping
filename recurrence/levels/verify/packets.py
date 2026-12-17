"""Coherent and separated incoming packet phases in an actual stellar slice.
The phase graph and its exact action Jacobian enter the nonlinear convex cost.
"""
from actions import table, np, roots_legendre
def trial(k):
    _,E,om,_,_=table(k)
    # Composite Gauss integration resolves differences of the imposed delays.
    y,u=roots_legendre(12)
    x=(np.arange(144)[:,None]+.5+.5*y)/144
    J=.036+.074*x.ravel()[:,None]
    weight=.037*np.tile(u,144)[:,None]/144
    th=np.arange(24)[None,:]*np.pi/12
    W=om(J)
    A=np.sin(np.pi*x.ravel()[:,None])**4
    Ap=4*np.pi/.074*np.sin(np.pi*x.ravel()[:,None])**3*np.cos(np.pi*x.ravel()[:,None])
    P=k*(-E(J))**(k-1)
    target=.5*np.sum(weight*P*A**2)
    def packet(delays):
        phase=sum(np.exp(1j*W*t) for t in delays)/np.sqrt(len(delays))
        phasep=sum(1j*t*om(J,1)*np.exp(1j*W*t) for t in delays)/np.sqrt(len(delays))
        f=np.real(phase*np.exp(1j*th))
        fp=np.real(phasep*np.exp(1j*th))
        a=A*f/W
        ap=(Ap*f+A*fp-om(J,1)*a)/W
        eps=2.e-6
        I=J+eps*a
        jac=1+eps*ap
        assert jac.min()>.95
        assert max(abs((I-J).mean(axis=1)))<1.e-16
        # Twice the convex cost via the integral of P(E) with a linear weight along the energy gap.
        DE=E(I)-E(J)
        # integral from E(J) to E(I) uses (E(I)-s) P(s).
        exact=0.
        for l,w in zip(y,u):
            z=(l+1)/2
            exact+=w*(1-z)*k*(-E(J)-z*DE)**(k-1)*DE**2
        ratio=np.mean(np.sum(weight*jac*exact,axis=0))/(target*eps**2)
        linear=np.sum(.5*weight*P*(A*abs(phase))**2)/target
        visible=[]
        for t in delays:
            overlap=np.real(phase*np.exp(-1j*W*t))
            visible.append(np.sum(.5*weight*P*A**2*overlap)/target)
        return ratio,linear,np.array(visible)
    a=packet([.1,1000.,2100.,3500.])
    b=packet([.1]*4)
    print('k %.2f budget %.8f predicted %.8f height range %.6f %.6f coincident %.7f'%(
        k,*a[:2],min(a[2]),max(a[2]),b[0]))
    assert abs(a[0]-a[1])<.001 and abs(a[1]-1)<.001
    assert max(abs(a[2]-.5))<.001 and abs(b[0]-4)<.001
for k in [1.06,2.,3.3]:trial(k)
print('PASS separated packet action graph, coincident phases violate the additive formula')
