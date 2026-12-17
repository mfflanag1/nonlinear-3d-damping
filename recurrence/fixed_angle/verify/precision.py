"""Multiprecision check of the directly evolved 8-step map.
Freeze binary stellar matrix/launch inputs, rebuild angular products
by Legendre polynomial integration, use truncated power series in time.
No time remainder estimate is asserted for this convergence probe.
"""
from contextlib import redirect_stdout
from io import StringIO
import numpy as np
from flint import arb as R, acb as C, acb_poly as CP, arb_poly as RP, ctx
from maps import Trial,Map,alpha,T
from functools import lru_cache
from math import factorial


def solve(c,pieces,k,bits,angle,latitude):
    ctx.prec=bits
    @lru_cache(None)
    def L(i):
        if i<2: return RP([0]*i+[1])
        return (RP([0,2*i-1])*L(i-1)-(i-1)*L(i-2))*(R(1)/i)
    @lru_cache(None)
    def Y(i):
        m,l=c.basis[i]
        m,l=int(abs(m)),int(l)
        v=L(l)
        for _ in range(m):v=v.derivative()
        return v*RP([1,0,-1])**(m//2)*(R((2*l+1)*factorial(l-m))/factorial(l+m)).sqrt()

    modes=range(len(c.m))
    atoms=range(len(c.j))
    m=list(map(int,c.m))
    even=[i for i in modes if c.l[i]%2==0]
    # dimensionless time and signed harmonics. No use of Galerkin
    # quadrature for the angular triple coefficients.
    dt=R.pi()/(4*pieces)
    K={(i,j):[R(float(x)) for x in c.kernels[i,j]] for i in even for j in atoms}
    w=[[C(float(x)) for x in y] for y in c.seed]
    br=[]
    for l in modes:
        for a in modes:
            for b in even:
                if m[l]!=m[a]+m[b]:continue
                v=Y(l)*(m[a]*Y(a)*Y(b).derivative()-m[b]*Y(b)*Y(a).derivative())
                coef=sum((v[d]/(d+1) for d in range(0,v.length(),2)),R(0))
                if coef.abs_upper()<R('1e-20'):continue
                br.append((l,a,b,C(0,-coef*dt)))
    js=[1/R(float(x)) for x in c.j]
    def field(q):
        return {i:[sum((q[a][b]*K[i,j][b] for b in atoms),CP([])) for j in atoms]
                for i in even for a in (i,)}
    def segment(w):
        q=[[CP([a]) for a in row] for row in w]
        for deg in range(1,k+1):
            h=field(q)
            rhs=[[CP([]) for j in atoms] for i in modes]
            for l,a,b,g in br:
                for j in atoms:
                    rhs[l][j]+=(q[a][j]*h[b][j]).truncate(deg)*g
            q=[[rhs[l][j].integral()*js[j]+w[l][j] for j in atoms] for l in modes]
        hout={i:hrow[c.c]*js[c.c] for i,hrow in field(q).items()}
        return [[a(1).mid() for a in row] for row in q],hout
    cache=[]
    for _ in range(8*pieces):
        w,h=segment(w)
        cache.append(h)
    def path(p,z,h):
        phi,Z=RP([p]),RP([z])
        for deg in range(1,k+1):
            # exp(2 i phi), using a truncated exponential in the local time.
            offset=CP(phi-p)*C(0,2)
            e=CP([C(1)])
            for i in range(deg-1,0,-1):e=(offset*e).truncate(deg)*(R(1)/i)+1
            e*=C(0,2*p).exp()
            fp,fz=CP([]),CP([])
            for i in even:
                if m[i]<0:continue
                u=(h[i]*(e**(m[i]//2)).truncate(deg)).truncate(deg)
                fp+=(u*CP(Y(i)(Z).truncate(deg))).truncate(deg)*C(0,2*m[i])
                fz+=(u*CP(Y(i).derivative()(Z).truncate(deg))).truncate(deg)*2
            phi=RP([x.real for x in fz.coeffs()]).integral()*dt+p
            Z=RP([x.real for x in fp.coeffs()]).integral()*(-dt)+z
        return phi(1).mid(),Z(1).mid()

    phi,z=R(angle),R(latitude)
    for i in range(3):
        for h in cache:
            phi,z=path(phi,z,h)
        phi-=2*R.pi()/3
    return phi+2*R.pi()-R(angle),z-R(latitude)


if __name__=='__main__':
    with redirect_stdout(StringIO()):
        c=Trial(6,220,18,1)
    # Fixed probe, near the winding graph. Repeating the actual
    # computed map does not assume that the field is exactly periodic.
    p='0.2617993877991494'
    z='0.375'
    ref=Map(c,c.integrate(c.seed,8*T,rtol=5.e-14)).apply(float(p),float(z),'eight',tol=2.e-13)
    double=np.array([ref[0][0]-float(p),ref[1][0]-float(z)])
    print("DOP853",double)
    readings=[]
    for pieces,k,bits in [(3,13,100),(5,17,146),(6,21,188)]:
        a,b=solve(c,pieces,k,bits,p,z)
        print(f"pieces={pieces} degree={k} bits={bits}",a.str(23,radius=False),b.str(23,radius=False))
        readings.append((a,b))
    for i in range(2):
        assert abs(float(readings[-1][i])-double[i])<1.e-10
        assert abs(readings[-2][i]-readings[-1][i])<R('1e-11')
    print("PASS multiprecision time refinement on fixed discrete radial inputs")
