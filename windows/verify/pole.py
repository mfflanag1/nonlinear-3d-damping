"""Check the sharp free resolvent power on a turning ray by direct
one-period Laplace quadrature and finite differences in its scale."""
from star import Star,gauss
import numpy as np
def run(k,y):
    s=Star(k)
    def info(R):
        a=R*y
        b=R*(1-y)
        e,l=s.constants(a,b)
        N=240
        phi=(np.arange(N)+.5)*np.pi/N
        r2=a[:,None]+(b-a)[:,None]*np.sin(phi/2)**2
        u=s.U(np.sqrt(r2.ravel())).reshape(r2.shape)
        D=2*r2*(e[:,None]-u)-l[:,None]
        assert np.min(D)>0
        dt=np.pi/(4*N)*(b-a)[:,None]*np.sin(phi)/np.sqrt(D)
        dt=np.hstack([dt,dt[:,::-1]])
        r2=np.hstack([r2,r2[:,::-1]])
        time=dt.cumsum(axis=1)-dt*.5
        T=dt.sum(axis=1)
        return T,time,dt*(-1/np.sqrt(.14+r2))
    R0=.37
    h=1e-6
    T,t,Vdt=info(np.array([R0-h,R0,R0+h]))
    tau=2*np.pi/T[1]
    dom=abs(2*np.pi*(1/T[0]-1/T[2])/(2*h))
    V1=abs(np.dot(np.exp(-1j*tau*t[1]),Vdt[1]))/T[1]
    ref=np.pi/2*dom*V1**2
    S=.109*dom
    ratios=[]
    for eta in [S/3,S/20,S/120,S/480]:
        x,w=gauss(18)
        a=.109*2.**np.arange(-13,1)
        grids=R0+np.r_[-a[::-1],0,a]
        d=np.diff(grids)[:,None]*.5
        R=(grids[:-1,None]+d*(1+x)).ravel()
        q=(d*w).ravel()
        def resolvent(R):
            T,t,Vdt=info(R)
            z=eta+1j*tau
            lap=(np.exp(-z*t)*Vdt).sum(axis=1)
            return lap/(-np.expm1(-z*T)),lap
        f0,w0=resolvent(R-h)
        f1,w1=resolvent(R+h)
        norm2=np.dot(q,abs((f1-f0)/(2*h))**2)
        ctrl=np.dot(q,abs((w1-w0)/(2*h))**2)
        ratios.append(norm2*eta**3/ref)
    print("k %.2f y %.3f ratios %s one-period %.3g"%
          (k,y," ".join("%.6f"%v for v in ratios),ctrl*eta**3/ref))
    assert abs(ratios[-1]-1)<.005 and ctrl/norm2<.001
for k,y in [(1.06,.021),(1.5,.28),(2.45,.4)]:
    run(k,y)
print("PASS resonant derivative asymptote and truncated-period negative control.")

