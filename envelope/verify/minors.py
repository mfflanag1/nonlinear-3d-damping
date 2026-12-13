"""Rebuild the five small spherical matrices by exact arithmetic.
For a separate derivation in Cartesian tensors see cartesian.py.
"""
import sympy as s
# (l,d,a,b,c) modes
modes={"0":[(0,1,1,0,0),(0,3,1,0,0)],"1":[(1,0,1,1,0),(1,2,1,0,0),(1,2,0,1,0),(1,4,1,-1,0)],"2":[(2,1,2,1,0),(2,3,2,-1,0)],"T1":[(1,1,0,0,1),(1,3,0,0,1)],"T2":[(2,2,0,0,1)]}
def trace(m):
    l,d,a,b,c=m
    h=l*(l+1)
    f=d*(d+1)-h
    div=(d+2)*a-h*b
    return s.Matrix([(f-2)*a+2*h*b+2*(d-1)*div, f*b+(2*a+2*div if l else 0),f*c])/5
def bio(m):
    l,d,a,b,c=m
    p=trace(m)
    G=s.Matrix([(3*d-2)*a,2*a+(d-1)*b if l else 0,(d-1)*c])-2*p
    return G,2*p
dets={"0":-900,"1":-311040,"2":-36000,"T1":-12,"T2":3}
for ky,rows in modes.items():
    for m in rows:print(m,list(trace(m)),[list(v) for v in bio(m)])
    D=[0] if ky=="0" else [2] if ky[0]=="T" else [0,1]
    M=[]
    for j in range(4):
        for i in D:
            row=[sum(V[i]*s.ff(m[1]-3+p,j) for p,V in enumerate(bio(m))) for m in rows]
            row+=[m[i+2]*s.ff(m[1],j) for m in rows]
            if ky=="2":row+=[(3 if i==0 else -1)*s.ff(-4,j)]
            M.append(row)
    A=s.Matrix(M)
    L=A.T.rref()[1]
    J=A.rref()[1]
    det=A.extract(L,J).det()
    print("block",ky,"pivot rows",tuple(n+1 for n in L),
          "columns",tuple(n+1 for n in J),"det",det)
    assert det==dets[ky]
    assert len(A.nullspace())==int(ky in ("1","T1"))
    if ky=="1":
        assert A*s.Matrix([0,-1,-2,0,4,0,0,0])==s.zeros(8,1)
    if ky=="0":
        assert A[:3,:].rank()==3
print("PASS five minors, dipole survivor and missing-third-jet control.")
