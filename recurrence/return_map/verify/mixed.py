"""Recompute the central jet using finite polynomial binomial expansion."""
import sympy as s
u,v,x,n=s.symbols('u v x n')
h=[s.S.One]
# Arrays of homogeneous pieces, including the constant. Exclude the
# constant from a power's multiplying polynomial.
def power(f,p,k):
    current=[s.S.One]+[s.S.Zero]*k
    out=current.copy()
    for j in range(1,k+1):
        current=[s.expand(sum(current[i-r]*f[r] for r in range(1,i+1))) for i in range(k+1)]
        out=[s.expand(g+s.expand_func(s.binomial(p,j))*a) for g,a in zip(out,current)]
    return out
for i in range(1,6):
    h.append(s.factor(-power(h,n,i-1)[-1]/(2*i*(2*i+1))))
print('h5',h[5])
# s=(u+v)/2+(v-u)*cos(angle)/2. Use even cosine moments.
y=(u+v+(v-u)*x)/2
D=[s.S.One]+[s.expand(h[j+1]/h[1]*sum(u**i*v**l*y**(j-i-l) for i in range(j+1)
                                     for l in range(j-i+1))) for j in range(1,5)]
G=power(D,-s.S.Half,4)
A=[s.expand(sum(g.coeff(x,2*i)*s.binomial(2*i,i)/4**i for i in range(3))) for g in G]
# Calculate T_u T_uv etc by cross-product, avoiding the logarithm series.
def cross(T):
    a=T.diff(u)
    return s.expand(a*a.diff(v,u)-a.diff(u)*a.diff(v))
def curvature(A):
    T=sum(A)
    b=T.diff(u)
    # Only linear and constant terms are needed for cross(T) and b^2.
    c=cross(T)
    origin={u:0,v:0}
    g=b.subs(origin)
    value=(g*(c.diff(u)-c.diff(v))-2*c*(b.diff(u)-b.diff(v))).subs(origin)
    return s.factor(value/g**3)
C=curvature(A)
print('mixed',C)
assert s.simplify(C-(12716009*n**3+41438000*n**2-187716000*n+205760000)/1877686272000)==0
print('shifted',s.expand(C.subs(n,n+s.Rational(5,2))))
assert all(x>0 for x in s.Poly(C.subs(n,n+s.Rational(5,2)),n).all_coeffs())
bad=curvature(A[:-1])
print('dropped fourth term at n=3',bad.subs(n,3),'correct',C.subs(n,3))
assert bad.subs(n,3)!=C.subs(n,3)
