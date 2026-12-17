"""Validated symmetry test. All time and launch coefficient boxes are closed.
The default mode checks the whole certificate. No ODE or fit is used.
"""
from balls import *
from fractions import Fraction as F
alpha0=[R(x) for x in ['1.14','1.16','1.20','1.23']]
RMS=[R(x) for x in ['.41e-6','.86e-6','1.02e-6','1.8e-6']]
rad=[R(x) for x in ['2e-5','8e-6','3e-6','1e-6']]
E=[R(x) for x in ['50e-6','53e-6','59e-6','75e-6']]
modes=sorted(k for k in lib.coeff if k[1]>0 and 2<k[0]<=10)
sqrt2=R(2).sqrt()
def real(x):return R(x.numerator)/x.denominator
def interval(a,b):
    x=real(a).union(real(b))
    assert x.contains(real(a)) and x.contains(real(b))
    return x

@lru_cache(None)
def polys(j,key,i,d):
    a,b=(block(j,k)[1][key][i] for k in [0,1])
    if d:a,b=a.derivative()*(2/T),b.derivative()*(2/T)
    return a,b-a

def val(j,key,x,t,i=0,d=False):
    a,b=polys(j,key,i,d)
    return a(x)+b(x)*t

def early():
    x=interval(F(-1),F(-24,25)) # first 1/50 of first segment
    t=interval(F(-1),F(2))
    c=val(1,(1,0),x,t).real
    dc=val(1,(1,0),x,t,d=True).real
    a,b=[val(1,(2,2),x,t,i) for i in [0,1]]
    da,db=[val(1,(2,2),x,t,i,True) for i in [0,1]]
    deriv=2*dc*(a.conjugate()*b).imag+2*c*(da.conjugate()*b+a.conjugate()*db).imag
    print('initial pseudoscalar derivative upper',value(deriv.upper()))
    assert deriv<R('-.004')
    assert abs(dc)<1 and abs(da)*sqrt2<1 and abs(db)*sqrt2<1
    assert abs(c)>R('.35') and abs(c)<R('.4') and abs(a)*sqrt2<R('.14') and abs(b)*sqrt2<R('.04')
    # Differences of each low-moment derivative. Conservative common bounds.
    assert 4*(3*E[0]+R('.8')*R('2.49')*(1+w)*E[0])+47*RMS[0]+R('1e-8')<R('.0013')
    p=[R('.4'),R('.14'),R('.04')]
    dx=R('51e-6')
    err=zero
    for i,k in [(0,1),(0,2),(1,2)]:
        err+=R('.0013')*(p[i]+dx)*(p[k]+dx)+dx*(p[i]+p[k]+dx)
    assert err<R('.0005')
    print('pseudoscalar derivative error cap',value(err))

def box(j,lo,hi,bot,top):
    # time in local Chebyshev coordinate x, theta in [bot,top].
    x=interval(lo,hi)
    t=interval(bot,top)
    c=val(j,(1,0),x,t).real
    a=val(j,(2,2),x,t)
    b=val(j,(2,2),x,t,1)
    if not (abs(c)>R('.35') and abs(a)>R('.07')):return 0
    u=(E[j-1]+R('2.1e-6'))/sqrt2
    v=(w*E[j-1]+R('2.1e-6'))/sqrt2
    if abs((a.conjugate()*b).imag)>abs(a)*v+abs(b)*u:return 1
    # Narrow time first to avoid loss of phase information.
    if hi-lo>F(1,256):return 0
    phase=a.conjugate()/abs(a)
    p={k:phase**k for k in range(1,6)}
    left=cost=zero
    for l,m in modes:
        z=val(j,(l,m),x,t)
        left+=(z*p[m//2]).imag.abs_lower()**2
        cost+=(m//2)**2*z.abs_upper()**2
    if left.sqrt()>u+(u/abs(a)).asin()*cost.sqrt():return 2
    return 0

def cover(j):
    todo=[(F(-24,25) if j==1 else F(-1),F(1),F(-1),F(2))]
    counts=[0,0,0]
    total=F(0)
    depth=[F(2),F(3)]
    while todo:
        a,b,c,d=todo.pop()
        label=box(j,a,b,c,d)
        counts[label]+=1
        if label:
            total+=(b-a)*(d-c)
            depth=[min(depth[0],b-a),min(depth[1],d-c)]
            continue
        if b-a>F(1,256) or b-a>F(1,1024)*(d-c):
            assert b-a>F(1,2**26),(j,a,b,c,d)
            t=(a+b)/2
            todo.extend([(a,t,c,d),(t,b,c,d)])
        else:
            t=(c+d)/2
            todo.extend([(a,b,c,t),(a,b,t,d)])
    assert total==3*(F(49,25) if j==1 else F(2))
    assert counts[2]>0
    print('piece',j,'splits, determinant, higher modes',*counts,'min widths',*depth,'area',total)

def geometry():
    print('degrees and orders',modes)
    assert ((E[-1]+R('2e-6'))/R('.35')).asin()**2*R('.54')<R('1e-7')
    early()
    for j in range(1,5):cover(j)
    # At launch both diagnostics must fail to certify a gap.
    assert not box(1,F(-1),F(-1),F(0),F(0))
    for j in range(1,5):
        # At each nominal endpoint the determinant alone fails.
        assert box(j,F(1),F(1),F(0),F(0))==2
    print('PASS early sign, full cover, launch and quadrupole-only controls')

def inputs():
    table=[
      (1,0,'-.38325316793149','.76585158927798'),
      (2,2,'-.09353614486348','.02326540902778'),
      (3,0,'-.00211646877789','.00006613965037'),
      (4,2,'.00038958918374','-.00000126872668'),
      (5,0,'0','0'),
      (5,4,'-.00009230513986','-.00000042074282'),
      (6,2,'-.00011460213620','.00000003538046'),
      (6,6,'.00020205620781','-.00000041630391')]
    for k in [0,1]:
        inp=initial(k)
        assert set(inp)=={entry[:2] for entry in table}
        for l,m,a,b in table:
            if k and m==6:a='-.0001'
            assert all(abs(u-R(v))<R('1e-38') for u,v in zip(inp[l,m],[a,b]))
    # Height of the unperturbed inner choices by the addition identity.
    for t in [-1,2]:
        for i in [0,1]:
            u=initial(0)
            h=sum((R((2*l+1)*(1 if not m else 2))).sqrt()*
                  abs(row[i]+t*(initial(1)[l,m][i]-row[i]))*(1 if not m else sqrt2)
                  for (l,m),row in u.items())
            assert h<3
    assert R('2.49')>R(6).sqrt()/(20*lib.omega)
    print('PASS exact launch table and height')

def transfer():
    inputs()
    for j in range(1,5):
        print('checking piece',j)
        for k in [0,1]:
            dv=jump(j,k)
            print('jump endpoint',k,*map(value,dv))
            assert all(v<R('1e-15') for v in dv)
        for theta in [-1,2]:
            for i in [0,1]:
                r,g,even,odd,mass,tilt=bounds(j,R(theta),i)
                print('theta',theta,'patch',i+1,'rate grad even odd>1 mass tilt',*map(value,[r,g,even,odd,mass,tilt]))
                assert r<alpha0[j-1] and g<2 and mass<(R('.42') if i==0 else R('.77'))
                assert tilt<R('.54')
        endpoints=[]
        for k in [0,1,2]:
            loss=residual(j,k)
            endpoints.append((loss[0]+loss[1]/w).abs_upper())
        rms=3*max(endpoints[:2])+2*endpoints[2]
        assert rms<RMS[j-1]
        print('combined residual cap',value(rms))
        e=rad[j-1]
        for r,m in zip(alpha0[:j],RMS[:j]):
            e=(r*T).exp()*(e+R('1e-11')+T*m)
        assert e+R('1e-11')<E[j-1]
        print('bound at requested horizon',j,value(e),'budget',value(E[j-1]))
    print('PASS residuals, transport and accumulated errors')

if __name__=='__main__':
    print('python-flint',flint.__version__,'bits',ctx.prec)
    geometry()
    if "--geometry-only" not in sys.argv:transfer()
