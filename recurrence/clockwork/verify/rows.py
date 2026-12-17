"""A density row in the linear response, evaluated by direct velocity
integration and by the two singular square-root weights in squared turns.
Tests the Jacobian, not the infinite-dimensional inverse.
"""
from stars import Star,np,CubicSpline,roots_legendre
from numpy.polynomial.legendre import legvander,legint
def check(k):
    star=Star(k)
    R=star.R
    rr=np.linspace(0,R,60001)
    star.y=CubicSpline(rr,star.sol(rr)[0])
    def bisect(fun,lo,hi):
        a=fun(lo)>0
        for i in range(53):
            mid=.5*(lo+hi)
            test=(fun(mid)>0)==a
            lo,hi=np.where(test,mid,lo),np.where(test,hi,mid)
        return (lo+hi)/2
    n=26
    z,w=roots_legendre(n)
    # Definite integral matrix from -1 to each Legendre node.
    I=legint(np.eye(n),lbnd=-1,axis=0)
    C=legvander(z,n)@I@np.linalg.inv(legvander(z,n-1))
    def probe(a,b,s):
        E,L=star.pair(a,b)
        a,b,E,L=[y[:,None] for y in (a,b,E,L)]
        def tau(theta):
            x=a+(b-a)*np.sin(.5*theta)**2
            Q=(2*E*x-star.B(x)-L)/((b-x)*(x-a))
            mid=np.sqrt(.5*(a+b))
            small=.25*(star.y(mid)**(k+1.5)-star.y(mid,1)/mid)
            Q=np.where(x-a<1.e-7,(2*E-star.dB(a))/(b-a),Q)
            Q=np.where((b-a)<.0003,small,Q)
            return .5/np.sqrt(Q)
        u=np.pi/2*(z+1)
        dt=tau(u)
        om=2/(dt@w)
        angle=(dt@C.T)*np.pi*.5*om[:,None]
        V1=.5*om*((dt*(a+(b-a)*np.sin(u/2)**2)*np.cos(angle))@w)
        q=2*np.arcsin(np.sqrt((s-a)/(b-a)))
        ph=.5*q[:,0]*om*(tau(q*(1+z)*.5)@w)
        return k*(-E[:,0])**(k-1)*om*V1*np.cos(ph)/(om-.61+.23j)
    for r in [.12,.85,1.25]:
        s=r*r
        assert r<star.rc
        def direct(N):
            u,j=roots_legendre(N)
            q=.25*np.pi*(u+1)
            vmax=np.sqrt(2*star.y(r))
            v,c=np.meshgrid(vmax*np.sin(q),.5*(1+u))
            E=.5*v*v-star.y(r)
            L=s*v*v*(1-c*c)
            fun=lambda x:2*E*x-star.B(x)-L
            a=bisect(fun,0.,s)
            b=bisect(fun,s,R*R)
            wt=np.outer(.5*j,j*np.pi/4*vmax*np.cos(q))
            return 4*np.pi*np.sum(wt*v*v*probe(a.ravel(),b.ravel(),s).reshape(v.shape))
        def turns(N):
            u,j=roots_legendre(N)
            q=.25*np.pi*(u+1)
            a=s*(1-(u+1)**2/4)
            bmax=bisect(lambda x:star.B(x)-star.B(a),star.rc**2,R*R)
            scale=np.log1p(bmax-s)
            b=s+np.expm1(scale[:,None]*np.sin(q)**2)
            wt=np.outer(s*.5*(1+u)*j*scale,j*np.pi/4*np.sin(2*q))*(1+b-s)
            a,b=np.broadcast_to(a[:,None],b.shape).ravel(),b.ravel()
            E,L=star.pair(a,b)
            Q=(2*s*E-star.B(s)-L)/((b-s)*(s-a))
            Ea=(2*E-star.dB(a))/(2*(b-a))
            Eb=(star.dB(b)-2*E)/(2*(b-a))
            factor=4*np.pi*Ea*Eb/r/np.sqrt(Q)
            root=np.sqrt((s-a)/(b-s))
            f=wt.ravel()*factor*probe(a,b,s)
            return f@(root+1/root),f@root
        d=direct(61)
        t,bad=turns(49)
        err=abs(t/d-1)
        wrong=abs(bad/d-1)
        print('k %.2f r %.2f norm %.6g relative %.4g one root %.4g'%(k,r,abs(d),err,wrong))
        assert err<.001 and wrong>.2
for k in [1.18,1.5,2.5,3.23]:check(k)
print('PASS Cartesian velocity integral and two-turn density, dropping a root fails')
