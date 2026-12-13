"""Cartesian check via the full tensor kernel, exact sphere integration
and componentwise scalar exterior harmonics. This uses weaker exterior
constraints than requiring a harmonic gradient. No vector harmonic basis.
"""
import sympy as s
import itertools
x=s.symbols('x:3')
v=s.symbols('v:3')
X=s.Matrix(x)
V=s.Matrix(v)
r2=X.dot(X)
v2=V.dot(V)
def mono(d):
    return [s.prod(x[h] for h in a) for a in itertools.combinations_with_replacement(range(3),d)]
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
def kernel(d):
    B=[s.eye(3)[:,i]*m for i in range(3) for m in mono(d)]
    P=[(u.jacobian(x)*V).jacobian(x)*V for u in B]
    L=[s.expand(V.dot(p)) for p in P]
    traces=[s.Matrix([p.coeff(w,3) for w in v]) for p in L]
    A=coeff([[p-q.dot(V)*v2] for p,q in zip(L,traces)],x+v)
    N=A.nullspace()
    print(d,len(B),len(N))
    return [(sum((b*g for b,g in zip(B,n)),s.zeros(3,1)),sum((b*g for b,g in zip(traces,n)),s.zeros(3,1))) for n in N]
basis=[kernel(d) for d in range(6)]
assert [len(row) for row in basis]==[3,9,11,9,3,0]
K=sum(basis,[])


from functools import lru_cache
@lru_cache(None)
def moment(alpha):
    if any(i%2 for i in alpha):return 0
    return s.prod(s.factorial2(i-1) for i in alpha)/s.factorial2(sum(alpha)+1)
def shifts(alpha,beta):return tuple(i+j for i,j in zip(alpha,beta))
def poly(f):return [(a,c) for a,c in s.Poly(f,*x).terms() if c]
def dot(a,b):
    return sum(c*d*moment(shifts(m,n)) for m,c in a for n,d in b)
def harmonics(d):
    B=mono(d)
    A=coeff([[sum(s.diff(m,t,2) for t in x)] for m in B],x)
    return [poly(sum(b*n for b,n in zip(B,N))) for N in A.nullspace()]
def jets(U):
    u,p=U
    d=s.Poly(sum(u[i]*v[i] for i in range(3)),*x).total_degree()
    g=(d+1)*u+2*u.jacobian(x).T*X-3*u.dot(X)*X-2*p
    return [(d-3,list(map(poly,g))),(d-2,list(map(poly,2*p)))],[(d,list(map(poly,u)))]
J=list(map(jets,K))
J=[a for a,b in J]+[b for a,b in J]
L=[[],[],[],[]]
for l in range(7):
    for Y in harmonics(l):
        for i in range(3):
            table=[[(e,dot(P[i],Y)) for e,P in entry] for entry in J]
            for j in range(4):
                if j==0 and l>=3:continue
                row=[sum(c*(s.ff(e,j)-(s.ff(-l-1,j) if l>=3 else 0)) for e,c in terms) for terms in table]
                if any(row):L[j].append(row)

# Cartesian components of a decaying field with zero mass and dipole
# have no scalar harmonics below degree three.  Higher components decay
# with radial exponent -l-1.  Tables through six suffice by polynomials.
for j in range(4):
    A=s.Matrix(sum(L[:j+1],[]))
    N=A.nullspace()
    print("jet",j,"rows",A.rows,"columns",A.cols,"nullity",len(N))
    assert len(N)==[50,25,10,6][j]
def local_curl(u,p,w):
    # Interior at order one in the curl. F=-x+O(r^3), q=q0-r^2+O(r^4).
    # Here p has degree zero on the residual six dimensional kernel.
    assert not any(p.jacobian(x))
    H=w+(u.jacobian(x)+2*u.jacobian(x).T)*X+u+r2*p
    return [(s.diff(H[(i+2)%3],x[(i+1)%3])-
             s.diff(H[(i+1)%3],x[(i+2)%3])).expand() for i in range(3)]
res=[]
for f in N:
    u,p=[sum((entry[z]*g for entry,g in zip(K,f)),s.zeros(3,1)) for z in range(2)]
    w=sum((entry[0]*g for entry,g in zip(K,f[35:,:])),s.zeros(3,1))
    res.append((u,p,w))
C=coeff([local_curl(*r) for r in res],x)
print("interior curl rank",C.rank(),"remaining",len(C.nullspace()))
assert C.rank()==3
for n in C.nullspace():
    u,p,w=[sum((entry[z]*g for entry,g in zip(res,n)),s.zeros(3,1)) for z in range(3)]
    R=u.jacobian(x)
    assert u==R*X and R+R.T==s.zeros(3) and w==s.zeros(3,1)
print("PASS exact Cartesian kernel, discarded-jet control and interior curl.")
