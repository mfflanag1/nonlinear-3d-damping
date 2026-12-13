"""Second derivation, only standard-library rational arithmetic.
Differentiate along a barrier via second derivatives of log(p). Interpolate
from interior samples in the Bernstein basis. Check separate off-grid samples.
No multivariate expansion, symbolic algebra package, or first-pass inputs.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb


def face(x,a,d,upper):
    v=x+Q(1,2)
    K=Q(3,4)+x-a*x*x
    p=K/(v*v)
    h=3*(d-a)/x+(Q(3,4)-Q(4,5)*x/(1+2*x) if upper else -2)
    dx=x*(1+(1+a)*x)
    da=x*h
    ddx=dx*(1+2*(1+a)*x)+da*x*x
    dh=-3*da/x-3*(d-a)*dx/x**2
    if upper:
        dh-=Q(4,5)*dx/(1+2*x)**2
    dda=dx*h+x*dh
    dK=dx-2*a*x*dx-da*x*x
    ddK=ddx-2*a*(x*ddx+dx**2)-4*da*x*dx-dda*x*x
    lp=dK/K-2*dx/v
    llp=ddK/K-(dK/K)**2-2*ddx/v+2*(dx/v)**2
    W=v*(3-p)-lp
    residual=dx*(3-p)-v*p*lp-llp-W-W*W*(63*d+5)/200
    return 200*(1+2*x)**2*(4*K)*residual*K/x**3


def target(i,u,b,c):
    d=Q(5,9)+Q(40,63)*c
    hi=Q(7,5)
    if i<2:
        x=Q(4,5)*u
        a=hi*b+(d-x/2)*(1-b)*i
        return face(x,a,d,i)*(-1 if i==0 else 1)
    x=(4+u)/(5-5*u)
    a=(1-b)/(2*(1+x))+hi*b
    return (5-5*u)**5*(18-8*u)**4*face(x,a,d,True)


def basis(n,u):
    return [comb(n,j)*u**j*(1-u)**(n-j) for j in range(n+1)]


def inv(n):
    mat=[basis(n,Q(i+1,n+2))+[Q(i==j) for j in range(n+1)] for i in range(n+1)]
    for col in range(n+1):
        mat[col]=[v/mat[col][col] for v in mat[col]]
        for row in range(n+1):
            if row!=col:
                mat[row]=[b-mat[row][col]*a for a,b in zip(mat[col],mat[row])]
    return [v[n+1:] for v in mat]


def run(i,degree,wanted):
    def samples(t):
        return [Q(j+1,d+2) for j,d in zip(t,degree)]
    data={t:target(i,*samples(t)) for t in product(*(range(n+1) for n in degree))}
    for j,n in enumerate(degree):
        T=inv(n)
        data={t:sum(T[t[j]][k]*data[t[:j]+(k,)+t[j+1:]] for k in range(n+1)) for t in data}
    for l in range(1,8):
        w=(Q(l,13),Q(10-l,17),Q(l+2,11))
        A,B,C=[basis(n,u) for n,u in zip(degree,w)]
        if sum(A[r]*B[s]*C[t]*v for (r,s,t),v in data.items())!=target(i,*w):
            raise ArithmeticError('off-grid interpolation failed')
    result=min(data.values())
    if result<=0 or result!=wanted:
        raise ArithmeticError((i,result))
    print('box',i,'count',len(data),'minimum',result,'at',min(data,key=data.get))
    print('floors of row minima', [int(min(v for t,v in data.items() if t[0]==j)) for j in range(degree[0]+1)])


if __name__=='__main__':
    run(0,(5,4,3),Q(1982,3))
    run(1,(9,4,5),Q(25625,49))
    run(2,(9,4,3),Q(7350000000))
    print('PASS second rational derivation and 21 off-grid evaluations')

