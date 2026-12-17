"""Actual apsidal phases, dipole translation and the two-time estimate."""
from lane_emden import Star,quad,np,pi
from scipy.optimize import brentq
from scipy.linalg import eigh
from scipy.integrate import quad as integr
def check(s):
    R,E0,n=s.R,s.e0,s.n
    def U(r):return E0-s.y(r)
    def ec(r):return U(r)-.5*r*s.yp(r)
    upper=.72*E0
    low=1e3; slow=1e3; largest=0.; radial=0.
    th,wt=quad(0,pi/2,256)
    tt,tw=quad(0,1,242)
    td=pi/2*tt**3; wd=tw*1.5*pi*tt**2
    worst=0.
    for E in np.linspace(U(0)+.08,upper,9):
        rc=brentq(lambda r:ec(r)-E,1.e-8,R)
        jc=np.sqrt(-rc**3*s.yp(rc))
        splits=[]
        for frac in [.00005,.0002,.002,.04,.19,.5,.9,.995]:
            J=jc*frac
            def g(r):return 2*r*r*(E-U(r))-J*J
            a=brentq(g,0.,rc,xtol=1.e-15)**2
            b=brentq(g,rc,-s.mass/E*1.05,xtol=1.e-15)**2
            def C(ang):
                z=a+(b-a)*np.sin(ang)**2
                u=np.sqrt(z)
                A=2*(E-U(u))
                # Stable differences with the nearer turning point
                lo=np.divide(2*a*(s.y(u)-s.y(np.sqrt(a))),z-a,out=np.zeros_like(z),where=z!=a)
                hi=np.divide(2*b*(s.y(u)-s.y(np.sqrt(b))),z-b,out=np.zeros_like(z),where=z!=b)
                L=np.where(z-a<a*1.e-6,2*(E-ec(np.sqrt(a))),A+lo)
                H=np.where(b-z<b*1.e-9,2*(E-ec(np.sqrt(b))),A+hi)
                return np.where(z<(a+b)/2,L/np.maximum(b-z,1.e-50),-H/np.maximum(z-a,1.e-50))
            T=2*np.dot(wt,C(th)**(-.5))
            # Flatten the radial endpoint kernel, then compare with direct quadrature
            u=np.arctan(np.sqrt(a/b)*np.tan(pi/2*(1-tt**3)))
            delta=2*np.dot(wd,(J/np.sqrt(a*b))*C(u)**(-.5))
            direct=2*np.dot(wd,J*C(td)**(-.5)/(a+(b-a)*np.sin(td)**2))
            worst=max(worst,abs(delta-direct))
            assert 0.<delta<2*pi and T>0.
            low=min(low,min(delta,2*pi-delta)/T)
            slow=min(slow,abs(2*delta-2*pi)/T)
            largest=max(largest,delta/pi)
            if frac<.002:splits.append(abs(delta/pi-1))
            if frac==.00005:radial=max(radial,abs(delta/pi-1))
        assert 3.85 < splits[1]/splits[0] < 4.15
    assert radial<.0002 and worst<2.e-7
    print('radial deviation / direct error',f'{radial:.5e} {worst:.3e}')
    # In degree one the equilibrium projection vanishes. Test translated
    # field with the analytic exterior tail. Compact interior potentials
    # have vanishing first moments by integration by parts.
    r,w=quad(0,R,460)
    y=s.y(r)
    W=n*r*r*y**(n-1)*w
    u=-s.yp(r)
    du=y**n-2*u/r
    # Evaluate exterior part directly at R for high precision
    trans=np.dot(W,u*u)/(np.dot(w,r*r*du*du+2*u*u)+2*s.mass**2/R**3)
    assert abs(trans-1)<2.e-10
    z=r/R
    B=[];D=[]
    for j in range(1,12,2):
        B.append(z**j*(1-z)**3)
        D.append(z**(j-1)*(1-z)**2*(j*(1-z)-3*z)/R)
    B,D=np.asarray(B),np.asarray(D)
    A=(D*(r*r*w))@D.T+2*(B*w)@B.T
    G=(B*W)@B.T
    margin=1-eigh(G,A,eigvals_only=True)[-1]
    assert 0<margin<1
    print(f'k={s.k:g} sample_min_dipole={low:.5e} sample_min_quadrupole={slow:.5e}',
          f'max_Delta/pi={largest:.7f} translated_defect={abs(1-trans):.2e} finite_basis_gap={margin:.5g}')
def scaling():
    for n in (12,30,60,90):
        eps=2.**(-n); a=eps**(1/3)
        # Do the far integral in logarithmic coordinates, independently of
        # the optimized cut. Dropping the velocity Jacobian half-power fails.
        far=integr(lambda l:np.sqrt(eps)*np.exp(-.5*l),np.log(a),0.,epsabs=1.e-22)[0]
        ratio=np.sqrt(a+far)/eps**(1/6)
        wrong=np.sqrt(a+far)/eps**.25
        assert 1.<ratio<1.74
    assert wrong>100.
    print(f'epsilon^(1/6) ratio {ratio:.6f} wrong 1/4 ratio {wrong:.4f}')
if __name__=='__main__':
    for k in (1.05,1.5,2.,2.8,3.25):check(Star(k))
    scaling()
    print('PASS low-degree tests. Translation, quadrupole and faster power controls separate.')
