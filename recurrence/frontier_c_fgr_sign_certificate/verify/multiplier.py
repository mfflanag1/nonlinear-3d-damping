"""Integer/rational polynomial proof of the uniform Barta lower bound."""
from fractions import Fraction as Q
from math import comb

class Poly(dict):
    def __add__(self,other):
        out=Poly(self)
        for key,x in aspoly(other).items():
            out[key]=out.get(key,0)+x
        return out
    __radd__=__add__
    def __neg__(self): return self*(-1)
    def __sub__(self,other):return self+-other
    def __rsub__(self,other):return other+-self
    def __mul__(self,other):
        out=Poly()
        for (i,j),x in self.items():
            for (a,b),y in aspoly(other).items():
                key=i+a,j+b
                out[key]=out.get(key,0)+x*y
        return out
    __rmul__=__mul__
    def __pow__(self,n):
        out=aspoly(1)
        for _ in range(n):
            out*=self
        return out
    def dt(self):
        return Poly({(i-1,j):i*x for (i,j),x in self.items() if i})

def aspoly(x):
    return x if isinstance(x,Poly) else Poly({(0,0):Q(x)})

def row(*args):return Poly({(i,0):Q(x) for i,x in enumerate(args)})

t=row(0,1)
u=Poly({(0,1):Q(1)})
N=row(1000000,-39450,-1239258,420577,-162871)
D=row(1000000,4793897,4409199,-1746383,807846)
F=Q(1,1000)*(row(1000,2979,860,114,-10)+u*row(0,1200,3600,2800,-700))
A=N.dt()*D-N*D.dt()
H=Q(-1,29)*(6*A*D+4*t*(A.dt()*D-2*A*D.dt()))
q=Q(-2,29)*A*D
eps=Q(3,100000)
def test(target):
    B=N*D**2 + (5*eps*t-u)*D**3
    C=B+t*(A*D+Q(29,3)*eps*D**3)
    return (H+q-(target+Q(11,3)*eps)*D**3)*F-Q(1,29)*(12*C*F.dt()+8*t*B*F.dt().dt())

def bern(p):
    n=max(k[0] for k in p)
    m=max(k[1] for k in p)
    return [[sum(a*Q(comb(i,x),comb(n,x))*Q(comb(j,y),comb(m,y))
                 for (x,y),a in p.items() if x<=i and y<=j)
             for j in range(m+1)]for i in range(n+1)]

def split(rows):
    first=[];last=[]
    while rows:
        first.append(rows[0]);last.append(rows[-1])
        rows=[[(a+b)/2 for a,b in zip(x,y)] for x,y in zip(rows,rows[1:])]
    return first,last[::-1]
def certify(rows,l=0):
    v=min(map(min,rows))
    if v>0:return (1,v)
    if l>=22 or min(a[b] for a in [rows[0],rows[-1]] for b in (0,-1))<=0:
        raise ArithmeticError("nonpositive corner or exhausted")
    x,y=split(list(zip(*rows)))
    a,b=certify(x,l+1)
    c,d=certify(y,l+1)
    return a+c,min(b,d)

def recalled():
    # H = -D^3 Delta(Y), q = -2D^3 Y'/29 in the coefficient code.
    d=Q(12,10**6)
    ip=d*(H+D**3*(d/4))*D**3
    iq=H**2-N**5*D
    corner=Q(1,500)
    at_one=lambda p: sum(p.values())
    if at_one(N+corner*D)>=0: raise ArithmeticError("surface")
    cut=(Q(7,50)*D**3-H-q)*(1+4*t)+Q(48,29)*(N*D**2+t*A*D)
    a=Q(1,1000)*row(1000,890,160,25)
    b=Q(1,1000)*row(640,800)
    c=Q(37,100)
    g=a*D**2-b*u*N*D+c*u**2*N**2
    gt=a.dt()*D-b.dt()*u*N
    diff=b*(Q(2,7)-u)*N*D+c*(u**2-Q(8,63))*N**2
    v=((1-u)*N*D+t*A)
    r=(q-Q(8,125)*D**3)*g+H*diff-50*eps*D**5
    r-=Q(12,29)*v*gt*D**2+Q(8,29)*t*(1-u)*N*a.dt().dt()*D**4
    return [('decrease',-A),('profile',D-8*t*N),('plus',ip+iq),('minus',ip-iq),('cutoff',cut),('coupled',r)]

def check():
    target=Q(987,10000)+Q(695,1000)*u+Q(1,2)*u**2
    for name,p in recalled()+[('denominator',D),('field',F),('slope',F.dt()),('convexity',F.dt().dt()),('orbit',test(target))]:
        tab=bern(p)
        if name=='orbit':
            val=lambda p:sum(a*Q(1,2)**i for (i,j),a in p.items())
            if val(N)/val(D)+5*eps>=Q(1,4): raise ArithmeticError("bad half-strip")
            lo,hi=split(tab)
            small=split(split(list(zip(*hi)))[0])[0]
            q1,v1=certify(lo)
            q2,v2=certify(small)
            count,minimum=q1+q2,min(v1,v2)
        else:
            count,minimum=certify(tab)
        print(name,len(tab)-1,len(tab[0])-1,'rectangles',count,'minimum positive')
    try:certify(bern(test(target+Q(1,100))))
    except ArithmeticError:print("Overstated frequency bound rejected.")
    else:raise RuntimeError("missing rejection")
if __name__=='__main__': check()
