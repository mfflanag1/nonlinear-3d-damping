"""Check the radial quadratic forms in Arb. Real trial slopes are only proposals."""
from pathlib import Path
from math import comb, floor
from profile_arb import B, ctx, check
import sys

S = 1 << 32
TAU = B(999)/1000


def read(root,key):
    n,rows,total = (3532,468,221827) if key==150 else (4883,625,401878)
    with (root/f'radial{key}.txt').open() as src:
        def line():
            return list(map(int,next(src).split()))
        check(line()==[key,ctx.prec,32,256,512,32,rows], 'mesh')
        a=line()
        check(len(a)==rows and min(a)>0 and sum(a)==total,'strips')
        data={}
        for mode,j in [(11,-1),(3,1),(3,3)]+[(4,j) for j in range(11)]:
            count={11:1,3:193,4:33}[mode]
            check(line()==[mode,j,count,n,4], 'series')
            block=[]
            for i in range(count):
                r=line()
                check(len(r)==1+2*((n+3)//4) and r[0]==i and min(r[1:])>=0,'band')
                block.append(r[1:])
            data[mode,j]=block
        check(src.read()=='','trailing input')
    return data


def weights(l):
    return {j:B((1+(j>0))*comb(l+j,(l+j)//2)*comb(l-j,(l-j)//2))/4**l
            for j in range(l%2,l+1,2)}


def propose(a,b,l):
    # Real-valued estimates guide a piecewise linear multiplier.
    # Every selected endpoint is an exact dyadic and is checked on both sides.
    p=1.
    v=[S]
    for i,(x,y) in enumerate(zip(a,b)):
        e=.999-float(x)
        check(e>0,'derivative')
        f=.999*l*(l+1)-float(y)-p-p*p/e-.0001
        w=i+2+(2*abs(p)+1)/e if f>0 else min(i,i+2-(2*abs(p)+1)/e)
        check(w>0,'trial step')
        q=floor(S*min(1.,p+min(1.,f/w)))
        check(q>-(l+1)*.999*S,('slope',i,l,p,q/S))
        v.append(q)
        p=q/S
    return v


def run(root,key):
    check(ctx.prec in (160,224),'bits')
    data=read(root,key)
    labels=[]
    slopes=[]
    for l in range(3,12):
        mode=11 if l==11 else min(l,4)
        wt={-1:B(1)} if l==11 else weights(l)
        check(sum(wt.values())==1,'mass')
        if l!=11:check(2*sum(j*j*w for j,w in wt.items())==l*(l+1),'moment')
        count={11:1,3:193,4:33}[mode]
        ns,nb,low=0,0,S
        for row in range(count):
            terms=[(data[mode,j][row],w/S) for j,w in wt.items()]
            coeff=[sum(raw[i]*w for raw,w in terms) for i in range(len(terms[0][0]))]
            x,y=coeff[::2],coeff[1::2]
            check(max(x)<TAU,'radial gap')
            ns=max(ns,int((max(x)*S).upper().ceil().unique_fmpz()))
            nb=max(nb,int((max(y)*S).upper().ceil().unique_fmpz()))
            if l==11:
                check(max(y)<TAU*132,'uniform')
                continue
            try:
                vals=propose(x,y,l)
            except ArithmeticError as err:
                raise ArithmeticError((key,l,row,err)) from err
            low=min(low,min(vals))
            for i,(a,b) in enumerate(zip(x,y)):
                e=TAU-a
                d=B(vals[i+1]-vals[i])/S
                for k in (i,i+1):
                    t=B(vals[k])/S
                    check((TAU*l*(l+1)-b-t-k*d)*e>t*t,('cell',l,row,i,k))
            check(B(vals[-1])/S>-(l+1)*TAU,'exterior')
            slopes.append(' '.join(map(str,[l,row]+vals))+'\n')
        print(key,ctx.prec,'degree',l,'bands',count,'max A B',ns/S,nb/S,'min slope',low/S if l<11 else 'direct',flush=True)
        labels.append(f'{l} {count} {ns} {nb} {low}\n')
    (root/f'summary{key}.txt').write_text(''.join(labels))
    (root/f'slopes{key}.txt').write_text(''.join(slopes))
    print('PASS',key,ctx.prec,len(slopes),'finite degree bands and all degrees from 11')


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]))
