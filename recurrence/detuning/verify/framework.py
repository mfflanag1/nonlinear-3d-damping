"""Compute mean work and q drift without using uniform polar angle."""
from dynorbit import Star,chart,np,solve_ivp,roots_legendre,brentq
def check(k,E,d):
    star=Star(k)
    q,H,_,j=chart(star,E,d)
    def stream(t,Y):
        r=np.hypot(Y[0],Y[1])
        m=1. if r>1. else -star.R*r*r*star.sol(star.R*r)[1]/star.g
        return np.r_[Y[2:],-m*Y[:2]/r**3]
    sol=solve_ivp(stream,[0.,H],[1-d,0,0,j/(1-d)],
                    rtol=2.e-13,atol=3.e-15,method='DOP853',dense_output=True)
    assert sol.success
    # Follow the angle circle at fixed physical frame.
    u,w=roots_legendre(380)
    t=(u+1)*H/2
    phase=q**(k+3)*t
    A,B,C,D=sol.sol(t)
    z=(A+1j*B)*np.exp(1j*phase)
    v=(C+1j*D)*np.exp(1j*phase)
    # Smooth test potential xy/(1+r^2). Dtest = -grad.
    r2=abs(z)**2
    f=z.real*z.imag/(1+r2)
    force=-(z.imag+1j*z.real)/(1+r2)+2*z*f/(1+r2)
    current=(v.conjugate()*force).real
    torque=(z.conjugate()*force).imag
    avg=lambda x: .5*(w@x)
    gap=avg(current)+q**(k+3)*avg(torque)
    switched=avg(current)-q**(k+3)*avg(torque)
    def coord(ener,ang):
        p=brentq(lambda r: star.j(ener,r)-ang,1-d-.03,1-d+.03)
        return chart(star,ener,1-p)[0]
    eps=1.e-5
    qE=(coord(E+eps,j)-coord(E-eps,j))/(2*eps)
    qj=(coord(E,j+eps)-coord(E,j-eps))/(2*eps)
    # Check the chain rule on true velocities by directly perturbing the extremal data.
    picked=[10,90,230,300]
    err=0.
    for i in picked:
        def newq(h):
            y=v[i]+h*force[i]
            return coord(.5*abs(y)**2+star.U(abs(z[i])),(z[i].conjugate()*y).imag)
        direct=(newq(eps)-newq(-eps))/(2*eps)
        err=max(err,abs(direct-qE*current[i]-qj*torque[i]))
    print(f'k {k} bq {q:.5f} mean residual {gap:.3g} sign control {abs(switched):.3g} q gradient error {err:.3g}')
    assert abs(gap)<3.e-8 and abs(switched)>100*abs(gap) and err<1.e-5
for k in [1.22,2.,2.72]:
    check(k,-.295,.22)
print('PASS fixed-frame mean work, precession sign control and velocity-space q gradient')
