"""Independent ball checks at interior points of selected production boxes.

Shares the certified Lane--Emden solver only. No binary tables, C++ interpolation,
or angular correction F. Integrate kappa in polar angle by monotone rectangles.
"""
from functools import lru_cache
from pathlib import Path
import sys
from profile_arb import Profile, B, pi, ctx, check


@lru_cache(None)
def knots(n):
    return [B(0)]+[(B(j)/(2*n)).sin_pi()**2 for j in range(1,n)]+[B(1)]


class Chord:
    def __init__(self, star, a, b):
        self.star = star
        self.x, self.z = x,z = a*a,b*b
        ya,va = star.raw(a)
        yb,vb = star.raw(b)
        self.w = -2*x*ya
        self.gap = z-x
        if a == b:
            A = (ya-va)/x if a>0 else B(1)/3
            self.P = self.U = (A+ya**star.p)/4
            return
        self.m = (-2*z*yb-self.w)/self.gap
        self.P = (self.m+ya+va)/self.gap
        self.U = (-yb-vb-self.m)/self.gap
        self.D0 = 2*(ya-yb)/self.gap
        self.h = -self.m/2
        if a>0:
            self.left = (((ya-va)/x+ya**star.p)/4-self.P)/self.gap
            self.right = (self.U-((yb-vb)/z+yb**star.p)/4)/self.gap
            self.cross = (self.P-self.U)/self.gap

    def g(self, s):
        # Chord minus potential, divided by the product of endpoint distances.
        if s == self.x: d=self.P
        elif s == self.z: d=self.U
        else:
            val = self.w+(s-self.x)*self.m+2*s*self.star.y(s.sqrt())
            d=val/((s-self.x)*(self.z-s))
        check(d>0, ('positive chord',self.x,self.z,s,d))
        return 1/d.sqrt()


    def rates(self, s):
        # Positive -D_B, -D_s from differentiation of chord height.
        if s == self.x: return self.cross,self.left
        if s == self.z: return self.right,self.right
        h,t=s-self.x,self.z-s
        y,v=self.star.raw(s.sqrt())
        d=(self.w+h*self.m+2*s*y)/(h*t)
        mb=(d-self.U)/t
        ms=(d*(t-h)-self.m-y-v)/(h*t)
        # Monotone third differences bound cancellation at the ends.
        return (mb.intersection(self.right.union(self.cross)),
                ms.intersection(self.right.union(self.left)))


def panel(left,right):
    # g and ds/dB increase across the panel. Both third differences decrease.
    g,mb,ms,ds=left
    h,nb,ns,dt=right
    return g.union(h)**3*(mb.union(nb)+ms.union(ns)*ds.union(dt))


def orbit(star, a, b, n):
    c=Chord(star,a,b)
    x,z=c.x,c.z
    check(c.h>0 and x>0 and x<z,'sample outside star')
    grid=knots(n)
    g0,g1=c.g(x),c.g(z)
    # g is increasing in s. Endpoint differences give the entire quadrature error.
    gx=gu=B(0)
    dx=du=ma=part=B(0)
    prevx=prevu=(g0,*c.rates(x),B(0))
    for i,u in enumerate(grid[1:],1):
        s=x+c.gap*u if i<n else z
        polar=x*z/(z-c.gap*u) if i<n else z
        g=c.g(s)
        gx+=g
        gp=c.g(polar)
        gu+=gp
        curx=(g,*c.rates(s),u)
        curu=(gp,*c.rates(polar),u*(polar/z)**2)
        dx+=panel(prevx,curx)
        du+=panel(prevu,curu)
        prevx,prevu=curx,curu
        # g and z*u/s increase, a/r decreases.
        left=a/(x+c.gap*grid[i-1]).sqrt()
        ma+=g*left
        part+=g*left*u/s
    def avg(total):
        return (total-g1+g0).union(total)/n
    mean=avg(gx)
    dbT=dx/(2*n*mean)
    dbK=(du/(n*avg(gu))-(c.D0-c.U)/(z*c.D0))/2
    vals=(c.h,c.P,c.U,c.D0,pi*mean,c.D0.sqrt()*avg(gu)/2,2/mean,dbT,dbK)
    return vals, (z*part/(n*mean),part/(n*mean),ma/(n*mean),g1/mean)


def envelope(star,a,b,step):
    # Lower witness for the intended panel-wise majorant, sharper than
    # comparison with a single orbit. Can detect the old lower-corner bug.
    A,Z=a+step,b+step
    lower,upper=Chord(star,a,b),Chord(star,A,Z)
    grid=knots(256)
    den=num=B(0)
    for u,v in zip(grid,grid[1:]):
        den+=lower.g(a*a+lower.gap*u)
        g=upper.g(A*A+upper.gap*v)
        f=A/(A*A+(b*b-A*A)*u).sqrt() if b>A else B(1)
        num+=g*f*Z*Z*v/(a*a+(Z*Z-a*a)*v)
    return num/den


def run(key,path):
    star=Profile(key)
    seen=set()
    strikes=points=0
    for row in path.read_text().splitlines():
        raw=row.split()
        k,bits,i,j=map(int,raw[:4])
        check((k,bits)==(key,ctx.prec) and (i,j) not in seen and len(raw)==26, 'probe row')
        seen.add((i,j))
        data=[B(float.fromhex(x)) for x in raw[4:]]
        a,b,step=B(i)/4096,B(j)/4096,B(1)/128
        up,old,m1,wmax=data[-4:]
        if a>0:
            witness=envelope(star,a,b,step)
            check(up==1 or up>witness, ('majorant',i,j,up,witness))
            strikes+=int(old<1 and old<witness)
        for l,r in ((1,3),(3,7)):
            for n in (512,2048,8192):
                vals,caps=orbit(star,a+step*l/8,b+step*r/8,n)
                failures=[(name,x,data[2*m:2*m+2]) for m,(name,x) in enumerate(zip(
                    ('h','P','U','D0','T','kappa','Omega','dbT','dbK'),vals))
                    if not data[2*m]<x<data[2*m+1]]
                for name,v,limit in zip(('ratio_up','divided','m1','wmax'),caps,
                        (up,old/(b*b) if b>0 else None,m1,wmax)):
                    if limit is not None and not v<limit: failures.append((name,v,limit))
                if not failures: break
            check(not failures,(i,j,l,r,failures))
            points+=1
    check(len(seen)==(18 if key==150 else 22) and strikes>0, 'sampling control')
    print('PASS',key,ctx.prec,len(seen),'boxes',points,'orbits h P U D0 T kappa Omega dbT dbK ratio_up divided(b>0) m1 wmax')
    print('REJECT old undivided factor for intended panel majorant in',strikes,'sampled boxes')


if __name__=='__main__':
    run(int(sys.argv[1]),Path(sys.argv[2]))
