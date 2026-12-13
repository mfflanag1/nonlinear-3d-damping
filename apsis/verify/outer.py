"""Finite algebra for the outer derivative. No numerical evaluations."""
import sympy as S

s,t,d,x,j,i,B=S.symbols('s t d x j i B')
def positive(poly,*variables):
    c=S.Poly(poly,*variables).coeffs()
    if min(c)<=0:raise ArithmeticError(min(c))
    print('positive coefficients',len(c),min(c),max(c))

z=t*t
H=2/(d*(1+d))
K=d**(-3)
X=S.cancel((1-z*H)/(H-z*K))
A=z+2/H**2+2*z*X+X*X
T=2*z/((1+t)*(5+t))
R=S.factor(1+(1-t/d)/3-z*X*X/(A*T))
C=d*(1+d)
U=d*d*(C-2*z)
V=2*d**2-z*(1+d)
D=2*z*V**2+C**2*V**2+4*z*U*V+2*U**2
num=(4*d-t)*D-3*d*(1+t)*(5+t)*U**2
den=3*d*D
if S.cancel(num-den*R)!=0:raise ArithmeticError
for g in (num,den):
    G=S.Poly(g,d,t)
    a,b=G.degree(d),G.total_degree()
    if (a,b)!=(9,11):raise ArithmeticError
    # t=1/(1+x), d=(t+j)/(1+j)
    val=sum(c*(1+j*(1+x))**l*(1+j)**(a-l)*(1+x)**(b-l-m)
            for (l,m),c in G.terms())
    positive(val,x,j)

def phi(B):return 2*(B+2)/(3*B*(B+1)**2)
# Substitute v = sqrt(1+(B^2-1)y) in the defining integral for phi.
q=S.cancel(2*(B**2*(1-B**-3)/3-1+1/B)/(B**2-1)**2)
if S.cancel(q-phi(B))!=0:raise ArithmeticError
if S.cancel(S.diff(phi(B)*B,B)+2*(B+3)/(3*(B+1)**3))!=0:raise ArithmeticError
W=2*s*(1/s-1+z/2)**4
A0=(s*s-z)*W
A1=(s*s-z)**2*phi(s/t)*W
A2=A1*(1-t/s)
for idx,R in enumerate(((5+t)*(A1-T*(1-z)*A0)/z,(3*A2-(1-t)*A1)/z)):
    Q=S.Poly(S.cancel(R*s**8),s,domain=S.QQ[t])
    U=V=0
    primitive=0
    for (m,),c in Q.terms():
        k=m-7
        if k==0:
            V+=c
            primitive+=c*S.log(s)
        else:
            U+=c*(1-t**k)/k
            primitive+=c*s**k/k
    if S.cancel(S.diff(primitive,s)-R)!=0:raise ArithmeticError
    a,b=[S.Poly(S.cancel(g.subs(t,1-x)),x,domain=S.QQ) for g in (U,V)]
    n,m=a.degree(),b.degree()
    if (n,m)!=[(12,10),(13,12)][idx]:raise ArithmeticError
    print('moment',idx+1,'degrees',n,m)
    coeff=[a.nth(k)+sum(b.nth(l)/(k-l) for l in range(min(k,m+1))) for k in range(n+1)]
    print('leading',next((k,c) for k,c in enumerate(coeff) if c))
    positive(sum(c*j**k*(1+j)**(n-k) for k,c in enumerate(coeff)),j)
    tail=sum(b.nth(l)*S.prod(n+1+j-h for h in range(m+1) if h!=l) for l in range(m+1))
    positive(tail,j)
print('PASS rational target, kernel integral and both infinite series by finite algebra')
