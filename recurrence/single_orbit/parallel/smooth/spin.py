"""Anisotropic central spin linear closure. Adapts envelope/verify/cartesian.py."""
from itertools import combinations_with_replacement
from functools import lru_cache
import sympy as s
x=s.symbols('x:3')
v=s.symbols('v:3')
X=s.Matrix(x)
V=s.Matrix(v)
r2=X.dot(X)
v2=V.dot(V)
W=s.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
def mono(d):
    return [s.prod(x[h] for h in a) for a in combinations_with_replacement(range(3),d)]
def coeff(M,vs):
    columns=[]
    rows={}
    for j,f in enumerate(M):
        for i,p in enumerate(f):
            for m,c in s.Poly(p,*vs).terms():
                if c:
                    row=rows.setdefault((i,m),len(rows))
                    columns.append((row,j,c))
    return s.MutableSparseMatrix(len(rows),len(M),{(a,b):c for a,b,c in columns})
def lin(B,n):
    return sum((b*g for b,g in zip(B,n) if g),B[0]*0)
def ck(A):
    P=s.expand(sum(s.diff(V.dot(A*V),xi)*vi for xi,vi in zip(x,v)))
    a=s.Matrix([P.coeff(vi,3) for vi in v])
    return P-a.dot(V)*v2,a/2
def kernel(d):
    Z=s.zeros(3)
    cols=[(s.eye(3)[:,i]*m,Z) for i in range(3) for m in mono(d)]
    if d:
        ts=[s.diag(1,-1,0),s.diag(1,0,-1)]
        for i,j in [(0,1),(0,2),(1,2)]:
            T=s.zeros(3)
            T[i,j]=T[j,i]=1
            ts.append(T)
        cols.extend([(s.zeros(3,1),T*m) for T in ts for m in mono(d-1)])
    def L(b,T):
        D=b.jacobian(x)
        S=D+D.T+2*(T*W-W*T)
        R,p=ck(S)
        return [ck(T)[0],R]+(list(D-D.T)+[T[2,2]] if d==1 else []),p
    A,p=zip(*(L(*e) for e in cols))
    N=coeff(A,x+v).nullspace()
    print('kernel',d,len(cols),len(N),flush=True)
    bs,ts=zip(*cols)
    return [(d,lin(bs,n),lin(ts,n),lin(p,n)) for n in N]
K=sum([kernel(d) for d in range(6)],[])
@lru_cache(None)
def moment(alpha):
    if any(i%2 for i in alpha):return 0
    return s.prod(s.factorial2(i-1) for i in alpha)/s.factorial2(sum(alpha)+1)
def poly(f):return [(a,c) for a,c in s.Poly(f,*x).terms() if c]
def dot(a,b):
    return sum(c*d*moment(tuple(i+j for i,j in zip(m,n))) for m,c in a for n,d in b)
def harmonics(d):
    B=mono(d)
    A=coeff([[sum(s.diff(m,t,2) for t in x)] for m in B],x)
    return [poly(lin(B,N)) for N in A.nullspace()]
def jets(d,u,T,p):
    C=T*W-W*T
    g=(d+1)*u+2*u.jacobian(x).T*X-3*u.dot(X)*X-2*p+2*C*X
    return [(d-3,list(map(poly,g))),(d-2,list(map(poly,2*p)))]
J=[jets(*e) for e in K]
L=[[],[],[],[]]
for l in range(8):
    for Y in harmonics(l):
        for i in range(3):
            table=[[(e,dot(P[i],Y)) for e,P in entry] for entry in J]
            for j in range(4):
                if j==0 and l>=3:continue
                row=[sum(c*(s.ff(e,j)-(s.ff(-l-1,j) if l>=3 else 0)) for e,c in terms) for terms in table]
                if any(row):L[j].append(row)
for j in range(4):
    A=s.Matrix(sum(L[:j+1],[]))
    N=A.nullspace()
    print('jet',j,A.shape,len(N),flush=True)
for n in N:
    for i in range(1,4):
        print(lin([k[i] for k in K],n).applyfunc(s.factor))
