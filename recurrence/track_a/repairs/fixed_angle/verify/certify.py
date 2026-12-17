"""Rigorous arithmetic for the two inner populations and two lifted paths.

This verifier imports no generator or dynamics code. All numerical inputs
are finite decimal coefficients under data/. Run without -O.
"""
import json
import os
from math import factorial, comb
from functools import lru_cache
from pathlib import Path
import flint
from flint import arb as R, acb as C, arb_poly as RP, acb_poly as CP, ctx
if not __debug__:
    raise RuntimeError("checks must be enabled")
ctx.prec=int(os.environ.get('CERT_BITS','172'))
ctx.threads=1
alt=os.environ.get('NEG')=='1'
D=Path(__file__).resolve().parent/('second' if alt else 'data')
pop=json.loads((D/'population.json').read_text())
L=pop['N']
K=pop['K']
assert L==28 and K==23
T=R.pi()/4
omega=(R(31)/32).sqrt()/20
initial={(l,m):[R(a),R(b)] for l,m,a,b in pop['initial']}
coeff={(l,m):[[C(R(a),R(b)) for a,b in u] for u in pair]
       for l,m,pair in pop['modes']}
assert all(0<=m<=l<=L and l>0 and m%2==0 and (2*l-m)%4==2
           for l,m in coeff)
assert all(len(u)==K+1 for row in coeff.values() for u in row)
assert all(a.imag==0 for (l,m),row in coeff.items() if m==0 for y in row for a in y)
assert set(initial)<=set(coeff)

def fnum(x):
    return f"{float(x):.5e}"


@lru_cache(None)
def legendre(l):
    if l==0: return RP([1])
    if l==1: return RP([0,1])
    return (RP([0,2*l-1])*legendre(l-1)-(l-1)*legendre(l-2))*(R(1)/l)


@lru_cache(None)
def Y(l,m):
    v=legendre(l)
    for k in range(m): v=v.derivative()
    return v*RP([1,0,-1])**(m//2)*(R((2*l+1)*factorial(l-m))/factorial(l+m)).sqrt()


@lru_cache(None)
def cheb(k):
    if k<2: return RP([0]*k+[1])
    return RP([0,2])*cheb(k-1)-cheb(k-2)


# q_i is the population divided by j_i |b_i|, h_i the potential
# divided by j_i lambda. Use |b|=(1,2), j=(1,4).
def field(l,vals):
    if l%2: return (C(0),C(0))
    a=-(R(comb(l,l//2))/(2**l))**2/((2*l+1)*omega)
    g=a/(2**(l+1))
    x,y=vals
    return a*x+8*g*y,(g/4)*x+a*y


def prep():
    q,h={},{}
    for (l,m),v in coeff.items():
        q[l,m]=[sum((CP(cheb(k))*w for k,w in enumerate(row)),CP([])) for row in v]
        h[l,m]=field(l,q[l,m]) if l%2==0 else [CP([]),CP([])]
    return q,h


q,h=prep()


def stats():
    # Time sup by coefficient sum of each Chebyshev expansion.
    grad=[R(0),R(0)]
    even,odd=[R(0),R(0)],[R(0),R(0)]
    strain=[R(0),R(0)]
    delta=[R(0),R(0)]
    for (l,m),v in coeff.items():
        for i in range(2):
            v0=q[l,m][i](C(-1))-initial.get((l,m),(0,0))[i]
            delta[i]+=(2 if m else 1)*v0.abs_upper()**2
            a=sum(x.abs_upper() for x in v[i])
            b=sum(field(l,xy)[i].abs_upper() for xy in zip(*v))
            if l==2:
                # |Y_22| = sqrt(15/8)(1-z^2)
                c=4*(R(15)/8).sqrt()
                # Degree-two sup from a uniform Chebyshev-polynomial
                # sample with the Markov derivative bound for each T_k.
                a=max(q[l,m][i](R(t)/128).abs_upper() for t in range(-128,129))
                a+=sum(k*k*t.abs_upper() for k,t in enumerate(v[i]))/256
                even[i]+=c*a
                grad[i]+=c*a
                strain[i]+=c*b
            else:
                term=(R(l*(l+1)*(2*l+1)*(2 if m else 1))/2).sqrt()*a
                grad[i]+=term
                if l%2==0: even[i]+=term
                if l%2 and l>1: odd[i]+=term
                strain[i]+=(R(l*(l+1)*(l*(l+1)-1)*(2*l+1)*(2 if m else 1))).sqrt()*b
    for i in range(2):
        print("population",i+1,"gradient",fnum(grad[i]),"strain",fnum(strain[i]),
              "initial L2",fnum(delta[i].sqrt()))
        print("  even gradient",fnum(even[i]),"odd above dipole",fnum(odd[i]))
    assert even[0]<R('.55') and even[1]<R('.14')
    assert odd[0]<R('.04') and odd[1]<R('.002')
    return grad,strain,delta


def mean_square(q=q,h=h,cross=False):
    # Integrate |q_t+q_phi h_z-q_z h_phi|^2 exactly using polynomial
    # quadrature in z,t and coefficient convolution in exp(2i phi).
    nz,nt=2*L+1,2*K+1
    zq=[R.legendre_p_root(nz,i,weight=True) for i in range(nz)]
    tq=[R.legendre_p_root(nt,i,weight=True) for i in range(nt)]
    total=[R(0),R(0)]
    keys=list(coeff)
    for ti,(x,wt) in enumerate(tq):
        U,V,Dq={},{},{}
        for k in keys:
            U[k]=[p(x) for p in q[k]]
            V[k]=[p(x) for p in h[k]]
            Dq[k]=[C(0),C(0)] if cross else [p.derivative()(x)*2/T for p in q[k]]
        for zi,(z,wz) in enumerate(zq):
            arrays=[[[C(0)]*(L+1) for j in range(5)] for i in range(2)]
            for k in keys:
                l,m=k
                b=Y(l,m)(z)
                db=Y(l,m).derivative()(z)
                ib=b*C(0,m)
                for i in range(2):
                    rows=arrays[i]
                    u,v=U[k][i],V[k][i]
                    j=(L+m)//2
                    rows[0][j]+=Dq[k][i]*b
                    rows[1][j]+=u*ib
                    rows[2][j]+=u*db
                    if l%2==0:
                        rows[3][j]+=v*ib
                        rows[4][j]+=v*db
            for i in range(2):
                for a in arrays[i]:
                    for j in range(L//2): a[j]=a[L-j].conjugate()
                ut,up,uz,vp,vz=map(CP,arrays[i])
                res=ut.left_shift(L//2)+up*vz-uz*vp
                total[i]+=wt*wz*sum(c.abs_upper()**2 for c in res.coeffs())/4
    for i in range(2):
        print("population",i+1,"space-time L2 residual",fnum(total[i].sqrt()))
    return total

def norm(p):
    return sum((x.abs_upper() for x in p.coeffs()), R(0))


def realpoly(p):
    return RP([x.real for x in p.coeffs()])


def piece(P,Z,first,last,half):
    assert norm(Z)<R('.90')
    # Enclose exp(i P) on [-1,1] by a polynomial plus a uniform disk.
    Q=P-P[0]
    radius=norm(Q)
    assert radius<R('.33')
    degree=16
    rem=radius**(degree+1)/factorial(degree+1)
    E=CP([C(1)/factorial(i) for i in range(degree+1)])(CP(Q)*C(0,1))*C(0,P[0]).exp()
    tau=CP([R(first+last)/half-1,R(last-first)/half])
    a=T*(last-first)/(2*half)
    Fp,Fz=CP([]),CP([])
    ep,ez=R(0),R(0)
    waves={m:E**m for m in range(2,L+1,4)}
    for l,m in coeff:
        if l%2: continue
        assert m in waves
        # H_z and H_phi, including conjugate modes
        radial=h[l,m][0](tau)
        U=radial*CP(Y(l,m)(Z))*C(0,2*m)
        V=radial*CP(Y(l,m).derivative()(Z))*2
        Fp+=U*waves[m]
        Fz+=V*waves[m]
        power_error=m*rem*(1+rem)**(m-1)
        ep+=norm(U)*power_error
        ez+=norm(V)*power_error
    p_error=norm(P.derivative()-realpoly(Fz)*a)+abs(a)*ez
    z_error=norm(Z.derivative()+realpoly(Fp)*a)+abs(a)*ep
    # Integral of spherical speed residual in normalized time.
    return 2*(p_error+z_error*3)


def path_checks():
    spec=json.loads((D/'paths.json').read_text())
    parts=spec['parts']
    assert parts==3 and len(spec['trials'])==2
    ends=[]
    for zs,segments in spec['trials']:
        z0=R(zs)
        phi0=R.pi()/12
        phi,z=phi0,z0
        defect=R(0)
        assert len(segments)==6*parts
        for k,(pcoef,zcoef) in enumerate(segments):
            P,Z=RP([R(x) for x in pcoef]),RP([R(x) for x in zcoef])
            assert P.degree()<=11 and Z.degree()<=11
            defect+=abs(P(-1)-phi)+3*abs(Z(-1)-z)
            i=k%(2*parts)
            first=i if i<parts else 2*parts-i
            last=first+(1 if i<parts else -1)
            defect+=piece(P,Z,first,last,parts)
            phi,z=P(1),Z(1)
            if last==parts: phi=2*R.pi()/3-phi
            if last==0: phi=-phi
        ends.append((z0,phi-phi0+2*R.pi(),z-z0,defect))
        print("reference",zs,"lifted angle",fnum(ends[-1][1]),"height",fnum(z-z0),
              "speed and jump bound",fnum(defect))
    return ends

def prove():
    print("python-flint",flint.__version__,"bits",ctx.prec)
    assert ctx.prec>=160
    grad,strain,delta=stats()
    assert grad[0]<R('1.28') and grad[1]<R('1.48')
    assert strain[0]<R('.77')
    assert all(d<R('1e-32') for d in delta)
    # Uniform height by addition formula. No imaginary zonal terms.
    for i in [0,1]:
        ub=sum((1 if m==0 else 2)*R(2*l+1).sqrt()*
               sum(x.abs_upper() for x in pair[i]) for (l,m),pair in coeff.items())
        ini=sum((1 if m==0 else 2)*R(2*l+1).sqrt()*
                abs(pair[i]) for (l,m),pair in initial.items())
        assert ub<3 and ini<2
    z=R('0.375','0.0351')
    slope=initial[1,0][0]*Y(1,0).derivative()(z)
    slope+=sum((1 if m==0 else 2)*abs(pair[0]*Y(l,m).derivative()(z))
               for (l,m),pair in initial.items() if l>1)
    assert slope<R('-.4')
    # Lower bound uses interval squares, never an upper endpoint.
    gap2=sum(8*(row[0](C(1))*C(0,R.pi()*m/3).exp()).imag**2
             for (l,m),row in q.items() if m>0)
    assert gap2>R('0.000132')**2
    print("reference terminal L2 defect",fnum(gap2.sqrt()))
    total=mean_square()
    assert all(a<R('1e-28') for a in total)
    # L2 stability and two input radii
    w=R('.12')
    bound=R(6).sqrt()/(20*omega)
    assert bound<R('2.49')
    assert bound*(R('.55')/2+R('.04')+w*R('1.28'))<R('1.2')
    assert bound*(R('.14')/2+R('.002')+R('1.48')/(32*w))<R('1.2')
    def xbound(e):
        return (R('1.22')*T).exp()*(e+R('1e-15')+T*((1+1/w)*R('1e-14')+R('1.28e-15')+R('1.48e-15')/w))
    broad=xbound(R('2e-5'))
    small=xbound(R('1e-12'))
    assert small<R('2.84e-12')
    assert gap2.sqrt()-2*broad>R('2e-5')
    print("two L2 propagation bounds",fnum(broad),fnum(small))
    # Cap split. Each height difference is at most 6.
    rho=R('1e-16')
    vel=R('1e-15')+R('1.1')*6/omega*(5*6*2*rho+R('1.8')*small*(2/rho).log().sqrt())
    print("true velocity error bound",fnum(vel))
    assert vel<R('1.2e-8')
    ends=path_checks()
    stretch=(R('.77')*6*T).exp()
    assert stretch<38
    for i,(z0,p,z,defect) in enumerate(ends):
        assert abs(z0-R('.37303238' if alt else '.37336048')-(-1 if i==0 else 1)*R('.000006'))<R('1e-30')
        assert p*(-1 if i else 1)>R('4e-6') and abs(p)<R('4.2e-6')
        if alt: assert R('.00061')<z and z<R('.00063')
        else: assert R('-.00070')<z and z<R('-.00068')
        assert defect<R('4.5e-8')
        distance=stretch*(defect+vel/R('.77'))
        print("spherical endpoint error bound",fnum(distance))
        assert distance<R('2.5e-6')
        assert R('1.2')*distance<R('4e-6')
        whole=distance+stretch*R('1.1')*R('6e-6')
        assert whole<R('.00026')
        signed_z=z if alt else -z
        assert signed_z-whole-R('6e-6')>R('.00034')
        assert signed_z+whole+R('6e-6')<R('.001')
    print("PASS full residual, terminal separation, path brackets, vertical gap")


if __name__=='__main__':
    prove()
