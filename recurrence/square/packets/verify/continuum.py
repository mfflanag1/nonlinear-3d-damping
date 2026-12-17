"""Continuum with a double first shift, one real second shift and
one damped second shift. Check the boundary expansion against integration."""
import numpy as np
from scipy.integrate import quad_vec

G=np.array([[1.,0.,0.],[0.,1.,0.]])
H=np.diag([2.,3.])
lam=.7
mu=-lam**2
Id=np.eye(5)
Q=np.array([[lam*H[0,0],0.,.7],[0.,1.,-.2]])
A=np.block([[np.zeros((3,3)),G.T],[G,H]])
D=np.eye(3)+G.T@G
C=np.block([[D@np.diag([lam,lam,-.5]),Q.T],[Q,np.array([[.9,.65],[.65,-.1]])]])
def moments(z):
    t=.5*(np.log(1-z)-np.log(-1-z))
    return np.block([[(z+z*z*t)*G.T@G,(1+z*t)*G.T],[(1+z*t)*G,t*np.eye(2)]])
def check_continuum(z):
    def density(t):
        J=np.column_stack((t*G,np.eye(2)))
        return (J.T@J)/((t-z)*2)
    u=z.imag*2.**np.arange(21)
    pts=z.real+np.r_[-u,u]
    val,err=quad_vec(density,-1,1,points=pts[abs(pts)<1],epsabs=1e-11,epsrel=1e-11)
    good=np.linalg.norm(val-moments(z))
    wrong=np.linalg.norm(val-moments(z.conjugate()))
    assert good<1e-9 and wrong>3
    print("direct integral error %.2e, reversed boundary error %.3f"%(good,wrong))
def schur(M,n):
    P=np.eye(len(M))[:,:n]
    L=P.copy().astype(complex)
    L[n:]=-np.linalg.solve(M[n:,n:],M[n:,:n])
    R=P.copy().astype(complex)
    R[n:]=-np.linalg.solve(M[n:,n:].conj().T,M[:n,n:].conj().T)
    S=P.T@M@L
    assert np.linalg.norm(R.conj().T@M-S@P.T)<1e-13
    return S,R
def pencil(e,z,perturb=False):
    M=A-z*Id+e*C-moments(z)
    if perturb:
        M[0,3]+=.25*e
        M[3,0]+=.25*e
    return M
h=1j*np.pi/2
B=(-lam**2*h*G.T@G-(Q.T-lam*h*G.T)@np.linalg.solve(H-h*np.eye(2),Q-lam*h*G))[:2,:2]/2
assert abs(B[0,0]-mu)<1e-14 and B[1,1].imag<-.05
print("second shifts %.6f, %.6f%+.6fi"%(B[0,0].real,B[1,1].real,B[1,1].imag))
def measure(e):
    z=e*lam+e**2*mu+.5j*e**3
    if e==.03:
        check_continuum(z)
    M=pencil(e,z)
    SK,R=schur(M,3)
    S,_=schur(SK,2)
    assert np.linalg.eigvalsh((S.conj().T-S)/(2j))[0]>=z.imag
    T,_=schur(pencil(e,z,True),3)
    lifted=R[:,0]
    target=Id[:,0]-e*lam*Id[:,3]
    wrong=Id[:,0]+e*lam*Id[:,3]
    J=np.column_stack((z.real*G,np.eye(2)))
    assert np.linalg.norm(J@target)<np.linalg.norm(J@wrong)*.02
    assert abs(SK[0,0]-S[0,0])>1e-5*e**3
    return np.array([-S[0,0].imag,-S[1,1].imag,abs(S[0,1]),
        np.linalg.norm(lifted-target),np.linalg.norm(lifted-wrong),
        -T[0,0].imag,np.linalg.norm(S/2-e*e*(B-mu*np.eye(2)))])
data=np.array([measure(e) for e in [.03,.01,.003,.001,.0003,.0001]])
powers=np.log(data[-2]/data[-1])/np.log(3)
print("powers, real/damped/cross/lift/reversed lift/broken trace/remainder")
print(" ".join("%.4f"%p for p in powers))
assert np.max(abs(powers-[3,2,3,2,1,2,3]))<.04
print("PASS integrated continuum, double shift, lifted row and broken cancellation")
