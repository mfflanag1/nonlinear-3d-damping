"""Check the roles of energy, torque, orbital plane and time averaging.
Prescribed smooth drives test characteristic identities only.
"""
from lane_emden import Star, np, pi, quad, solve_ivp
from numpy.linalg import norm

def work(s):
    # The time-dependent quadratic potential produces both radial work and torque.
    def b(t,x):
        return .009*np.array([.6*x[1]-x[2],.6*x[0]+x[1],-x[0]])*np.cos(.4*t)
    def flight(t,y):
        x,v=y[:3],y[3:6]
        return np.r_[v,s.yp(norm(x))*x/norm(x)+b(t,x)]
    d=np.array([.3,.8,-.5])
    def entries(y):
        x,v=y[:3],y[3:6]
        e=v@v/2+s.e0-s.y(norm(x))
        l=np.cross(x,v)@d
        return e,l
    def P(y):
        e,l=entries(y)
        return e*e+(1+e)*l*l
    ini=np.array([1.,.2,-.4,.11,.53,.32])
    sol=solve_ivp(flight,(0.,7.),ini,rtol=4e-13,atol=1e-14,dense_output=True,method='DOP853')
    assert sol.success
    def rates(t):
        y=sol.sol(t)
        x,v=y[:3],y[3:6]
        e,l=entries(y)
        return [(2*e+l*l)*(v@b(t,x)),2*(1+e)*l*(np.cross(x,b(t,x))@d)]
    ts,ws=quad(0.,7.,180)
    a,c=ws@np.array([rates(t) for t in ts])
    goal=P(sol.sol(7.))-P(ini)
    err=abs(a+c-goal)
    assert err<1e-9 and min(abs(c),abs(a))>1e-5
    print('k=%g work=%.6g torque=%.6g error=%.3g'%(s.k,a,c,err))

def orbit(s):
    z0=np.array([1.,0.,.24,.53])
    def rhs(t,z):return np.r_[z[2:],s.yp(norm(z[:2]))*z[:2]/norm(z[:2])]
    def crossing(t,z):return norm(z[:2])-1.
    crossing.direction=1
    crossing.terminal=2
    sol=solve_ivp(rhs,(0,100),z0,rtol=4e-13,atol=1e-14,dense_output=True,
                  method='DOP853',events=crossing,max_step=.09)
    assert sol.status==1
    T=sol.t[-1]
    rot=complex(*sol.y[:2,-1])
    rot/=abs(rot)
    ts,ws=quad(0.,T,130)
    x,y=sol.sol(ts)[:2]
    z=x+1j*y
    r=abs(z)
    # Compare averages of full radial-period integrals under repeated rotation
    # with the circle average of a spatial quadratic at the same radii.
    A=np.exp(-r*r/5.)
    radial=ws@(r*r*A)/T
    osc=np.array([ws@(A*z**m)/T for m in (1,2,3)])
    n=35000
    factors=rot**(np.arange(n)[:,None]*np.array([1,2,3]))
    means=factors.mean(axis=0)*osc
    xx=.5*(radial+means[1].real)
    # A different plane, the yz plane, has zero horizontal x^2 moment.
    # Averaging over planes (or using a radial energy shell) loses this distinction.
    err=max(abs(means[0]),abs(means[2]),abs(xx-.5*radial))
    assert err<.001 and abs(xx-radial/3)>.02 and abs(osc[1])>.01
    print('  circle errors %.4g plane-averaged control %.4g one-turn anisotropy %.4g'%(
           err,abs(xx-radial/3),abs(osc[1])))

def plane_bracket():
    # A quadratic potential restriction to a ring, a polynomial in vector
    # angular momentum, and a direct 3D torque averaged over the ring.
    n=np.array([1.,2.,-3.]);n/=norm(n)
    a=np.cross(n,[0.,1.,0.]);a/=norm(a)
    b=np.cross(n,a)
    M=np.array([[2.,.4,.7],[.4,-1.,.2],[.7,.2,1.]])
    l=np.array([.6,.3,-.7])
    J=.38
    r=1.7
    ph=np.arange(641)*2*pi/641
    x=r*(np.cos(ph)[:,None]*a+np.sin(ph)[:,None]*b)
    # P=(l.L)^2, potential x.Mx/2, circle mean r^2 (tr M - n.Mn)/4
    torque=np.mean(np.cross(x,-x@M),axis=0)
    exact=2*(l@(J*n))*(l@torque)
    grad=-.5*r*r*(M@n)
    gp=2*J**2*(l@n)*(l-(l@n)*n)
    formula=-gp@np.cross(n,grad)/J
    assert abs(exact-formula)<1e-12 and abs(exact)>.005
    assert abs(formula*J-exact)>.002
    print('ring torque %.7g projected %.7g missing divisor %.7g'%(exact,formula,formula*J))

if __name__=='__main__':
    plane_bracket()
    for k in (1.05,1.5,2.,2.8,3.25):
        s=Star(k)
        work(s)
        orbit(s)
    # Weak averages can lose a product at every scale.
    x=np.arange(2003)/2003
    a=np.sin(2*pi*97*x)
    assert abs(a.mean())<1e-12 and abs(np.mean(a*a)-.5)<1e-12
    print('PASS separate work and torque, plane dependence and rotation. Covariance control 0.5.')
