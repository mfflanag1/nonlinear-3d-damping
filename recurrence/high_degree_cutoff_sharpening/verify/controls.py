"""Exact positive examples and expected failures of the production consumers."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
from check_sums import UNIT, need, verify, load


def continuum():
    # a=x^2-w^2, b=x-3/2 on [1,2], trial function 1.
    for w in Q(5,4), Q(4,3):
        A=Q(7,3)-w*w
        for coupling,shift,want in ((1/A,0,True),(-1/A,0,False),
                                    (2/A,0,False),(1/A,Q(1,10),False)):
            c=coupling*A
            d=coupling*shift
            # Coefficients of (x^2-w^2)-coupling*(A*a+shift*(b+shift)).
            residual=(1-c,-d,(c-1)*w*w+d*(Q(3,2)-shift))
            need((residual==(0,0,0))==want,'exact mode')
        need(1<w*w<4 and A>0,'embedded')
    print('PASS two exact embedded eigenvalues, six sign, strength and moment failures')


def challenge(src,key):
    import assemble
    need(assemble.ctx.prec==int(src.name),'control precision')
    raw=(src/f'radial{key}.txt').read_bytes()
    wit=(src/f'slopes{key}.txt').read_bytes()
    summary=(src/f'summary{key}.txt').read_bytes()
    data,width=load(src,key)
    # A pointwise replacement of the comparison must fail for degree three.
    need(any(1000*(3*x+5*y)>=999*12*8*UNIT
             for one,three in zip(data[3,1],data[3,3])
             for x,y in zip(one[1::2],three[1::2])),'missing obstruction')
    print('PASS',key,'pointwise degree-three test fails on actual coefficients')
    del data
    with TemporaryDirectory(dir=src.parent) as tmp:
        dst=Path(tmp)/src.name
        dst.mkdir()
        r=dst/f'radial{key}.txt'
        w=dst/f'slopes{key}.txt'
        s=dst/f'summary{key}.txt'
        r.write_bytes(raw)
        w.write_bytes(wit)
        s.write_bytes(summary)
        def reject(label,reason,fn=verify):
            try:
                if fn is verify:
                    verify(dst,key,False)
                else:
                    fn(dst,key)
            except ArithmeticError as err:
                need(str(err)==reason,('wrong reason',label,err))
                print('REJECT',key,label,reason)
                return
            raise ArithmeticError(('unexpected success',key,label))

        def edit(raw,i,j,u):
            lines=raw.splitlines()
            row=lines[i].split()
            row[j]=str(u).encode()
            lines[i]=b' '.join(row)
            return b'\n'.join(lines)+b'\n'

        r.write_bytes(edit(raw,0,3,128))
        reject('wrong angular mesh','header')
        r.write_bytes(edit(raw,1,0,0))
        reject('empty strip','strip counts')
        r.write_bytes(edit(raw,3,2,132*UNIT))
        reject('large angular coefficient','infinite degrees')
        r.write_bytes(edit(raw,3,1,UNIT))
        reject('large radial coefficient','infinite degrees')
        r.write_bytes(edit(raw,5,0,1))
        reject('shift frequency','panel length or index')
        r.write_bytes(raw.rsplit(b'\n',2)[0]+b'\n')
        reject('missing tail','series count')
        r.write_bytes(edit(raw,5,1,4*UNIT))
        reject('finite derivative','derivative budget')
        reject('Arb finite derivative','radial gap',assemble.run)
        r.write_bytes(raw)
        w.write_bytes(edit(wit,0,2,12*UNIT))
        reject('bad initial slope','radial polynomial')
        w.write_bytes(edit(wit,0,-1,-4*UNIT))
        reject('bad exterior','outer condition')
        w.write_bytes(wit.split(b'\n',1)[1])
        reject('missing band','slope interface')
        w.write_bytes(wit)
        s.write_bytes(edit(summary,0,1,192))
        reject('wrong summary','summary')
        s.write_bytes(summary)
        verify(dst,key,False)
        print('PASS',key,'restored production ledger',width)


if __name__=='__main__':
    continuum()
    for key in (150,200):
        challenge(Path(sys.argv[1]),key)
