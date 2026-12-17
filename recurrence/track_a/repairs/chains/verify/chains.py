"""Stellar period, actual six-dimensional involutions, and the direct term
of the derivative in equation (26). No discretization of the induced field.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
from numpy.linalg import norm

def well(k):
    def rhs(r,y):
        return (y[1], (1-y[0])**(k+1.5)-2*y[1]/r)
    t0=1.e-6
    sol=solve_ivp(rhs, (t0,2.5), (t0*t0/6,t0/3), method="DOP853",
                  dense_output=True, rtol=4.e-14, atol=2.e-16, max_step=.03)
    assert sol.success and sol.y[0,-1]<1.
    grid=np.linspace(0.,2.5,15001)
    return CubicSpline(grid, np.r_[0.,sol.sol(grid[1:])[0]],
                       bc_type=((1,0.),(1,sol.y[1,-1])))

def orbit(U,a,b):
    j=np.sqrt(2*(U(b)-U(a))/(1/a**2-1/b**2))
    E=U(a)+j*j/(2*a*a)
    u,w=roots_legendre(100)
    arg=(1+u)*np.pi/2
    r=(a+b-(b-a)*np.cos(arg))/2
    dw=w*(np.pi/2)*(b-a)*np.sin(arg)/np.sqrt(2*(E-U(r))-(j/r)**2)
    return np.array([a,0,0,0,j/a,0.]),dw.sum(),dw@(j/r**2),E

def rot(angle,z):
    c,s=np.cos(angle),np.sin(angle)
    return (np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])@z.reshape(2,3).T).T.ravel()

def reflect(angle,z):
    return rot(2*angle,z*np.array([-1.,1.,-1.,1.,-1.,1.]))

def test(k,p):
    U=well(k)
    z,period,advance,E=orbit(U,.35,.81)
    T=period/(2*p)
    alpha=advance/(2*p)
    def flow(y,t):
        def ode(t,z):
            r=norm(z[:3])
            return np.r_[z[3:],-U(r,1)*z[:3]/r]
        sol=solve_ivp(ode,(0,t),y,method="DOP853",rtol=4.e-13,atol=2.e-15,
                      dense_output=True)
        assert sol.success and np.max(norm(sol.y[:3],axis=0))<2.5
        return sol.sol

    def B(y):
        c=flow(y,T)(T)
        return flow(reflect(alpha,c),-T)(-T)

    def M(y):
        return reflect(0.,B(y))

    def cycle(y):
        seq=[]
        for _ in range(p):
            seq.append(y)
            y=M(y)
        assert norm(y-seq[0])<5.e-10
        return np.stack(seq)

    targets=[]
    for u,phi in ((.13,.24),(.085,1.31),(0.,np.pi/2)):
        y=rot(phi,flow(z,u*period)(u*period)) if u else rot(phi,z)
        targets.append(cycle(y))
    c,d,s=targets
    for seq in (c,d):
        sep=min(norm(B(x)-y) for x in seq for y in seq)
        assert sep>1.e-3
    # Symmetric chain has involution partners in the same set.
    assert max(min(norm(B(x)-y) for y in s) for x in s)<2.e-9
    # Deliberately double the terminal frame angle.
    y=c[0]
    y=rot(-4*alpha*p,flow(y,period)(period))
    assert norm(y-c[0])>1.e-3

    # Sum the signed B difference using positive and negative time,
    # independently testing cancellation on the self-paired chain.
    paths=[[(flow(x,-T),flow(x,T)) for x in seq] for seq in targets]
    gx,gw=roots_legendre(44)
    def integrated(delta,col):
        x=targets[col][0,:3]
        v=targets[col][0,3:]
        w=.145*x/norm(x)
        rel=w-v
        e=v-rel*(v@rel)/(rel@rel)
        e=e/norm(e)
        # A small off-plane component keeps the test three-dimensional.
        e=e*.8+np.array([0.,0.,.6])
        source=np.r_[x+delta*e,w]
        expected=2*(v@e)/norm(rel)
        total=np.zeros(3)
        edges=[0.,delta]
        while edges[-1]<T:
            edges.append(min(T,2*edges[-1]))
        L=np.array(edges[:-1])[:,None]
        R=np.array(edges[1:])[:,None]
        time=((L+R)/2+(R-L)*gx/2).ravel()
        weight=(gw*(R-L)/2).ravel()
        for branch,sign in enumerate((-1,1)):
            sv=[flow(a,sign*T)(sign*time)[:3] for a in
                (source,reflect(0.,source))]
            for row in range(3):
                for branchpair in paths[row]:
                    tv=branchpair[branch](sign*time)
                    for a in sv:
                        h=a-tv[:3]
                        total[row]+=weight@(np.sum(h*tv[3:],axis=0)/norm(h,axis=0)**3)
        # Remove the constant derivative of G(E) along the chosen torus.
        return delta*total/expected

    print(f"k={k:.2f} chain={p} T={T:.7f} alpha={alpha:.7f} E={E:.7f}")
    errors=[]
    for delta in [.001,.0002,.00004]:
        mat=np.stack([integrated(delta,i) for i in (0,1)],axis=1)
        err=norm(mat[:2]-np.eye(2))
        print(f"  impact {delta:.5f} matrix error {err:.3e} self-paired <1e-8 {norm(mat[2])<1.e-8}")
        errors.append(err)
        assert norm(mat[2])<1.e-8
    assert errors[-1]<.025 and errors[-1]<errors[0]/6
    assert abs(np.linalg.det(mat[:2])-1)<.03

if __name__=="__main__":
    for k,p in ((1.5,3),(2.75,5)):
        test(k,p)
    print("PASS actual stellar chains and direct impulse, doubled angle fails")
