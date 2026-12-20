"""Finite label checks of the necessary coefficient identities. No converse inferred."""
import sympy as S
x=S.symbols('x')
def scaled(l):
    return S.diff(S.legendre(l,x),x)
for l in range(2,16,2):
    # Associated Legendre order 1, with the common square root cancelled
    assert S.expand((2*l+1)*x*scaled(l)-l*scaled(l+1)-(l+1)*scaled(l-1))==0
    print("degree 2 x",l,"nonzero output degrees",l-1,l+1)
J=S.Matrix([1,2,3])
D=S.diag(*[1/j for j in J])
G={2:S.Matrix([[12,3,1],[3,9,2],[1,2,8]]),
   4:S.Matrix([[8,2,0],[2,7,1],[0,1,6]])/4}
basis=[S.eye(3)[:,i] for i in range(3)]
mul=lambda a,b:a.multiply_elementwise(b)
def image(l):
    vals=[D*(mul(a,G[l]*b)-mul(b,G[2]*a)) for a in basis for b in basis]
    return S.Matrix.hstack(*vals)
assert image(2).rank()==2 and image(2).T*J==S.zeros(9,1)
assert image(4).rank()==3
def residual(l,a,b,K):
    m=S.diag(4,-1,2)
    M=m+3*G[2]
    N=m+3*G[l]
    return D*(mul(M*a,G[l]*b)-mul(N*b,G[2]*a))-K*D*(mul(a,G[l]*b)-mul(b,G[2]*a))
for a in basis:
    for b in basis:
        for l in G:
            assert residual(l,a,b,S.diag(4,-1,2))==S.zeros(3,1)
        assert residual(2,a,b,S.diag(4,-1,2)+J*J.T)==S.zeros(3,1)
assert residual(4,basis[0],basis[0],S.diag(4,-1,2)+J*J.T)!=S.zeros(3,1)
assert residual(2,basis[0],basis[1],S.diag(4,-1,3)+S.ones(3))!=S.zeros(3,1)
assert S.Matrix.hstack(*[S.diag(*mul(D*G[2]*a,D*G[2]*a)).diagonal().T for a in basis]).rank()==3
print("PASS equal-degree codimension one, mixed-degree full span, diagonal separation")
print("Rejected momentum correction on mixed range and nonlocal odd block")
