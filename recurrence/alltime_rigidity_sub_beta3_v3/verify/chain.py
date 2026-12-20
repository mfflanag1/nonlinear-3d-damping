"""Exact finite differentiation of denominator paths and phase separation."""
from fractions import Fraction as Q
from math import prod


def require(ok,name):
    if not ok:
        raise ValueError(name)


def denominator(depth,mutation=""):
    # D_l is represented by 1+x with formal multiplicities.
    # The new denominator is added before differentiating the whole test.
    paths={(2,):1}
    for level in range(1,depth+1):
        next_paths={}
        for old,weight in paths.items():
            powers=old+(1,)
            for j,multiplicity in enumerate(powers):
                if mutation=="older" and j!=level:
                    continue
                if mutation=="simple":
                    multiplicity=1
                key=powers[:j]+(powers[j]+1,)+powers[j+1:]
                next_paths[key]=next_paths.get(key,0)+multiplicity*weight
        paths=next_paths
        require(sum(paths.values())==prod(range(3,2*level+2,2)),"pole multiplicity")
        require(all(sum(p)==2+2*level for p in paths),"pole order")
    # Independent check at nonidentical affine factors via truncated Taylor jets.
    shifts=[Q(2+j,3+j) for j in range(depth+1)]
    slopes=[Q((-1)**j*(2*j+1),3) for j in range(depth+1)]
    shifts[0]=Q(1)
    expected=[(-1)**k*(k+1)*slopes[0]**k for k in range(depth+1)]
    for j in range(1,depth+1):
        inv=[(-slopes[j])**k/shifts[j]**(k+1) for k in range(len(expected))]
        # -d/dx acts on the accumulated product with a fresh simple factor.
        expected=[-k*sum(expected[i]*inv[k-i] for i in range(k+1))
                  for k in range(1,len(expected))]
    actual=Q(0)
    for powers,count in paths.items():
        terms=[slopes[j]**(p-(2 if j==0 else 1))/shifts[j]**p for j,p in enumerate(powers)]
        actual += count*prod(terms)
    require(actual==expected[0],"signed paths")
    return len(paths)


def truncation(bad=False):
    # All transitions have |sigma| <= P, with y=1 and chi=1 at the pole.
    # The exact resonant path n_l=lP, tau_l=-lP must stay in the sum.
    P=5
    old=0
    for l in range(1,65):
        m=l*P
        sigma=old+m
        tau=old-sigma
        require(abs(sigma)==P and tau+m==0,"resonant path")
        bound=P if bad else 2+l*P
        require(abs(m)<=bound,"resonant path lost")
        old=tau


def phase(bad=False):
    count=0
    for level in range(9):
        K=2**level
        for m in range(K,2*K):
            for sign in (-1,1):
                # Shift is pi/(2K). cos(angle) <= 0 on the modular middle half.
                angle=(sign*m*(4 if bad else 1))%(4*K)
                require(K<=angle<=3*K,"block phase gap")
                count+=1
    return count


def residual(bad=False):
    # Algebraic width residual for a unit harmonic at rational scalar values.
    for width in (Q(1,8),Q(5,3)):
        for g in (Q(7,3),Q(-4,9)):
            for D in (Q(2),Q(17,4)):
                source=D*g
                reconstructed=(source+(0 if bad else width*g))/(D+width)
                require(reconstructed==g,"width residual")


def jump(bad=False):
    for r in (Q(1,7),Q(3,2)):
        for m in (Q(-8,7),Q(0),Q(91)):
            # Signed difference of 1/(+/- r + i m), computed via exact real pairs.
            pos=(r/(r*r+m*m),-m/(r*r+m*m))
            neg=(-pos[0],pos[1])
            got=tuple(x+(1 if bad else -1)*y for x,y in zip(pos,neg))
            require(got==(2*r/(r*r+m*m),0),"jump sign")


print("Signed chain: depth 7,",denominator(7),"collected paths agree with independent Taylor jets.")
truncation()
residual()
jump()
print("Checked 64 resonant steps,",phase(),"signed phase indices, width residuals and jumps.")
for fn,reason in ((lambda:denominator(3,"older"),"pole multiplicity"),
                  (lambda:denominator(3,"simple"),"pole multiplicity"),
                  (lambda:truncation(True),"resonant path lost"),
                  (lambda:phase(True),"block phase gap"),
                  (lambda:residual(True),"width residual"),(lambda:jump(True),"jump sign")):
    try:
        fn()
    except ValueError as exc:
        require(str(exc)==reason,"wrong rejection")
    else:
        raise ValueError("control escaped "+reason)
print("Six controls rejected: old poles omitted, lost multiplicity, narrow angular range, phase, residual, jump.")

