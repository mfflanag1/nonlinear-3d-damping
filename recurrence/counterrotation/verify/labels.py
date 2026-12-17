"""Local numerical model of the action labels. Approximate I(E,j) from
turning integrals. Invert its gradients, continue a rational resonance and
check the derivative of closed action. The compact outer cuts are outside
the windows sampled. No continuum spectral computation."""
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy.optimize import brentq,root
from actions import Star,orbit,circular
from star import gauss
def check(n):
    s=Star(1.5)
    D=-1.-s.U(0.)
    Ec=-1.-.68*D
    jc=circular(s,Ec)[1]
    dE=.032*D
    Jc=.37*jc
    dJ=.15*jc
    # X,Y in [-1,1], unscaled actions in the Hamiltonian.
    q=ch.chebpts1(n)
    C=ch.chebvander(q,n-1)
    B=np.linalg.inv(C)
    I=B@np.array([[orbit(s,Ec+dE*x,Jc+dJ*y,88)[0] for y in q] for x in q])@B.T
    IE=ch.chebder(I,axis=0)/dE
    IJ=ch.chebder(I,axis=1)/dJ
    # u by integrating physical j*T on the window. Normalize at the center.
    U=ch.chebint(np.vstack([ch.chebmul(r,[Jc,dJ]) for r in IE]),axis=1,lbnd=-1.)
    U=U/ch.chebval2d(0.,1.,U)
    UE=ch.chebder(U,axis=0)/dE
    UJ=ch.chebder(U,axis=1)/dJ
    E=lambda x:Ec+dE*x
    j=lambda y:Jc+dJ*y
    def y_of(x,u):
        return brentq(lambda y:ch.chebval2d(x,y,U)-u,-1.,1.)
    def bump(u):
        # Compact C^6 diagnostic approximation to a smooth bump.
        return np.maximum(0.,1-(u/.072)**2)**7
    z,g=gauss(60)
    def spin(x,c):
        z0=c+z*.072
        return .072*(g*bump(z*.072))@j(np.array([y_of(x,u) for u in z0]))
    for x in (-.56,0.,.56):
        base=spin(x,.27)+spin(x,.68)
        wrong=spin(x,.298)+spin(x,.68)
        right=brentq(lambda c:spin(x,.298)+spin(x,c)-base,.55,.79)
        residual=abs(spin(x,.298)+spin(x,right)-base)/base
        # Direct tensor moments in a uniform action mesh as a cross-check.
        u=(np.arange(12000)+.5)*.79/12000+.08
        h1=.19+bump(u-.27)+bump(u-.68)
        h2=.19+bump(u-.298)+bump(u-right)
        eq=max(abs(np.mean(h1**k-h2**k)) for k in (2,4,6))
        assert eq<1e-10 and residual<1e-10 and wrong/base-1>.002
        print("order %d E offset %+.2f second %.7f conditional spin %.1g moments %.1g unbalanced %.4f"%
              (n,x,right,residual,eq,wrong/base-1))
    # A local flank, away from the compensating center. Parameter scales
    # chosen for a well-resolved integer frequency and regular winding torus.
    amp=.00035
    def obs(Z,sft):
        x,y,l=Z
        J=l*Jc
        j0=j(y)
        val=lambda M:ch.chebval2d(x,y,M)
        ie,ij=val(IE),val(IJ)
        t=(val(U)-.27-sft)/.072
        W=amp*(.19+(1-t*t)**7)/j0
        Bp=-14*amp*t*(1-t*t)**6/.072/j0
        We=Bp*val(UE)
        Wj=Bp*val(UJ)-W/j0
        G=((-1-E(x))/D)**s.k
        H=G+W*J
        hE=-s.k*G/(-1-E(x))+We*J
        grad=np.array([hE/ie,Wj*J-hE*ij/ie,W])
        return grad,np.array([val(I),j0,J]),H,-J*Bp
    L=np.array([.1,y_of(.1,.295),.25])
    goal=obs(L,0)[0]
    P=2000000.
    m=np.rint(P*goal/(2*np.pi))
    omega=2*np.pi*m/P
    def solve(sft):
        sol=root(lambda z:(obs(z,sft)[0]-omega)/abs(goal),L,tol=1e-11)
        assert max(abs(sol.fun))<1e-9 and max(abs(sol.x-L))<.05
        F,A,H,dH=obs(sol.x,sft)
        assert abs(A[2])<A[1] and A[0]>0 and H>0
        q=sol.x
        assert abs((ch.chebval2d(*q[:2],U)-.27-sft)/.072)<.9
        d=np.eye(3)*1e-5
        DF,DA=[np.array([(obs(q+l,sft)[i]-obs(q-l,sft)[i])/2e-5 for l in d]).T for i in (0,1)]
        Hess=DF@np.linalg.inv(DA)
        assert np.linalg.cond(Hess)<1.e7 and np.linalg.norm(Hess-Hess.T)<1e-6*np.linalg.norm(Hess)
        return 2*np.pi*m@A-P*H,-P*dH,np.linalg.cond(Hess)
    a,grad,cond=solve(0)
    h=2.e-5
    test=(solve(h)[0]-solve(-h)[0])/(2*h)
    print("order %d m %d %d %d Hessian condition %.5g label slope %.7f derivative ratio %.7f"%
          (n,*m,cond,grad,test/grad))
    assert abs(test/grad-1)<1e-5 and abs(grad)>10
    return grad,m
a,m=check(10)
b,p=check(14)
assert abs(a/b-1)<1e-4 and np.all(m==p)
print("PASS compensation, conditional moments, rational winding, Hessian and critical action derivative.")
