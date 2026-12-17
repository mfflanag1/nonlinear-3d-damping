"""Nonlinear six-dimensional stress test of the mixed boundary argument."""
import numpy as np
from scipy.linalg import block_diag

k=.18
angle=.29
def rot(t):
    return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
L=block_diag(np.diag([np.exp(-k),np.exp(k)]),rot(angle),rot(angle))
Yinv=np.linalg.inv(L[1:,1:])
J=np.kron(np.eye(3),np.array([[0.,1.],[-1.,0.]]))
b=np.array([.92,-.35,.41,-.51,.18,.22])
kick=L@J@b*.045
def source(X,t):
    t=np.asarray(t)
    # A center forcing at resonance, plus a hyperbolic component.
    w=np.stack([.1+0*t,.2+0*t,np.cos(t*angle),np.sin(t*angle),
                .3*np.cos(t*angle),.3*np.sin(t*angle)],axis=-1)
    return np.outer((X@b)**2,kick)+.003*w/(1+t[:,None])**2


def solve(x0,yN,N):
    # Picard with the whole linear block inverted on each iteration.
    X=np.zeros((N+1,6))
    X[0,0]=x0
    X[-1,1:]=yN
    t=np.arange(N)
    for _ in range(50):
        before=X.copy()
        U=source(X[:-1],t)
        for j in range(N):
            X[j+1,0]=L[0,0]*X[j,0]+U[j,0]
        for j in range(N-1,-1,-1):
            X[j,1:]=Yinv@(X[j+1,1:]-U[j,1:])
        if np.max(abs(X-before))<1.e-16: break
    residual=X[1:]-X[:-1]@L.T-source(X[:-1],t)
    assert np.max(abs(residual))<2.e-15 and np.max(abs(X))<.2
    return X


def main():
    rng=np.random.default_rng(721)
    for N in (24,48,80,104):
        widths=[]
        errors=[]
        center=solve(0.,np.zeros(5),N)
        h=np.max(np.linalg.norm(center,axis=1)*(1+np.arange(N+1)))
        assert h<.02
        for _ in range(8):
            q=.008*np.exp(-.024*N)*rng.uniform(-1.,1.,5)
            A,B=[solve(x,q,N) for x in (0.,.11)]
            width=abs(A[-1,0]-B[-1,0])
            widths.append(-np.log(width/.11)/N)
            assert np.linalg.norm(A[0]-B[0])>.109
            # Forward propagation of both solutions agrees with the boundary match.
            for X in (A,B):
                v=X[0]
                for j in range(N):
                    v=L@v+source(v,np.array([j]))[0]
                errors.append(max(abs(v-X[-1])))
        assert max(errors)<1.e-7 and max(abs(np.array(widths)-k))<.002
        print(f"N {N}, width exponents {min(widths):.6f} to {max(widths):.6f}, "
              f"weighted tail {h:.4e}, forward error {max(errors):.1e}")
    # Dropping the boundary constraint on the unstable and center directions.
    A=solve(0.,np.zeros(5),24)
    v=A[0].copy()
    v[0]=.11
    for j in range(24):
        v=L@v+source(v,np.array([j]))[0]
    error=np.linalg.norm(v-A[-1])
    assert error>.02 and error>10*.11*np.exp(-24*k)
    print(f"same initial transverse coordinates, missed terminal fiber by {error:.5f}")
    print("PASS six-dimensional mixed boundaries with resonant inverse-square forcing")


if __name__=="__main__":
    main()
