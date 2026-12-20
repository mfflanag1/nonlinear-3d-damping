"""Transcription check for the rational identities in Section 5.

No ODE data, sampling, interval libraries or floating-point operations.
Use homogeneous polynomials to compute the Bernstein coordinates.
"""
from fractions import Fraction as F
from math import comb
class Poly(tuple):
    def __new__(cls,seq):
        l=[F(x) for x in seq]
        while len(l)>1 and l[-1]==0:
            l.pop()
        return super().__new__(cls,l)
    def __call__(self,x):
        y=0
        for u in reversed(self):
            y=x*y+u
        return y
    def __add__(self,q):
        if not isinstance(q,Poly):
            q=Poly([q])
        a=[F(0)]*max(len(self),len(q))
        for p in (self,q):
            for i,x in enumerate(p):a[i]+=x
        return Poly(a)
    __radd__=__add__
    def __neg__(self):
        return Poly(-x for x in self)
    def __sub__(self,q):
        return self+(-q)
    def __rsub__(self,q):
        return -self+q
    def __mul__(self,q):
        if not isinstance(q,Poly):
            return Poly(q*x for x in self)
        a=[F(0)]*(len(self)+len(q)-1)
        for i,x in enumerate(self):
            for j,y in enumerate(q):
                a[i+j]+=x*y
        return Poly(a)
    __rmul__=__mul__
    def __truediv__(self,d):
        return self*F(1,d)
    def __pow__(self,n):
        v=Poly([1])
        for _ in range(n):v=v*self
        return v
    def diff(self):
        return Poly([i*x for i,x in enumerate(self) if i] or [0])

def require(ok, what):
    if not ok:
        raise ValueError(what)

D=Poly([1000000,4793897,4409199,-1746383,807846])/10**6

class Form:
    """The exact expression num(t)/D(t)**power."""
    def __init__(self,p,power=0):
        self.num=p if isinstance(p,Poly) else Poly([p])
        self.power=power

    def clear(self,k):
        require(self.power<=k,"denominator degree")
        return self.num*(D**(k-self.power))

    def __add__(self,v):
        if not isinstance(v,Form):
            v=Form(v)
        d=max(v.power,self.power)
        return Form(self.clear(d)+v.clear(d),d)
    __radd__=__add__

    def __neg__(self):
        return Form(-self.num,self.power)

    def __sub__(self,v):
        return self+(-v)

    def __rsub__(self,v):
        return -self+v

    def __mul__(self,v):
        if not isinstance(v,Form):
            v=Form(v)
        return Form(self.num*v.num,self.power+v.power)
    __rmul__=__mul__

    def __truediv__(self,v):
        return self*F(1,v)

    def __pow__(self,k):
        return Form(self.num**k,self.power*k)

    def diff(self):
        if not self.power:
            return Form(self.num.diff())
        return Form(self.num.diff()*D-self.power*self.num*D.diff(),self.power+1)

def coeff(p,l,r):
    # (1+x)^n p((l+r*x)/(1+x)) has coefficients binom(n,i) b_i.
    n=len(p)-1
    a,b=Poly([l,r]),Poly([1,1])
    z=Poly([p[-1]])
    weight=Poly([1])
    for c in reversed(p[:-1]):
        weight=weight*b
        z=z*a+c*weight
    return [(z[j] if j<len(z) else F(0))/comb(n,j) for j in range(n+1)]

def table():
    t=Form(Poly([0,1]))
    Y=Form(Poly([1000000,-39450,-1239258,420577,-162871])/10**6,1)
    H=-(6*Y.diff()+4*t*Y.diff().diff())/29
    Q=-2*Y.diff()/29
    e=F(3,100000)
    d=F(12,10**6)
    require(-F(1,100)<Y.num(1)/D(1)<-F(1,500),"surface margin")
    def row(label,p,n,want,knots=(0,1)):
        require(len(p)==n+1,"degree "+label)
        data=[]
        for l,r in zip(knots,knots[1:]):
            terms=coeff(p,F(l),F(r))
            require(min(terms)>0,"nonpositive coefficient "+label)
            data.append((min(terms)*10**6//1,terms.index(min(terms))))
        require(data==want,"table mismatch "+label+" "+str(data))
        print(label,n," ".join(f"{int(u)}({j})" for u,j in data))

    row("D",D,4,[(1000000,0)])
    row("-Y'",(-Y.diff()).clear(2),6,[(4833347,0)])
    row("depth",(1-8*t*Y).clear(1),5,[(190038,2)])
    knots=(0,F(1,4),F(7,8),1)
    residual=H**2-Y**5
    allowance=d*(H+d/4)
    row("res+",(allowance+residual).clear(6),24,[(2,2),(225,0),(9,19)],knots)
    row("res-",(allowance-residual).clear(6),24,[(6,0),(210,3),(5,19)],knots)

    def orbit(f,z):
        return (H+Q-z)*f-(12*(Y+t*Y.diff())*f.diff()+8*t*Y*f.diff().diff())/29
    lo=orbit(1+F(29,10)*t+t*t,F(197,2000))
    hi=-orbit(1+4*t,F(7,50))
    row("orbital lower",lo.clear(3),14,[(2404,5),(433546,0)],(0,F(1,2),1))
    row("cutoff upper",hi.clear(3),13,[(41629,4)])
    f=1+3*t+F(5,2)*t*t
    t3=orbit(f,F(2,5))+(12*f.diff()+8*t*f.diff().diff())/87
    row("deep orbit",t3.clear(3),14,[(70788,3)],(0,F(2,5)))
    slope=(4*(12*(1+F(29,10)*t+t*t).diff()+16*t)/29
           -F(21,10)*(1+F(29,10)*t+t*t))
    require(slope.num(0)>0 and slope.num(1)>0 and slope.num[2]<0,"slope control")
    require(F(27,10)**5>141 and F(25,105)*(F(141,140)*5-1)==F(565,588),
            "exterior coercivity")
    e1,e2,v=F(2,7),F(8,63),F(20,441)
    A=Form(Poly([1000,890,160,25])/1000)
    B=Form(Poly([640,800])/1000)
    c=F(37,100)
    def coupled(x):
        u=x*Y
        g=A-B*u+c*u*u
        gt=A.diff()-B.diff()*u
        gtt=A.diff().diff()
        mean=A-B*e1*Y+c*e2*Y*Y
        return ((Q-F(8,125))*g+H*(g-mean)
                -(12*(Y-u+t*Y.diff())*gt+8*t*(Y-u)*gtt)/29-50*e)
    # Polarize the exact quadratic before Bernstein degree elevation.
    C,R,L=coupled(0),coupled(1),coupled(-1)
    want=[(35431,0),(7165,0),(2002,0),(19942,0),(56986,1)]
    for i in range(5):
        m=C+(R-L)*F(i,8)+(R+L-2*C)*F(i*(i-1),24)
        row(f"C{i}",m.clear(5),23,[want[i]])
    m2=(1+t-e1*Y)**2+v*Y**2
    bc=(Q-F(12,125))*m2+H*v*Y**2+24*t*Y/203
    row("B+",(F(2,5)+bc).clear(5),22,[(577203,0)])
    row("B-",(F(2,5)-bc).clear(5),22,[(222796,0)])
    m1=H*bc+e*(F(4,3)+12*H)
    m2=H*(H+Q-F(32,125))+e*(1+7*H)
    def flux(values,j):
        f=Form(Poly(values)/100000,j)
        require(f.num(1)==0,"terminal term")
        return F(5,2)*f+t*f.diff()
    z1=flux([7145,1334,17907,-208898,382897,-264757,64372],3)
    z2=flux([43164,40158,-138213,-372859,747704,-319954],4)
    row("trial",(z1-m1).clear(8),32,[(1020,0)])
    row("virial",(z2-m2).clear(6),24,[(1519,0)])
    require((z1-m1-H*F(1,100)).clear(8)(0)<0,"reinforced trial control")
    require(orbit(1+4*t,F(197,2000)).clear(3)(0)<0,"wrong orbit multiplier")
    require(min(coeff((allowance-residual).clear(6),0,1))<0,
            "global coefficient control")
    print("Rejected changed trial, swapped multiplier and unsplit residual certificate.")
    print("Exact polynomial transcription passed. No orbit samples.")

if __name__=="__main__":
    table()
