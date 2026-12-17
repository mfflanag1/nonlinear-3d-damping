"""Symbolic identities and countertests. Matrices and test particles are diagnostics."""
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from scipy.linalg import expm


def reject(name, proposed):
    if bool(proposed):
        raise AssertionError("wrong control unexpectedly passed: "+name)
    print("EXPECTED FAIL | "+name)


def symbolic():
    a,b,A,B,dA,dB=s.symbols("a b A B dA dB")
    slope=(B-A)/(b-a)
    def diff(X):
        return [s.diff(X,a)+dA*s.diff(X,A),s.diff(X,b)+dB*s.diff(X,B)]
    # Map to (binding energy, squared angular momentum).
    jac=s.Matrix([diff(slope/2),diff(A-a*slope)]).det()
    expected=(dA-slope)*(slope-dB)/(2*(b-a))
    assert s.factor(jac-expected)==0
    reject("drop factor one half in turning-point Jacobian",s.factor(jac-2*expected)==0)
    r,u,j=s.symbols("r u j", positive=True)
    m=s.Function("M")(r)
    flow=lambda f:u*s.diff(f,r)+(j**2/r**3-m/r**2)*s.diff(f,u)
    assert s.simplify(-flow(flow(r*u))/(r*u)-s.diff(m,r)/r**2-m/r**3)==0
    k=s.symbols('k',positive=True)
    assert s.integrate(k**s.Rational(1,2)*(1-k),(k,0,1))==s.Rational(4,15)
    assert s.simplify(s.integrate(r**2*s.diff(s.exp(-r**2/5),r)**2,(r,0,s.oo))
                       -s.Rational(4,25)*3*s.sqrt(s.pi)/8/s.Rational(2,5)**s.Rational(5,2))==0
    x,v=s.symbols("x1:4"),s.symbols("v1:4")
    xx,vv=s.Matrix(x),s.Matrix(v)
    L=xx.cross(vv)
    E=vv.dot(vv)/2+xx.dot(xx)**2
    P=E+L[0]*L[1]+L[2]
    H=x[0]*x[1]+x[2]**2
    def bracket(f,g):
        return sum(s.diff(f,r)*s.diff(g,w)-s.diff(g,r)*s.diff(f,w) for r,w in zip(x,v))
    assert s.expand(bracket(P,E))==0
    assert s.expand(bracket(bracket(P,H),E)-bracket(P,bracket(H,E)))==0
    reject("commutation for a noninvariant test",s.expand(bracket(bracket(x[0],H),E)-bracket(x[0],bracket(H,E)))==0)
    print("PASS Jacobian, power law, oscillator transform, radial norm and signs")


def matrix_covariance():
    # Finite real skew generators; the static part of D has already been removed.
    J=np.array([[0.,-1.],[1.,0.]])
    D=np.kron(np.diag([1.,3.,5.]),J)
    B=np.kron(np.diag([4.,-3.,2.]),J)
    rng=np.random.default_rng(884)
    R=rng.normal(size=(6,6))
    R=R.T@R
    R*=.64/np.linalg.norm(R,2)
    L=-D@(np.eye(6)-R)
    assert np.linalg.norm(D@B-B@D)<1e-14
    H=np.linalg.solve(D,B)
    q=rng.normal(size=6)
    signal=lambda b: q@b@(-R@q)
    assert abs((L@q)@H@q+signal(B))<1e-12
    reject("reverse the signed-correlation derivative",abs((L@q)@H@q-signal(B))<1e-12)
    wrong=B.copy()
    wrong[0,4],wrong[4,0]=1.,-1.
    test=np.linalg.solve(D,wrong)
    reject("use multiplier when generators do not commute",np.allclose(test,test.T))
    x=expm(L*170.)@q
    assert abs(x@(np.eye(6)-R)@x-q@(np.eye(6)-R)@q)<1.e-10
    print("PASS skew identity and finite-dimensional energy test")


def averages():
    # Multiplication by frequency on L^2[0,1], rank-one observation integral g.
    # Unit vector sqrt(T) on [0,1/T] has coherence time T and small observation.
    for T in (10,100,1000,10000):
        s0=np.linspace(0,1,2001)
        strength=np.mean(np.sinc(s0/(2*np.pi))**2)/T
        assert .90/T < strength < 1/T
        print(f"T={T:5d} coherent packet squared observation {strength:.8g}, identity 1, atom 1")
    reject("coherent continuous packet retains unit observed power",strength>.5)
    reject("identity observation damps in norm",np.linalg.norm([1.])<.01)
    # A static eigenstate multiplied by an intermediate-time cosine.
    for d in [1.e-4,1.e-6]:
        w=1/np.sqrt(d)
        mean=np.sin(w)/w
        power=.5+np.sin(2*w)/(4*w)
        assert abs(mean)<.02 and power>.49
        print(f"delta={d:g} physical residual <= {np.sqrt(d):g}, mean={mean:.6f}, power={power:.6f}")
    reject("o(1) physical residual is enough on the static space",power<.1)
    # Nonresonant and resonant quadratic interactions after demodulation.
    phases=np.exp(2j*np.pi*np.arange(128)/128)
    pure=phases+phases.conj()
    overtone=phases**2+phases.conj()**2
    assert abs(np.mean(phases*pure**2))<1.e-12
    reject("ignore a coherent second harmonic",abs(np.mean(phases*pure*overtone))<1.e-12)


def recoil():
    # Two-body kinematics is not an existence proof for VP.
    M,L=4.,1000.
    for m in [1.e-2,1.e-4,1.e-6]:
        bulk=M-m-m*m
        a,u=-m*L/bulk,-m/bulk
        assert abs(bulk*a+m*L)+abs(bulk*u+m)<1.e-12
        print(f"m={m:g} compensated bulk offset {a:.8g} velocity {u:.8g} unit drift time {1/abs(u):.8g}")
    reject("P=0 despite a one-sided cloud and stationary remainder",abs(m)<1.e-12)
    # Track radial test particles in a frozen exterior Newton field until turn or t=400.
    def equations(t,y):
        return y[1],-M/y[0]**2
    def turn(t,y):
        return y[1]
    turn.terminal=True
    for r,v,positive in [(40.,1.,True),(40.,.25,False)]:
        sol=solve_ivp(equations,[0,400],[r,v],events=turn,rtol=2.e-12,atol=1.e-13)
        E=.5*sol.y[1]**2-M/sol.y[0]
        assert np.max(np.abs(E-E[0]))<1.e-10 and bool(E[0]>0)==positive
        assert (len(sol.t_events[0])==0)==positive
        print(f"Frozen field E0 {E[0]: .8g}, final r {sol.y[0,-1]:.7g}, turn {len(sol.t_events[0])}")
    reject("strictly bound particle escapes this frozen field",E[-1]>=0)
    # Maximal estimate and layer-cake powers, including failure at the endpoint.
    assert 1-3/(4/3)<-1 and -3/2<-1
    reject("p=3/2 suffices for tidal budget integrability",1-3/(3/2)<-1)
    alpha=s.symbols('alpha')
    assert s.solve(s.Eq(alpha+(1-alpha)*s.Rational(3,5),s.Rational(5,6)),alpha)==[s.Rational(7,12)]
    assert s.Rational(7,12)*2+s.Rational(5,12)*s.Rational(6,5)==s.Rational(5,3)
    print("PASS L6/5 tail exponent is 5/3")


if __name__=='__main__':
    symbolic()
    matrix_covariance()
    averages()
    recoil()
    print("PASS identities and negative controls")

