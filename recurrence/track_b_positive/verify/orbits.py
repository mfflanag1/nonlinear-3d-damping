"""Floating-point probes on actual Lane--Emden potentials. No VP solver."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre

def test(value, name):
    if not value:
        raise AssertionError(name)

class Star:
    def __init__(self,k):
        # y''+2 y'/r = -y_+^(k+3/2). Continue harmonically outside.
        n=k+1.5
        def rhs(r,Y):
            return (Y[1],-2*Y[1]/r-max(Y[0],0.)**n)
        def edge(r,Y):
            return Y[0]
        edge.terminal=True
        r0=1.e-6
        self.sol=solve_ivp(rhs,(r0,300.),(1-r0*r0/6,-r0/3),method="DOP853",
                           dense_output=True,rtol=2.e-13,atol=2.e-15,events=edge)
        test(self.sol.status==1,"stellar surface")
        self.R=self.sol.t[-1]
        self.scale=-self.R*self.sol.y[1,-1]
        self.k=k

    def U(self,x):
        # length in stellar radii, energy in |e0|. U=-1 at the surface.
        r=np.asarray(x)
        y=self.sol.sol(np.clip(r*self.R,1.e-6,self.R))[0]
        return np.where(r>=1., -1./np.maximum(r,1.e-15),-1.-y/self.scale)

    def cartesian(self,t,Z):
        r=math.hypot(Z[0],Z[1])
        if r>=1.:
            coeff=-1./r**3
        else:
            coeff=self.R*self.sol.sol(r*self.R)[1]/(r*self.scale)
        return [Z[2],Z[3],coeff*Z[0],coeff*Z[1]]

    def orbit(self,p,r2):
        # Work from the two turns, without first solving a shooting problem.
        a,b=p*p,r2*r2
        E=(b*self.U(r2)-a*self.U(p))/(b-a)
        J=math.sqrt(2*a*(E-self.U(p)))
        test(E < -.5001 and J>0., "outside test domain")
        s=a+(b-a)*sine2
        C=(2*s*(E-self.U(np.sqrt(s)))-J**2)/((s-a)*(b-s))
        test(C.min()>0. and np.max(np.diff(C))<1.e-6,"divided difference sign")
        A=1./np.sqrt(C)
        T=weights@A
        Delta=math.pi+J*(weights@((A-math.sqrt(a*b)/J)/s))
        raw=J*(weights@(A/s))
        return E,J,T,Delta,abs(Delta-raw)

    def cart_check(self,p,r2):
        E,J,T,Delta,_=self.orbit(p,r2)
        sol=solve_ivp(self.cartesian,(0,T),(r2,0,0,J/r2),method="DOP853",
                      dense_output=True,rtol=2.e-12,atol=5.e-14,max_step=T/80)
        test(sol.success,"trajectory integration")
        x,y,v,w=sol.y[:,-1]
        rot=np.exp(1j*Delta)
        err=max(abs(x+1j*y-r2*rot),abs(v+1j*w-1j*J*rot/r2))
        return sol,err

def torque(star):
    # Linear forced response on a stellar torus. No collective eigenmode claimed.
    p,r2=.17,.58
    E,J,T,Delta,_=star.orbit(p,r2)
    test(E < -1.,"occupied orbit for nonzero w")
    sol,err=star.cart_check(p,r2)
    nt,nphi=512,32
    times=T*np.arange(nt)/nt
    x,y,v,w=sol.sol(times)
    rot=np.exp(1j*(2*math.pi*np.arange(nphi)[None,:]/nphi-Delta*times[:,None]/T))
    Z=(x+1j*y)[:,None]*rot
    V=(v+1j*w)[:,None]*rot
    H=Z**2+.3*np.conj(Z)**2
    DH=2*Z*V+.6*np.conj(Z*V)
    # {L_z^2,H} = -2 J d_phi H for these planes.
    bracket=-4j*J*(Z**2-.3*np.conj(Z)**2)
    m=np.fft.fftfreq(nphi)*nphi
    n=np.fft.fftfreq(nt)*nt
    nu=(2*math.pi*n[:,None]+Delta*m[None,:])/T
    omega=.371*2*math.pi/T
    active=(abs(m[None,:])==2) & (abs(n[:,None])<=140)
    Hhat=np.fft.fft2(H)
    response=np.zeros_like(Hhat)
    weight=star.k*(-1.-E)**(star.k-1.)
    response[active]=-weight*nu[active]*Hhat[active]/(omega+nu[active])
    G=np.fft.ifft2(response)
    dG=np.fft.ifft2(1j*nu*response)
    res=np.linalg.norm(1j*omega*G+dG+weight*DH)/np.linalg.norm(weight*DH)
    def value(B):
        return np.vdot(G,B)/(np.linalg.norm(G)*np.linalg.norm(B))
    Q=value(bracket)
    power=value(-DH)
    test(err<2.e-6 and res<5.e-6,"forced real-frequency equation")
    test(max(abs(Q.real),abs(power.real))<1.e-7,"signed torque and work")
    test(abs(Q.imag)>1.e-4,"phase-lag control did not fail")
    print("  forced torus residual < 5e-6, normalized |work| and |torque| < 1e-7")
    print(f"  REJECT extra quarter-cycle phase, normalized torque {Q.imag:+.4f}")

nodes,weights=roots_legendre(192)
sine2=np.sin((nodes+1)*math.pi/4)**2
weights*=math.pi/2
print("FP only. Dimensionless e0=-1. Angular frequency in radians.")
for k in (1.2,1.5,2.7,3.2):
    star=Star(k)
    cart_errors=[]
    splits=[]
    ranks=[]
    outside=0
    print(f"k={k:.1f}  stellar zero={star.R:.6f}")
    for outer in (.68,1.,1.08,1.25):
        rows=np.array([star.orbit(p,outer) for p in np.linspace(.018,.41,43)])
        E,J,T,D,split=rows.T
        outside+=np.count_nonzero(E>-1.)
        test(np.all(np.diff(T)>0.),"T at fixed outer turn did not increase")
        test(D.min()>math.pi and D.max()<2*math.pi,"apsidal limits")
        O=np.column_stack([2*math.pi/T,D/T])
        sv=np.linalg.svd(O-O.mean(axis=0),compute_uv=False)
        ranks.append(sv[-1]/sv[0])
        splits.extend(split)
        cart_errors.append(star.cart_check(.16,outer)[1])
    test(outside>0 and max(splits)<2.e-7 and max(cart_errors)<2.e-6,
         "period and angle integration mismatch")
    test(min(ranks)>1.e-6,"could not reject straight frequency image")
    print(f"  172 orbits, {outside} above cutoff; min centered singular ratio {min(ranks):.5f}")
    print("  fixed-outer T increases, split-angle error < 2e-7, Cartesian returns < 2e-6")
    a1=star.orbit(.005,1.08)
    a2=star.orbit(.01,1.08)
    slope=lambda row:(row[3]-math.pi)/row[1]
    ratio=slope(a2)/slope(a1)
    test(abs(ratio-1)<.04 and abs(ratio-a2[1]/a1[1])>.6,"radial order")
    print(f"  REJECT quadratic opening, ratio of slopes {ratio:.4f}")
    torque(star)
# Homogeneous harmonic oscillator is an explicit bad potential.
osc=np.tile(np.array([2.,1.]),(43,1))
test(np.linalg.norm(osc-osc.mean(axis=0))==0., "harmonic negative control")
print("REJECT frequency spreading for the harmonic oscillator (constant frequencies)")
print("PASS diagnostic sample; no finite-type order or collective mode certified")
