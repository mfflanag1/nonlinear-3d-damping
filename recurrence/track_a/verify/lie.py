"""Finite Lie transform with exact rational coefficients and actual oscillators.
Uses q=x+i v, p=x-i v, tau=exp(i theta), {q,p}=-2i. Generators are -i times
real-coefficient polynomials. The final check uses the ORIGINAL equations.
"""
from fractions import Fraction as Q
from math import factorial,comb
import numpy as np
from scipy.integrate import solve_ivp
if not __debug__:raise RuntimeError("enable assertions")
r=5
lam=Q(1,13)
def add(f,g,c=1):
    a=f.copy()
    for key,val in g.items():
        v=a.get(key,0)+val*c
        if v:a[key]=v
        else:a.pop(key,None)
    return a
def basic(f,s):
    # Bracket with -i s. Last index is auxiliary action power 0 or 1.
    a={}
    for (i,j,k,t),u in f.items():
        for (m,n,l,_),v in s.items():
            if t:
                assert i==j==k==0
                a[m,n,l,0]=a.get((m,n,l,0),0)-u*v*l
            elif i*n!=j*m:
                h=(i+m-1,j+n-1,k+l,0)
                a[h]=a.get(h,0)-2*u*v*(i*n-j*m)
    return {h:v for h,v in a.items() if v}
def exp_action(series,s,j,sign):
    out=[t.copy() for t in series]
    for k,f in enumerate(series):
        term=f
        for n in range(1,(r-k)//j+1):
            term=basic(term,s)
            out[k+n*j]=add(out[k+n*j],term,Q(sign**n,factorial(n)))
    return out
def d(key):
    i,j,k,_=key
    return j-i+lam*k
def run():
    # Time harmonics 1 and 2, so a third-order mean really can occur.
    H0={(1,1,0,0):Q(1,2)}
    aux={(0,0,0,1):lam}
    V={(i,n-i,l,0):Q(comb(n,i),2**(n+1))
       for n in (2,3) for i in range(n+1) for l in (1-n,n-1)}
    H=[add(H0,aux),V]+[{} for _ in range(r-1)]
    E=[H0,V]+[{} for _ in range(r-1)]
    T=H.copy()
    gen=[]
    for j in range(1,r+1):
        S={k:v/d(k) for k,v in T[j].items() if k[2]}
        gen.append(S)
        T=exp_action(T,S,j,1)
        assert all(k[2]==0 for i in range(j+1) for k in T[i])
        if j>=2:assert len(T[j])>0
        print(f'order {j}: generator {len(S)}, retained mean {len(T[j])}')
    def inv(gens,sign):
        a=[aux]+[{} for _ in range(r)]
        for j in range(len(gens),0,-1):
            a=exp_action(a,gens[j-1],j,sign)
        return [add(x,y,-1) for x,y in zip(H,a)]
    def residual(I):
        return [add({k:v*d(k) for k,v in I[j].items() if d(k)},basic(I[j-1],V))
                for j in range(1,r+1)]+[basic(I[r],V)]
    I=inv(gen,-1)
    rem=residual(I)
    assert all(not a for a in rem[:r]) and rem[r]
    wrong=residual(inv(gen,1))
    assert wrong[0]
    miss=residual(inv(gen[:-1],-1))
    assert miss[r-1]
    print('terms of residual, true / reverse sign / last generator omitted')
    for a in (rem,wrong,miss):print(*map(len,a))
    # Independent check by integrating x,v. Short time, several amplitudes.
    def value(z,t,a):
        q=z[0]+1j*z[1]
        b=np.exp(1j*float(lam)*t)
        return sum(a**l*sum(float(c)*q**i*q.conjugate()**j*b**k
                              for (i,j,k,_),c in part.items()) for l,part in enumerate(I)).real
    z0=[.63,-.31]
    err=[]
    for a in [.08,.04,.02,.01]:
        def rhs(t,z):
            x,v=z
            return [v,-x-a*(2*x*np.cos(float(lam)*t)+3*x*x*np.cos(2*float(lam)*t))]
        sol=solve_ivp(rhs,(0.,1.1),z0,method='DOP853',rtol=5.e-14,atol=2.e-15,max_step=.02)
        assert sol.success
        err.append(abs(value(sol.y[:,-1],1.1,a)-value(z0,0.,a)))
    ratio=np.log2(np.array(err[:-1])/err[1:])
    print('actual drift',*(f'{v:.4e}' for v in err),'powers',*(f'{v:.4f}' for v in ratio))
    assert abs(ratio[-1]-6)<.15
    print('PASS exact cancellation through five, two failing controls and direct dynamics')
if __name__=='__main__':run()
