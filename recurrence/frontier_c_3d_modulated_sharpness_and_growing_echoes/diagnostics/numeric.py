"""Floating point probes. Uses only the Python standard library."""
import sys
from math import sqrt,pi,cos,sin,exp,log,fsum,comb,factorial,hypot
from collections import defaultdict


def check(ok,name):
    if not ok:
        raise ArithmeticError(name)


def funk(l):
    return (-1)**(l//2)*comb(l,l//2)/(2**l) if not l%2 else 0.


def nodes(n):
    out=[]
    for i in range(1,n+1):
        x=cos(pi*(i-.25)/(n+.5))
        for _ in range(20):
            a,b=0.,1.
            for l in range(1,n+1):
                a,b=b,((2*l-1)*x*b-(l-1)*a)/l
            derivative=n*(x*b-a)/(x*x-1)
            step=b/derivative
            x-=step
            if abs(step)<2e-16:
                break
        out.append((x,2/((1-x*x)*derivative**2)))
    return out


def assoc(l,m,x):
    # Probability-area normalized complex harmonic at longitude zero.
    mm=abs(m)
    b=1.
    for k in range(1,mm+1):
        b*=-(2*k-1)*sqrt(1-x*x)
    a=0.
    for j in range(mm+1,l+1):
        a,b=b,((2*j-1)*x*b-(j+mm-1)*a)/(j-mm)
    return b*sqrt((2*l+1)*factorial(l-mm)/factorial(l+mm))*(-1 if m<0 and mm%2 else 1)


def plus(l,m,d):
    state={(l,m):1.}
    for _ in range(d):
        out=defaultdict(float)
        for (s,k),x in state.items():
            out[s+1,k+1]-=x*sqrt((s+k+1)*(s+k+2)/((2*s+1)*(2*s+3)))
            if s-1>=abs(k+1):
                out[s-1,k+1]+=x*sqrt((s-k)*(s-k-1)/((2*s-1)*(2*s+1)))
        state=out
    return state


def angular(bad):
    quad=nodes(48)
    check(abs(fsum(w for _,w in quad)-2)<1e-12,"weights")
    for d in (2,4,6,8):
        vertices=[(l,m) for l in range(0,27,2) for m in range(-l,l+1) if m%d==0]
        adj={v:{} for v in vertices}
        ne=0
        for v in vertices:
            l,m=v
            for u,y in plus(l,m,d).items():
                if u not in adj:
                    continue
                s,k=u
                raw=.5*y*funk(l)*funk(s)
                edge=(-1)**(d//2)*raw
                if bad and not ne:
                    edge=-edge
                check(edge>0 and k-m==d,"angular")
                if ne%11==0 or l==0:
                    integral=fsum(w*assoc(l,m,x)*assoc(s,k,x)*(1-x*x)**(d//2)
                                  for x,w in quad)*funk(l)*funk(s)/4
                    check(abs(raw-integral)<2.e-12,"quadrature")
                adj[v][u]=adj[u][v]=edge
                ne+=1
        reached={(0,0)}
        for _ in range(len(vertices)):
            reached.update({u for v in reached for u in adj[v]})
        check(reached==set(vertices),"connectivity")
        # Positive shifted power iteration to avoid alternating sign ambiguity.
        def mat(x):
            return {v:fsum(a*x[u] for u,a in row.items()) for v,row in adj.items()}
        def norm(x):
            return sqrt(fsum(y*y for y in x.values()))
        x={v:1. for v in vertices}
        for _ in range(96):
            y=mat(x)
            z={v:y[v]+.2*x[v] for v in vertices}
            length=norm(z)
            x={v:y/length for v,y in z.items()}
        lam=norm(mat(x))
        err=norm({v:y-lam*x[v] for v,y in mat(x).items()})
        a=sum(t*t for (l,m),t in x.items() if m%(2*d)==0)
        check(err<2e-6 and abs(a-.5)<2e-5 and x[d,d]>.1 and x[2*d,2*d]>1e-6,"Perron")
        print("PASS angular d=%d degree<=26 vertices=%d edges=%d norm=%.6f" %
              (d,len(vertices),ne,lam))


# Taylor coefficients for the dimensionless Lane-Emden ODE at polytropic
# density index 7/2. For y=theta^(7/2) use theta*y'=(7/2)*y*theta'.
def depth(n):
    theta=[1.]
    y=[1.]
    for k in range(1,n):
        theta.append(-y[-1]/(2*k*(2*k+1)))
        y.append(fsum((4.5*j-k)*theta[j]*y[k-j] for j in range(1,k+1))/k)
    def f(r):
        s=r*r
        z=0.
        for b in reversed(theta):
            z=b+s*z
        return z
    return f


def orbit(a,c,count,depthfun):
    # z = r^2. Resolve both simple roots by sine substitution.
    angular2=2*(depthfun(a)-depthfun(c))/(1/a**2-1/c**2)
    energy=-depthfun(a)+angular2/(2*a*a)
    grid=[]
    for j in range(count):
        psi=pi*(j+.5)/count
        r=sqrt(a*a+(c*c-a*a)*sin(.5*psi)**2)
        dr=(c*c-a*a)*sin(psi)/(4*r)*pi/count
        speed=sqrt(2*(energy+depthfun(r))-angular2/(r*r))
        grid.append((r,dr,dr/speed))
    freq=pi/fsum(dt for _,_,dt in grid)
    az=sqrt(angular2)*freq*fsum(dt/(r*r) for r,_,dt in grid)/pi
    time=0.
    profile=[]
    for r,dr,dt in grid:
        profile.append((r,dr,dt,(time+.5*dt)*freq))
        time+=dt
    return freq,az,profile


def traces(bad):
    a,c=.49,.66
    star=depth(22)
    check(abs(star(c)-depth(34)(c))<2e-15,"series")
    n=4096
    x,y,data=orbit(a,c,n,star)
    x2,y2,_=orbit(a,c,n//2,star)
    check(max(abs(x2-x),abs(y2-y))<5e-7,"period refinement")
    diffs=[]
    for i in (0,1):
        h=.0005
        high=orbit(a+h*(1-i),c+h*i,1536,star)
        low=orbit(a-h*(1-i),c-h*i,1536,star)
        diffs.append([(high[j]-low[j])/(2*h) for j in range(2)])
    det=diffs[0][0]*diffs[1][1]-diffs[1][0]*diffs[0][1]
    check(abs(det)>1e-6 and all(t[0]<-1e-4 for t in diffs),"sample chart")
    for m in (1,2,3):
        direct=fsum(dt*exp(-r)*cos(m*angle) for r,_,dt,angle in data)*x/pi
        integrated=fsum(dr*exp(-r)*sin(m*angle) for r,dr,_,angle in data)/(m*pi)
        check(abs(direct-integrated)<3e-7,"trace duality")
    prediction=(1/a-1/c)/(2*pi*pi)
    for m in (48,96,192):
        val=fsum(dr*(sin(m*angle)/(pi*r))**2 for r,dr,_,angle in data)
        check(abs(val/prediction-(2 if bad else 1))<.001,"trace")
    print("PASS Lane-Emden interior orbit, radial=%.5f azimuth=%.5f determinant=%.6f"%(x,y,det))
    print("PASS direct radial pairing, large harmonic norms at 48, 96, 192")


def turning(bad):
    # Thin endpoint derivative for the bare Abel kernel on a separated bump.
    q=nodes(36)
    predicted=fsum(w*(1-x*x)**4/(2.5+.5*x)**1.5 for x,w in q)/4
    for scale in (.05,.003,.0001):
        def pairing(offset):
            return scale*sqrt(scale)*fsum(w*(1-x*x)**4/sqrt(scale*(2.5+.5*x)-offset)
                                         for x,w in q)/2
        z=scale/5000
        value=(pairing(z)-pairing(-z))/(2*z)
        check(abs(value-(-predicted if bad else predicted))<1e-8,"turn")
    print("PASS thin-turn derivative at three scales")
    # Weight series and telescoping independently on a long finite chain.
    for N in (83,192,384):
        lam=2*N*1.06
        L,M=1.e12,1.e4
        expected=(2*N/lam)**2
        peak=max(exp(2-lam/i)*(N/i)**2 for i in range(1,10*N))
        check(peak<=expected+1e-14 and peak>expected-.001,"weight")
        initial=L
        paid=0.
        for j in range(N//8):
            lag=(initial+M)/(N-j-1)
            paid+=log(exp(-lam*lag/L))
            initial+=lag
        check(abs(paid+lam*(initial-L)/L)<2e-10,"weight telescope")
    print("PASS discrete maximum and accumulated weight at three channel counts")


def main():
    options={"angular":angular,"trace":traces,"turn":turning}
    if sys.argv[1:]:
        if len(sys.argv)!=3 or sys.argv[1]!="--corrupt" or sys.argv[2] not in options:
            raise SystemExit(2)
        name=sys.argv[2]
        try:
            options[name](True)
        except ArithmeticError as err:
            if str(err)!=name:
                raise
            print("REJECT",name)
            raise SystemExit(7)
        raise SystemExit("mutation survived")
    for fn in options.values():
        fn(False)


if __name__=="__main__":
    main()
