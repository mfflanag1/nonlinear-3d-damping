"""Outward-rounded checks for the continuous-time mirror test.
Only the decimal polynomials and pinned arithmetic library are needed.
"""
import os, json, sys
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve().parent
fixed=root.parents[1]/'fixed_angle'/'verify'
sys.path.insert(0,str(fixed))
os.environ['NEG']='0'
import certify as lib
from certify import R,C,CP,cheb,K,L,T,field,mean_square,ctx,flint
w=R('.12')
zero=R(0)

def value(x):return f'{float(x):.6e}'

@lru_cache(None)
def block(j,end):
    src=(fixed/('second' if end else 'data')/'population.json' if j==1
         else root/'data'/f'piece{j}-{end}.json')
    data=json.loads(src.read_text())
    modes=data['modes']
    assert (data['N'],data['K'])==(28,23)
    coef={(l,m):[[C(R(a),R(b)) for a,b in col] for col in row] for l,m,row in modes}
    assert len(coef)==len(modes) and coef.keys()==lib.coeff.keys()
    assert all(len(row)==2 and all(len(col)==K+1 for col in row) for row in coef.values())
    assert all(a.imag==0 for (l,m),rows in coef.items() if m==0 for row in rows for a in row)
    q={k:[sum((CP(cheb(i))*a for i,a in enumerate(col)),CP([])) for col in v] for k,v in coef.items()}
    return coef,q

def combine(j,t):
    a,u=block(j,0)
    b,v=block(j,1)
    c={k:[[x+t*(y-x) for x,y in zip(f,g)] for f,g in zip(a[k],b[k])] for k in a}
    return c,{k:[x+(y-x)*t for x,y in zip(u[k],v[k])] for k in u}

def initial(end):
    data=json.loads((fixed/('second' if end else 'data')/'population.json').read_text())
    return {(l,m):[R(a),R(b)] for l,m,a,b in data['initial']}

def jump(j,end):
    _,q=block(j,end)
    prev=initial(end) if j==1 else {k:[p(C(1)) for p in v] for k,v in block(j-1,end)[1].items()}
    return [sum((2 if m else 1)*(v[i](C(-1))-prev.get((l,m),(0,0))[i]).abs_upper()**2
                for (l,m),v in q.items()).sqrt() for i in [0,1]]

def bounds(j,t,i):
    # Absolute gradient, even gradient and odd gradient outside l=1.
    c,q=combine(j,t)
    grad=even=odd=mass=tilt=zero
    for (l,m),v in c.items():
        col=v[i]
        a=sum(u.abs_upper() for u in col)
        if l<=2:
            grid=[q[l,m][i](R(r)/128).abs_upper() for r in range(-128,129)]
            a=max(grid)+sum(k*k*u.abs_upper() for k,u in enumerate(col))/256
        z=(R(l*(l+1)*(2*l+1)*(2 if m else 1))/2).sqrt()*a
        if l==2:z=4*(R(15)/8).sqrt()*a
        grad+=z
        if l%2==0:even+=z
        if l%2 and l>1:odd+=z
        mass+=(2 if m else 1)*a**2
        if 2<=l<=10:tilt+=(2 if m else 1)*l**4*a**2
    rate=R('2.49')*(even/2+odd+grad*(w if i==0 else 1/(32*w)))
    return [x.abs_upper() for x in (rate,grad,even,odd,mass.sqrt(),tilt.sqrt())]

def residual(j,end):
    a,b=block(j,0)[1],block(j,1)[1]
    q=a if end==0 else b if end==1 else {k:[x-y for x,y in zip(a[k],b[k])] for k in a}
    h={(l,m):field(l,v) if l%2==0 else [CP([]),CP([])] for (l,m),v in q.items()}
    return [r.sqrt().abs_upper() for r in mean_square(q,h,end==2)]

if __name__=='__main__':
    print('python-flint',flint.__version__,'bits',ctx.prec)
    for j in range(1,5):
        print('block',j)
        for end in [0,1]:
            print('jump',end,*map(value,jump(j,end)))
        for t in [R('-1'),R('0'),R('1'),R('2')]:
            for i in [0,1]:
                print('bound',int(float(t)),i+1,*map(value,bounds(j,t,i)))
        if '--fast' not in sys.argv:
            for a in [0,1,2]:
                print('RMS',a,*map(value,residual(j,a)))
