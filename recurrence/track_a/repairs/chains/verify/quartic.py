"""Two-point verification of the fourth-order calculation.

Use rational interval arithmetic for the data table. Solve the forced
cubic evolution independently as a boundary problem, then integrate
the bracket against a longitude grid. The initial cubic coefficient
is determined by terminal reflection and not by the predicted answer.
"""
import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from numpy import sin,cos,pi

def table():
    f=mp.iv.mpf
    s=f([98425098,98425099])/10**8
    assert (s.a**2 < f(31)/32) and (s.b**2 > f(31)/32)
    t=1/(8*(1+s))
    lam=s/20
    def J(h,r):
        a,b,c,d=-f(1)/64+h*lam,f(1)/1024,-f(1)/2048,f(1)/64+h*lam
        det=a*d-b*c
        return [lam*(d*r[0]-b*r[1])/det,lam*(a*r[1]-c*r[0])/det]
    x,y=[2*t,f(1)],[f(1),t]
    D=[2*t,t/16]
    dx=[d*u for d,u in zip(D,x)]
    dy=[d*v for d,v in zip(D,y)]
    P=[-u*j+u*d/2 for u,j,d in zip(x,J(1,dx),dx)]
    Q=[-u*j-u*d/2 for u,j,d in zip(y,J(-1,dy),dy)]
    S=[2*(u*j+v*k) for u,v,j,k in zip(x,y,J(1,dy),J(-1,dx))]
    for col,limits in zip([P,Q,S],[[(-1921,-1916),(-1196,-1192)],
                                    [(32610,32626),(-74,-71)],[(22230,22251),(2448,2456)]]):
        for val,(lo,hi) in zip(col,limits):
            assert val*10**6>lo and val*10**6<hi
    assert P[1]-P[0]*S[1]/S[0]<0 and Q[1]-Q[0]*S[1]/S[0]<0
    assert Q[1]+Q[0]*S[1]/S[0]>0
    U=[]
    for b in ([1,0],[0,1]):
        p=J(1,[u*h for u,h in zip(y,b)])
        m=J(-1,[u*h for u,h in zip(x,b)])
        U.append([2*(xi*pp+yi*mm) for xi,pp,yi,mm in zip(x,p,y,m)])
    det=U[0][0]*U[1][1]-U[0][1]*U[1][0]
    assert det>-f(16)/1000 and det<-f(14)/1000
    print("PASS six interval enclosures and two strict signs, row-addition control fails")
    return np.array([[float(t.mid) for t in r] for r in (P,Q,S)])

def shoot(A,B,c):
    # Obtain the two waves from the discrete Newton response itself.
    radii=np.array([1.,2.])
    a,b=radii[:,None],radii[None,:]
    def op(l,scale):
        return scale*np.minimum(a,b)**l/np.maximum(a,b)**(l+1)*np.array([-1.,2.])
    ev,U=np.linalg.eig(op(2,1/20))
    lam=max(ev)
    U=U[:,np.argsort(-ev)]
    x=A*U[:,0]/U[1,0]
    y=B*U[:,1]/U[0,1]
    D=x*y/radii**4
    T=pi/(4*lam)
    C=op(4,1/64)
    def fields(t):
        X=x*np.exp(-2j*lam*t)
        Y=y*np.exp(2j*lam*t)
        return X+Y,lam*(-X+Y)
    def evolve(w):
        def rhs(t,v):
            return 2j*(-C@v+D*(c+cos(4*lam*t))*fields(t)[1])
        sol=solve_ivp(rhs,(0,T),w.astype(complex),method="DOP853",atol=1.e-15,
                      rtol=1.e-12,dense_output=True)
        assert sol.success
        return sol.sol
    base=evolve(np.zeros(2))(T).real
    M=np.stack([evolve(u)(T).real-base for u in np.eye(2)],axis=1)
    V=evolve(np.linalg.solve(M,-base))
    assert np.max(abs(V(T).real))<1.e-11
    phi=2*pi*np.arange(32)/32
    e=np.exp(2j*phi)
    z=.29
    g=1-z*z
    h=g*(7*z*z-1)
    dg=-2*z
    dh=dg*(7*z*z-1)+14*z*g
    def grad(H,G,dG):
        s=H[:,None]*e
        return -2*s.imag*G,s.real*dG
    def bracket(f,h):
        return f[0]*h[1]-f[1]*h[0]
    u,weights=roots_legendre(56)
    total=np.zeros(2)
    for t,wt in zip((u+1)*T/2,weights*T/2):
        wave,response=fields(t)
        term=bracket(grad(wave,g,dg),grad(-C@V(t),h,dh))
        term+=bracket(grad(V(t),h,dh),grad(response,g,dg))
        total-=wt*2*np.mean(term*sin(4*phi),axis=1)
    return total/(14*lam*T*z*g*g)

if __name__=="__main__":
    coeff=table()
    for A,B,c in [(1.,1.,0.),(.8,-1.2,-1.),(1.4,.95,1.25)]:
        law=A*B*(np.array([A*A,B*B,c*A*B])@coeff)
        val=shoot(A,B,c)
        assert np.linalg.norm(val-law)<2.e-8 and np.linalg.norm(val+law)>.01
        print(f"A={A} B={B} c={c} time-integrated rows {val[0]:+.7f} {val[1]:+.7f} error <2e-8")
    # Solve for two independent zonal coefficients from the shooting outputs.
    base=shoot(1.,1.,0.)
    response=np.stack([shoot(1.,1.,col)-base for col in np.eye(2)],axis=1)
    c=np.linalg.solve(response,-base)
    assert np.linalg.norm(shoot(1.,1.,c))<2.e-10
    assert abs(c[0]-c[1])>.1
    print(f"  two separate coefficients {c[0]:+.6f} {c[1]:+.6f} residual <2e-10")
    print("PASS cubic endpoint solve, integrated fourth harmonic and sign control")
