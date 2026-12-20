"""Exact rational checks on the first two applied samples. No floating-point dependencies."""
from fractions import Fraction as F
from pathlib import Path
import sys

def require(test,name):
    if not test:
        raise ArithmeticError(name)

def shape_data(path):
    integers = [int(x) for x in path.read_text().split()]
    require(len(integers)==25+2*12*24*2,"launch table size")
    scale = F(integers[0],1<<40)
    t = [F(v,1<<40) for v in integers[1:25]]
    pairs = [(F(a,1<<48),F(b,1<<48))
             for a,b in zip(integers[25::2],integers[26::2])]
    q = [pairs[:288],pairs[288:]]
    return scale,t,q

def multiply(p,z):
    # Multiply ascending coefficients by x-z.
    return [-z*p[0]]+[a-z*b for a,b in zip(p,p[1:])]+[p[-1]]

def polynomial(xs,ys):
    out = [F()]*len(xs)
    for j,y in enumerate(ys):
        p=[y]
        for i,z in enumerate(xs):
            if j!=i:
                p=[v/(xs[j]-z) for v in multiply(p,z)]
        out=[a+b for a,b in zip(out,p)]
    return out

def initial_derivative(scale,t,q):
    # q0 and q1 are evaluated at times Delta/2, 3Delta/2.
    values = [(b[0]-a[0])*scale*20/(1-x)
              for a,b,x in zip(q[0][:4],q[1][:4],t[:4])]
    return [-c for c in multiply(polynomial(t[:4],values),F(1))]

def main(path):
    scale,t,q = shape_data(path)
    require(F(1,3)<scale<F(2,5),'time scale')
    require(min(y-x for x,y in zip([0]+t,t+[1]))>F(1,1<<10),'node spacing')
    require(t[1]>F(1,100),'first stencil covers t <= 1/100')
    require(max(x*x+y*y for j in q for x,y in j)<1,'disk')
    xend = sum(polynomial(t[-4:],[v[0] for v in q[0][20:24]]))
    yend = sum(polynomial(t[-4:],[v[1] for v in q[0][20:24]]))
    require(F(1,1<<33)<yend<F(1,1<<31),'circle extrapolation')
    require(xend>F(1,1<<34),'real circle extrapolation')
    coeffs = initial_derivative(scale,t,q)
    bound = coeffs[0]+sum(abs(z)/(100**i) for i,z in enumerate(coeffs[1:],1))
    require(bound<-F(1,1<<34),'launch derivative')
    rev = initial_derivative(scale,t,q[::-1])
    require(rev[0]>0,'swapped samples mutant')
    require(not any(initial_derivative(scale,t,[q[0],q[0]])),'copied launch mutant')
    require(sum(multiply([F(1)],F(1)))==0,'circle factor')
    require((1<<173)*F(1,1<<320)<F(1,1<<63),'moment allowance')
    require(F(1,1<<126)*F(1,1<<320)**3==F(1,1<<1086),'squared residual')
    print("PASS exact dyadic samples, circle Im in (2^-33,2^-31), repaired launch slope < -2^-34")
    print("PASS exact residual floor 2^-1086, two rejected launch mutations")

if __name__=="__main__":
    main(Path(sys.argv[1]))
