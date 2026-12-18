"""Ball spot checks for the new fixed-time angle derivatives.

Differentiate the direct time and polar displacement integrals at fixed
turning angle. Recover fixed-time derivatives by the quotient rule. No
interpolation tables, two-sided primitives or fallback estimates are used.
"""
from pathlib import Path
import sys
from spot import Chord, knots
from profile_arb import B, Profile, ctx, check, pi


def sample(star,a,b,n):
    c=Chord(star,a,b)
    X,Y=c.x,c.z
    L=a*b*c.D0.sqrt()
    h=X*c.P/(Y*c.U)
    check(c.h>0,'occupied')
    # Right and left endpoint data for direct differentiation.
    def node(t):
        s=X+c.gap*t
        if t==1:s=Y
        g=c.g(s)
        mb,ms=c.rates(s)
        ma=c.left if t==0 else (c.cross if t==1 else (c.P-1/g**2)/(s-X))
        return s,g,ma,mb,ms,t
    left=node(B(0))
    full=[B(0)]*5
    partial={}
    step=pi/(2*n)
    for k,t in enumerate(knots(n)[1:],1):
        right=node(t)
        s,g,ma,mb,ms,z=[a.union(b) for a,b in zip(left,right)]
        # Derivative of the time element from chord differences.
        ga=X*(ma+(1-z)*ms)*g**3
        gb=Y*(mb+z*ms)*g**3
        pa=L/s*(ga+g*(c.P/c.D0-2*X*(1-z)/s))
        pb=L/s*(gb+g*(c.U/c.D0-2*Y*z/s))
        full=[u+step*v for u,v in zip(full,(g,ga,gb,pa,pb))]
        if k*32 in [p*n for p in (5,14,23,31)]:
            partial[k*32//n]=(full,right)
        left=right
    total,ta,tb,fa,fb=full
    for p,(sub,knot) in partial.items():
        s,g,_,_,_,t=knot
        time,ua,ub,va,vb=sub
        weight=time/total
        xa=(weight*ta-ua)/g
        xb=(weight*tb-ub)/g
        rx=c.gap*(t*(1-t)).sqrt()/s
        ra=X*(1-t)/s+xa*rx
        rb=Y*t/s+xb*rx
        qa=va-weight*fa+L*g*xa/s
        qb=vb-weight*fb+L*g*xb/s
        yield p,(g,abs(rb),abs(h*rb-ra),abs(qb),abs(h*qb-qa))


def run(key,path):
    star=Profile(key)
    records={}
    for row in path.read_text().splitlines():
        d=row.split()
        k,bits,i,j,p,sector=map(int,d[:6])
        check((k,bits)==(key,ctx.prec) and len(d)==11,'header')
        check(sector<32*knots(32)[p]<sector+1,'sector index')
        rec=records.setdefault((i,j),{})
        check(p not in rec,'duplicate')
        rec[p]=[B(float.fromhex(x)) for x in d[6:]]
    check(len(records)==8,'boxes')
    count=0
    for (i,j),rec in records.items():
        check(sorted(rec)==[5,14,23,31],'angles')
        a,b=B(i+12)/4096,B(j+28)/4096
        for n in (1024,4096,16384,65536):
            bad=[]
            for p,values in sample(star,a,b,n):
                for tag,v,lim in zip(('G','alphaO','alphaN','betaO','betaN'),values,rec[p]):
                    if not v<lim:bad.append((p,tag,v,lim))
            if not bad:break
        check(not bad,(i,j,bad))
        count+=4
        print('PASS',key,ctx.prec,i,j,n)
    print('PASS',key,ctx.prec,count,'angles in eight boxes, G and four fixed-time derivatives')


if __name__=='__main__':
    run(int(sys.argv[1]),Path(sys.argv[2]))
