"""Local radial refinement. Same stellar and occupation model as radial.
Resolve every radial hat intersected by a source or passive probe.
Use the tridiagonal local inverse and the finite-rank polarization identity.
"""
from radial import star, hats, orbit, circular, gauss, beta, eval_legendre
import numpy as np
from numpy import pi
from scipy.linalg import solveh_banded,eigh,solve
from scipy.sparse import csr_matrix
from scipy.optimize import brentq
from functools import lru_cache


def local(k,panels,order,quadrature=3,coarse=440,occ_angles=144,sub=6,r0=.265):
    U,R=star(k)
    grid=R*np.linspace(0.,1.,coarse+1)**1.45
    # Replace full bands to avoid arbitrarily small overlapping cells.
    for radius in (r0,r0*2,r0*6):
        a,b=.91*radius,1.09*radius
        grid=np.r_[grid[grid<a],np.linspace(a,b,panels+1),grid[grid>b]]
    cells=len(grid)-1
    dx=np.diff(grid)
    assert np.all(dx>1.e-9)
    # Lower symmetric band, row 0 diagonal, row 1 lower neighbor.
    grad,ang,loc=np.zeros((3,2,cells))
    for x,w in zip(*gauss(8)):
        r=grid[:-1]+x*dx
        P=r*r*(k+1.5)*np.maximum(0,1-U(r))**(k+.5)
        g=w*r*r/dx
        term=w*dx
        for A,B,D in [(grad,g,-g),(ang,term*x*x,term*x*(1-x)),(loc,P*term*x*x,P*term*x*(1-x))]:
            A[0]+=B
            A[1,:-1]+=D[1:]
        grad[0,:-1]+=g[1:]
        ang[0,:-1]+=(term*(1-x)**2)[1:]
        loc[0,:-1]+=(P*term*(1-x)**2)[1:]
    angles=gauss(occ_angles,0.,pi)
    av,weights=[],[]
    for E,we in zip(*gauss(order)):
        rc=circular(U,R,E)
        jc=np.sqrt(rc**3*U(rc,1))
        pd=k*(1-E)**(k-1)/(16*pi*pi*np.sqrt(2)*beta(1.5,k+1))
        for f,wf in zip(*gauss(order)):
            j=f*jc
            r,p,t=orbit(U,R,E,j,rc,angles)
            av.append(hats(grid,r,p))
            weights.append(8*pi**2*j*t*jc*we*wf*pd)
    massratio=sum(weights)/(loc[0].sum()+2*loc[1].sum())
    assert abs(massratio-1)<.004
    P=np.array(av)*np.sqrt(weights)[:,None]
    Ps=csr_matrix(P)
    xg,wg=gauss(sub)
    def row(radius,u,v):
        rc=radius*(1+.015*u)
        E=U(rc)+rc*U(rc,1)/2
        j=np.sqrt(rc**3*U(rc,1))*(.997+.002*v)
        def turn(r):return 2*(E-U(r))*r*r-j*j
        a=brentq(turn,0,rc,xtol=2.e-15)
        d=brentq(turn,rc,R,xtol=2.e-15)
        return turns(a,d,E,j)
    def turns(a,d,E,j):
        def turn(r):return 2*(E-U(r))*r*r-j*j
        inside=grid[(grid>a)&(grid<d)]
        assert len(inside)>=3
        t=np.r_[0.,np.arccos(np.clip(1-2*(inside-a)/(d-a),-1,1)),pi]
        span=np.diff(t)[:,None]
        y=(t[:-1,None]+xg*span).ravel()
        r=a+(d-a)*np.sin(y/2)**2
        rad=turn(r)
        for root,dr in [(a,(d-a)*np.sin(y/2)**2),(d,-(d-a)*np.cos(y/2)**2)]:
            near=np.abs(dr)<2.e-5
            w=dr[near]
            slope=U(root,1)+w*(U(root,2)/2+w*U(root,3)/6)
            rad[near]=2*w*((E-U(root))*(r[near]+root)-slope*r[near]**2)
        assert np.min(rad)>0
        pr=np.sin(y)*(span*wg).ravel()*r/np.sqrt(rad)
        return hats(grid,r,pr/pr.sum()),j
    nodes,w=gauss(quadrature,-1.,1.)
    w*=np.exp(-1/(1-nodes**2))
    w/=w.sum()
    probs=np.outer(w,w).ravel()
    dirs=np.kron(np.eye(3),probs).T
    result=[row(radius,u,v) for radius in (r0,2*r0,6*r0) for u in nodes for v in nodes]
    av,j=map(np.array,zip(*result))
    @lru_cache(None)
    def pot(l):
        B=(grad+l*(l+1)*ang-loc)/eval_legendre(l,0.)**2
        B[0,-1]+=(l+1)*R/eval_legendre(l,0.)**2
        x=solveh_banded(B,np.vstack([av,P]).T,lower=True)
        Y,Z=x[:,:len(j)],x[:,len(j):]
        system=np.eye(len(P))+Ps@Z
        y=Y-Z@solve(system,Ps@Y,assume_a='pos')
        res=B[0,:,None]*y+Ps.T@(Ps@y)-av.T
        res[:-1]+=B[1,:-1,None]*y[1:]
        res[1:]+=B[1,:-1,None]*y[:-1]
        assert np.max(abs(res))<2.e-9
        return y
    @lru_cache(None)
    def K(l):
        return av@pot(l)
    d,V=eigh(K(2))
    assert d.min()>-1.e-10
    A=V*np.sqrt(np.maximum(d,0.))
    M=(j*j)@dirs
    def weights(a):
        return dirs@np.array([-1,2*a,(M[0]-2*a*M[1])/M[2]])
    def eig(a):return eigh(A.T@(weights(a)[:,None]*A))
    def tuning(a):
        s=eig(a)[0]
        return s[0]+s[-1]
    a=brentq(tuning,.5,1.5,xtol=2.e-14)
    b=weights(a)
    e,v=eig(a)
    lam=e[-1]
    x,y=(A@v[:,[-1,0]]).T
    ctr=quadrature**2//2
    x*=j[ctr]/x[ctr+quadrature**2]
    y*=j[ctr]/y[ctr]
    assert max(abs(K(2)@(b*x)-lam*x))<1.e-12
    assert max(abs(K(2)@(b*y)+lam*y))<1.e-12
    assert abs((j*j)@b)<1.e-12
    def observers(points):
        rows,js=map(np.array,zip(*(row(r0,u,v) for u,v in points)))
        @lru_cache(None)
        def obs(l):return rows@pot(l)
        return obs,js
    def shifted(s):
        rows=[]
        for radius in (r0,2*r0,6*r0):
            for u in nodes:
                for v in nodes:
                    rc=radius*(1+.015*u)
                    E=U(rc)+rc*U(rc,1)/2
                    jc=np.sqrt(rc**3*U(rc,1))*(.997+.002*v)
                    def f(r):return 2*(E-U(r))*r*r-jc*jc
                    a=brentq(f,0,rc,xtol=2.e-15)*np.exp(s)
                    d=brentq(f,rc,R,xtol=2.e-15)*np.exp(s)
                    j2=2*(U(d)-U(a))*a*a*d*d/(d*d-a*a)
                    rows.append(turns(a,d,U(a)+j2/(2*a*a),np.sqrt(j2)))
        P,js=map(np.array,zip(*rows))
        @lru_cache(None)
        def obs(l):return P@pot(l)
        return obs,js
    K.shifted=shifted
    K.observers=observers
    return K,b,j,lam,x,y,dirs
