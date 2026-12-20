"""Exploratory one-line feedback at k=1. This is separate from the sign certificate."""
import contextlib
import io
import json
import math
import pathlib
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
REFERENCE = HERE.parents[1] / "frontier_c_fgr_gamma_positive_v3" / "verify"

def coefficients(size):
    """Recompute the trial Galerkin data, with finite difference clock derivatives."""
    sys.path.insert(0, str(REFERENCE))
    import scout
    with contextlib.redirect_stdout(io.StringIO()):
        P, Z, c, bb, wt, t, _ = scout.solve(size, 44, 96, 32, 24)
    *_, outer, _, psi, xi = scout.orbitgrid(size, 44, 96)
    inner = t*outer
    gap = outer-inner
    _, _, L, U, _ = scout.turns(t, outer, xi)
    def M(a,b):
        return np.mean(scout.turns(a/b,b,xi)[4]**(-.5),axis=1)
    d=1.e-4
    ma=(M(inner+d,outer)-M(inner-d,outer))/(2*d)
    mb=(M(inner,outer+d)-M(inner,outer-d))/(2*d)
    nu=-scout.lam**3*(outer*mb/U-inner*ma/L)/gap
    A=P-1j*Z.T@(wt[:,None]*Z)
    Q=Z@np.linalg.solve(A, Z.T*wt[None,:])
    r=.30135*(bb+Z@np.linalg.solve(A,c+1j*Z.T@(wt*bb)))
    return [wt,nu,r.real,r.imag,Q.real,Q.imag]

def arrays(size,compare):
    source=HERE/f"principal{size}.json"
    data=[np.asarray(x) for x in json.loads(source.read_text())]
    if compare:
        for x,y in zip(data,coefficients(size)):
            np.testing.assert_allclose(x,y,atol=1.e-6,rtol=1.e-6)
    wt,nu,re,im,qr,qi=data
    return wt,nu,re+1j*im,qr+1j*qi

def run(data, h, modes, width, end, polarity=1., clock=True):
    wt,nu,r,Q=data
    scale=np.sqrt(2*np.max(np.abs(nu*r)))
    twist=nu/scale**2 if clock else 0*nu
    G=wt@np.abs(r)**2
    d5=wt@(nu**2*(r.real**4-r.imag**4))
    count=int(round(end/h))
    work=np.zeros(count+1)
    slope=np.ones(count+1)
    top=int(round(width/h))
    eta=h*np.arange(-top,top+1)
    freq=np.rint(np.fft.fftfreq(modes)*modes).astype(int)
    phase=np.exp(2j*math.pi*np.arange(modes)/modes)
    f=np.zeros((len(wt),2*top+1,modes),complex)
    # f is in Fourier coordinates for y and angle. A kick acts in physical angle.
    # The incoming first harmonic at eta=0 contains only the nonlinear return.
    j=np.arange(len(eta))[:,None]+freq
    pick=np.clip(j,0,len(eta)-1)*modes+np.arange(modes)
    allowed=((0<=j)&(j<len(eta))&(np.abs(freq)<modes//3))
    cost=0.
    for k in range(count):
        M=f[:,top,1].copy()
        q=r-polarity*(Q@M)/np.pi
        slope[k]=1.-np.imag((wt*r)@M)/(np.pi*G)
        if k:
            work[k]=work[k-1]+.5*h*(slope[k]+slope[k-1])
        grad=-2*(q[:,None]*phase).imag
        z=np.exp(1j*h*eta[None,:,None]*(twist[:,None]*grad)[:,None,:])
        f=np.fft.fft(np.fft.ifft(f,axis=2)*z,axis=2)
        f[:,top,1] += -2j*np.pi*q
        f[:,top,-1] += 2j*np.pi*q.conj()
        f=np.take(f.reshape(len(wt),-1),pick,axis=1)*allowed
        if k+1==round(3/h):
            cost=h*(wt@np.sum(abs(f)**2,axis=(1,2)))/(8*np.pi**2*G)
    slope[-1]=1.-np.imag((wt*r)@f[:,top,1])/(np.pi*G)
    work[-1]=work[-2]+.5*h*(slope[-2]+slope[-1])
    return scale,G,d5,work,slope,cost

def require(v, why):
    if not v:
        raise SystemExit("FAIL "+why)

def check_grid(size,h,modes,width,target,compare):
    data=arrays(size,compare)
    scale,G,D,w,slope,cost=run(data,h,modes,width,24)
    vals=w[::round(3/h)]
    n=round(3/h)
    check=h*sum(slope[:n])
    print(f"{size:2d} {h:.3f} {modes:2d} {width:2d}   "+" ".join(f"{x:.3f}" for x in vals[1:]))
    print(f"  scale {scale:.5f} G {G:.6f} D5 {D:.8f} Parseval {cost:.6f} vs work {check:.6f}")
    require(abs(check-cost)<.002 and D<0, "early work cross-check")
    require(np.max(np.abs(vals[1:]-target))<.002, "reference work samples")
    require(vals[3]>vals[4]+2.9 and vals[6]>vals[4]+3.9, "turn and regrowth")
    if size==16:
        _,_,_,bad,_,_=run(data,h,modes,width,6,clock=False)
        require(abs(bad[-1]-6)<1.e-8 and abs(bad[-1]-vals[2])>.8,"zero twist mutant")
        _,_,_,bad,_,_=run(data,h,modes,width,6,polarity=-1.)
        require(abs(bad[-1]-vals[2])>.3, "reversed feedback mutant")
        require(abs(check-2*cost)>.1,"double Parseval mutant")
        wt,nu,r,Q=data
        require(np.linalg.norm((np.eye(size)+2j*Q)@r.conjugate()-r)<1.e-8,
                "real-source identity")
        require(np.linalg.norm((np.eye(size)-2j*Q)@r.conjugate()-r)>.1,
                "reversed outgoing mutant")

if __name__=="__main__":
    require(sys.argv[1:] in ([],["--compare"]),"arguments")
    compare=bool(sys.argv[1:])
    print("Exploratory k=1. Only p=2. Costs at scaled times 3,6,...,24.")
    check_grid(16,.1,24,10,[3.097,7.041,7.800,4.724,6.573,9.052,7.210,8.264],compare)
    check_grid(24,.075,36,12,[3.093,7.048,7.903,4.901,6.633,9.161,7.226,8.596],compare)
    check_grid(24,.05,48,16,[3.091,7.049,7.932,4.921,6.655,9.186,7.179,8.759],False)
    print("PASS finite work, two quadratures, three grids, four rejected mutations")

