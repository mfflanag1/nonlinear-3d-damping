"""Read radial exports and test witnesses by integer algebra, without Arb."""
from pathlib import Path
import sys

UNIT = 2**32


def need(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def choose(n,r):
    x=1
    for k in range(1,r+1):
        x=x*(n+1-k)//k
    return x


def weight(l,j):
    u,v=(l+j)//2,(l-j)//2
    return (2 if j else 1)*choose(2*u,u)*choose(2*v,v)


def load(root,key):
    rows,nb,points=(468,221827,3532) if key==150 else (625,401878,4883)
    f=(root/f'radial{key}.txt').read_text().splitlines()
    need(len(f)==2+14+1+386+363,'series count')
    it=iter(f)
    need(list(map(int,next(it).split()))==[key,int(root.name),32,256,512,32,rows],'header')
    sizes=list(map(int,next(it).split()))
    need(len(sizes)==rows and min(sizes)>0 and sum(sizes)==nb,'strip counts')
    blocks={}
    width=(points+3)//4
    for _ in range(14):
        tag,j,n,r,m=map(int,next(it).split())
        need(r==points and m==4 and (tag,j) not in blocks,'block header')
        need((tag==3 and n==193 and j in (1,3)) or
             (tag==4 and n==33 and 0<=j<=10) or
             (tag==11 and n==1 and j==-1),'block range')
        block=[]
        for p in range(n):
            v=list(map(int,next(it).split()))
            need(len(v)==2*width+1 and v[0]==p and min(v[1:])>=0,'panel length or index')
            block.append(v[1:])
        blocks[tag,j]=block
    need(next(it,None) is None,'extra row')
    return blocks,width


def verify(root,key,report=True):
    data,width=load(root,key)
    wit=iter((root/f'slopes{key}.txt').read_text().splitlines())
    lines=[]
    # The degree-three row t covers [t,t+1]/256 through 192, then infinity.
    # The other grids through degree ten step by 1/16 through 32, then infinity.
    for l in range(3,12):
        amax=bmax=0
        low=UNIT
        if l==11:
            a,b=data[11,-1][0][::2],data[11,-1][0][1::2]
            amax,bmax=max(a),max(b)
            need(1000*amax<999*UNIT and 1000*bmax<999*132*UNIT,'infinite degrees')
            n=1
        else:
            tag,n,scale=(3,193,256) if l==3 else (4,33,16)
            terms={j:weight(l,j) for j in range(l%2,l+1,2)}
            mass=4**l
            need(sum(terms.values())==mass and
                 sum(2*j*j*w for j,w in terms.items())==mass*l*(l+1),'angular identities')
            den=1000*mass
            limit=999*mass*UNIT
            least=None
            for row in range(n):
                a,b,*s=map(int,next(wit).split())
                need((a,b)==(l,row) and len(s)==width+1,'slope interface')
                need(1000*s[-1]>-999*UNIT*(l+1),'outer condition')
                low=min(low,min(s))
                coeff=[0]*(2*width)
                for j,w in terms.items():
                    coeff=[v+w*t for v,t in zip(coeff,data[tag,j][row])]
                amax=max(amax,(max(coeff[::2])+mass-1)//mass)
                bmax=max(bmax,(max(coeff[1::2])+mass-1)//mass)
                for i in range(width):
                    P=limit-1000*coeff[2*i]
                    Q=l*(l+1)*limit-1000*coeff[2*i+1]
                    need(P>0,'derivative budget')
                    step=s[i+1]-s[i]
                    for k in (i,i+1):
                        t=s[k]*den
                        gap=P*(Q-t-k*step*den)-t*t
                        need(gap>0,'radial polynomial')
                        if least is None or gap<least[0]:
                            least=(gap,row,i,k)
            if report:
                gap,row,i,k=least
                print(key,root.name,'l',l,'minimum polynomial gap',gap,'/',(den*UNIT)**2,
                      'at band cell endpoint',row,i,k)
            need((n-1)*4==3*scale if tag==3 else n-1==2*scale,'tail join')
        lines.append([l,n,amax,bmax,low])
        if report:
            print(key,root.name,'l',l,'bands',n,'A B least_slope in units 2^-32',amax,bmax,low,'PASS')
    need(next(wit,None) is None,'trailing slope')
    record=[list(map(int,r.split())) for r in (root/f'summary{key}.txt').read_text().splitlines()]
    need(lines==record,'summary')
    if report:
        print(key,root.name,'PASS 424 bands, all l >= 11, both endpoints of',
              width*424,'radial intervals')
    return lines


if __name__=='__main__':
    need(len(sys.argv)==3,'give two roots')
    roots=list(map(Path,sys.argv[1:]))
    need([p.name for p in roots]==['160','224'],'precision')
    for star in (150,200):
        for folder in roots:
            verify(folder,star)
        for stem in ('radial','summary','slopes'):
            a,b=[(f/f'{stem}{star}.txt').read_bytes() for f in roots]
            if stem=='radial':
                # Only the precision field in the validated header may differ.
                a,b=(x.split(b'\n',1)[1] for x in (a,b))
            need(a==b,'precision disagreement')
        print('Identical inputs to integer verification',star,'PASS')
