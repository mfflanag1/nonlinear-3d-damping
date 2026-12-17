"""Compare level and energy integrals under a multi-harmonic action deformation."""
from actions import table,np,roots_legendre
def trial(k):
    st,E,om,_,_=table(k)
    y=np.linspace(.02,.12,151)
    twist=max(abs(om(y)-E(y,1)))
    assert twist<2e-6
    z,w=roots_legendre(96)
    J=.07+.05*z[:,None]
    d=.05*w[:,None]
    th=np.arange(96.)[None,:]*np.pi/48
    G=(-E(J))**k
    F=np.cos(th+3*J)+.4*np.sin(3*th-2*J)
    Ft=-3*np.sin(th+3*J)-.8*np.cos(3*th-2*J)
    A=(1-z[:,None]**2)**4
    H=A*F
    deriv=A*Ft-(8/.05)*z[:,None]*(1-z[:,None]**2)**3*F
    def avg(wt):return np.mean(np.sum(d*wt,axis=0))
    Q=.5*k*avg((-E(J))**(k-1)*om(J)**2*H**2)
    def step(b):
        X=J+b*H
        jac=1+b*deriv
        assert jac.min()>.5
        q=avg((E(X)-E(J))*G*jac)/b**2
        wrong=avg((E(X)-E(J))*G)/b**2
        area=abs((X-J).mean(axis=1)).max()
        # Solve the inverse map on a fixed action grid, test one convex Casimir independently.
        y=J+0*th
        for _ in range(21):
            y=J-b*(1-((y-.07)/.05)**2)**4*(np.cos(th+3*y)+.4*np.sin(3*th-2*y))
        law=(-E(y))**k
        error=abs(avg(law**2-G**2))
        loss=avg(G**2-law.mean(axis=1,keepdims=True)**2)
        return abs(q/Q-1),abs(wrong/Q-1),area,error,loss
    a=step(2.e-3); b=step(.5e-3)
    print('k %.2f period %.3g quadratic %.3g to %.3g missing Jacobian %.3g histogram %.2g Casimir %.2g weak loss %.3g'%(
        k,twist,a[0],b[0],*b[1:]))
    assert b[0]<a[0]*.15 and b[0]<.001 and b[1]>.2
    assert b[2]<1.e-16 and b[3]<1.e-13 and b[4]>1.e-10
for k in (1.25,2.,3.1):trial(k)
print('PASS action areas and energy Hessian, omitting the coordinate Jacobian fails and angular averaging loses norm')
