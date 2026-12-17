"""Finite Galerkin experiment with two active actions. Evolve more degrees
than are corrected. Never force the high tail to be reflection-symmetric.
"""
import numpy as np
from scipy.special import lpmv, gammaln, roots_legendre
from scipy.integrate import solve_ivp
from scipy.optimize import root

top = 8
j = np.array([1.,1.25])
b = np.array([1.,-1./j[1]**2])
assert abs(sum(j*j*b))<1.e-14
K2 = np.array([[.85,.27],[.27,.53]])
M = b[:,None]*K2
lam, modes = np.linalg.eig(M)
assert lam[0]>0>lam[1]
T0 = np.pi/(2*(lam[0]-lam[1]))
alpha0 = T0*lam[0]
print("linear T, alpha",f"{T0:.6f} {alpha0:.6f}")
zz, weights = roots_legendre(2*top+3)
Phi, Z = map(np.ravel,np.meshgrid(np.arange(4*top+2)*2*np.pi/(4*top+2),zz))
w = np.repeat(weights/2/(4*top+2),4*top+2)
keys=[]
Y=[]
P=[]
D=[]
K=[]
for l in range(1,top+1):
    for m in range(0,l+1,2):
        N=np.sqrt((2*l+1)*(1 if m==0 else 2)*np.exp(gammaln(l-m+1)-gammaln(l+m+1)))
        leg = N*lpmv(m,l,Z)
        prev= N*lpmv(m,l-1,Z) if l>m else 0.
        deriv=(l*Z*leg-(l+m)*prev)/(Z*Z-1)
        for sine in range(1+(m>0)):
            a = np.sin(m*Phi) if sine else np.cos(m*Phi)
            da = m*np.cos(m*Phi) if sine else -m*np.sin(m*Phi)
            keys.append((l,m,sine))
            Y.append(a*leg)
            D.append(a*deriv)
            P.append(da*leg)
            K.append(np.zeros((2,2)) if l%2 else (2/l)**3*K2)
Y,P,D,K=map(np.array,(Y,P,D,K))
W = Y*w
assert np.max(abs(W@Y.T-np.eye(len(Y))))<1.e-12
pairs = [(keys.index((l,m,0)),keys.index((l,m,1)),l,m)
         for l,m,s in keys if m and s]
seed = np.zeros((len(keys),2))
seed[keys.index((2,2,0))]=modes@np.array([1.,.78])
def evolve(x,N,eta):
    # y = (q - j b z) / eta. Direct z,phi differentiation of the transport.
    start=seed.copy()
    changed=[k for k,s,l,m in pairs if l<=N and l!=2]
    start[changed]=x[2:].reshape(-1,2)
    def rhs(t,flat):
        C = flat.reshape(-1,2)
        A=-np.einsum('lij,lj->li',K,C)
        result=(b[None,:]*(P.T@A)
                -eta*((P.T@C)*(D.T@A)-(D.T@C)*(P.T@A))/j)
        return (W@result).ravel()
    t=T0+x[0]
    out=solve_ivp(rhs,(0.,t),start.ravel(),method='DOP853',
                  rtol=8.e-12,atol=1.e-14)
    assert out.success
    C=out.y[:,-1].reshape(-1,2)
    alpha=alpha0+x[1]
    odd=np.stack([C[s]*np.cos(m*alpha)-C[k]*np.sin(m*alpha)
                  for k,s,l,m in pairs])
    keep=np.array([l<=N for k,s,l,m in pairs])
    def energy(y):
        return np.einsum("li,lij,lj->",y,K,y)
    assert abs(energy(C)-energy(start))<5.e-10
    return odd[keep].ravel(),np.linalg.norm(odd[~keep])


def run(N,eta):
    dim=2*sum(l<=N for k,s,l,m in pairs)
    uncorrected=evolve(np.zeros(dim),N,eta)
    sol=root(lambda x:evolve(x,N,eta)[0],np.zeros(dim),tol=2.e-10)
    assert sol.success
    low,high=evolve(sol.x,N,eta)
    error=np.linalg.norm(low)
    before=np.linalg.norm(uncorrected[0])
    print(f"N {N} eta {eta:.3f}  seed {before:.3e} corrected {error:.2e} tail {high:.3e}")
    assert before>1.e-6 and error<1.e-10 and high>1.e-10
    return high


if __name__=="__main__":
    assert np.linalg.norm(evolve(np.zeros(2),2,0.)[0])<5.e-10
    for eta in (.08,.04):
        high2=run(2,eta)
        high4=run(4,eta)
        assert high4<high2/3
    print("PASS unforced upper degrees retain nonzero error, seed misses the target")
