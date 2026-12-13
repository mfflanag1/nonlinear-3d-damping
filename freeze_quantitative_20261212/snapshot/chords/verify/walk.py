"""Alternating level-set walks on Lane-Emden models.
Compare implicit covector transport to finite differences of complete walks.
"""
from resonance import Deep, np, brentq, require, sig


def circular(g,x):
    r=np.sqrt(x)
    Y,M=g.ym(r)
    p=g.g*r**3*Y**g.n/M
    return 2*np.pi/np.sqrt(1+p),2*np.pi*np.sqrt(r**3/(M*(1+p)))


def phi(g,a,b):
    a,b=sorted([a,b])
    if b-a<3.e-5*b:
        d,t=circular(g,(a+b)/2)
    else:
        ya,yb=g.ym(np.sqrt([a,b]))[0]
        s=a+(b-a)*np.sin((g.nodes+1)*np.pi/4)**2
        y=g.ym(np.sqrt(s))[0]
        Q=2*((s*y-a*ya)/(s-a)-(b*yb-s*y)/(b-s))/(b-a)
        require(np.all(Q>0),'turns')
        t=np.pi/2*(g.wt@Q**(-.5))
        d=sig(g,a,b)
    return (3*d-4*np.pi)/t


def path(g,start,S,N):
    # Begin with a self-loop of label start. The following chords
    # alternate, with each next chord starting at the preceding end.
    V=lambda x:phi(g,x,x)-start*S
    xc=brentq(V,.4,2.6,xtol=1e-12)
    chain=[xc]
    for n in range(N):
        i=start*(-1)**(n+1)
        x=chain[-1]
        center=xc*xc/x
        y=brentq(lambda y:phi(g,x,y)-i*S,.62*center,1.5*center,xtol=1e-12)
        a,b=sorted([x,y])
        ya,yb=g.ym(np.sqrt([a,b]))[0]
        require((b*yb-a*ya)/(b-a)>0 and abs(x-y)>.001*x,('orbit',x,y))
        chain.append(y)
    return np.array(chain)


def run():
    for k in (1.5,3.0,3.49):
        g=Deep(k)
        L2=3/g.g
        # Rescale turn variables to squared Lane-Emden length units.
        raw=g.ym
        def ym(r):
            V,M=raw(r*np.sqrt(L2))
            return np.array([V,M/np.sqrt(L2)])
        g.ym=ym
        g.g=3.
        for i in [1,-1]:
            S=.006
            N=8
            X=path(g,i,S,N)
            h=8.e-6
            dX=(path(g,i,S+h,N)-path(g,i,S-h,N))/(2*h)
            require(i*dX[0]>0,'circular slope')
            require(np.all(np.diff(X[::2])*i>0) and np.all(np.diff(X[1::2])*i<0),
                    ('ordering',X))
            # Advance a covector with a positive temporal component.
            eta=-i
            tau=1.
            pair=tau+dX[0]*eta
            err=[]
            for j,(x,y) in enumerate(zip(X,X[1:])):
                a=i*(-1)**(j+1)
                e=.0003
                fx=(phi(g,x+e,y)-phi(g,x-e,y))/(2*e)
                fy=(phi(g,x,y+e)-phi(g,x,y-e))/(2*e)
                require(fx>0 and fy>0,'graph derivatives')
                old=tau
                eta=-eta*fy/fx
                tau-=a*eta/fy
                require(tau>old and np.sign(eta)==-a,'one-sided transfer')
                err.append(abs(tau+eta*dX[j+1]-pair)/(1+abs(tau)+abs(eta*dX[j+1])))
            # A path conormal arriving at the circle from the opposite
            # label must have negative time component at that vertex.
            require(-i*dX[0]<0 and max(err)<.001,('transport',err))
            print('k, starting label, circle, end, final tau, pairing error',
                  k,i,X[0],X[-1],tau,max(err))
    print('PASS ordered chains and variational comparison at both circular ends')


if __name__=='__main__':run()
