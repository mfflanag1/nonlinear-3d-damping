"""Flow-gauge Jacobian, filtered jumps and pressure at small velocity volume."""
from lane_emden import Star,np,pi,quad
from scipy.integrate import solve_ivp
from scipy.special import expit
from scipy.signal import fftconvolve

def flight(s,kappa):
    R=s.R
    y,w=quad(0,1,180)
    T0=4*R*np.dot(w,y/np.sqrt(2*s.y(R*(1-y*y))))
    x=R*.78
    z0=np.array([x,0.,0.,np.sqrt(2*s.y(x)-kappa*kappa),kappa,0.])
    def f(z):
        r=np.linalg.norm(z[:3])
        return np.r_[z[3:6],s.yp(r)/r*z[:3]]
    def rhs(t,z):
        b=f(z)
        if len(z)==6:return b
        r=np.linalg.norm(z[:3])
        v=z[:3]/r
        u=s.yp(r)/r
        A=u*np.eye(3)+(s.f(r,2)-u)*np.outer(v,v)
        M=z[6:].reshape((6,6))
        return np.r_[b,M[3:].ravel(),(A@M[:3]).ravel()]
    def sec(t,z):return np.dot(z[:3],z[:3])-(R/2)**2
    sec.direction=1
    def evaluate(z,tangent=False):
        z=np.r_[z,np.eye(6).ravel()] if tangent else z
        sol=solve_ivp(rhs,(0,2.3*T0),z,method='DOP853',rtol=1.2e-12,atol=7.e-14,
                      dense_output=True,max_step=T0/110,events=sec)
        assert sol.success and len(sol.t_events[0])>=2
        a,b=sol.t_events[0][:2]
        Y=sol.sol(b-a)
        if not tangent:return np.r_[Y,sol.sol(a)]
        def time_gradient(t):
            y=sol.sol(t)
            M=y[6:].reshape((6,6))
            return -y[:3]@M[:3]/(y[:3]@y[3:6])
        grad=time_gradient(b)-time_gradient(a)
        J=Y[6:].reshape((6,6))+np.outer(f(Y),grad)
        return grad,J
    dT,A=evaluate(z0,True)
    def central(h):
        return np.array([(evaluate(z0+h*e)-evaluate(z0-h*e))/(2*h) for e in np.eye(6)]).T
    J=(4*central(5.e-5)-central(1.e-4))/3
    jac=np.linalg.det(A)
    diff=np.linalg.det(J[:6])
    wrong=np.linalg.det(J[6:])
    defect=max(abs(jac-1.),abs(diff-1.),abs(dT@f(z0)))
    assert defect<1.2e-5 and abs(wrong)<2.e-5 and np.max(abs(J[:6]-A))<3.e-5
    print(f'k={s.k:g} vt={kappa:g} invariant {dT@f(z0):+.2e} analytic {jac:.9f} fullFD {diff:.9f} section {wrong:.2e}')

def filter_test():
    # T0 units. Two disjoint bands, separated from pi Z. Kernels from
    # their Fourier transforms. Test a bounded-variation envelope with jumps.
    dt=1/16
    w=2*pi*np.fft.fftfreq(65536,d=dt)
    c=pi/4
    r=(.38-np.abs(abs(w)-c))/.2
    win=expit(-1/np.maximum(r,1.e-13)+1/np.maximum(1-r,1.e-13))
    k=np.fft.fftshift(np.fft.ifft(win).real)
    k=k[1:]
    t=dt*(np.arange(len(k))-len(k)//2)
    first=np.dot(abs(t),abs(k))
    assert abs(k.sum())<2.e-12 and abs(k@np.cos(c*t)-1)<1.e-11
    prev=0.
    for n in [64,256,1024]:
        T=dt*np.arange(int(n/dt))
        a=(1+T)**(-.41)*np.where(T<.53*n,1.,-.65)
        inp=a*np.exp(1j*c*T)
        out=fftconvolve(inp,k,mode='same')
        err=np.linalg.norm(out-inp,1)*dt
        budget=abs(np.diff(np.r_[0.,a,0.])).sum()*first
        wrong=dt*np.linalg.norm(fftconvolve(a,k,mode='same')-a,1)
        assert 0<err<budget and wrong>prev
        prev=wrong
        print(f'window {n} filtered_error {err:.5f} BV_bound {budget:.5f} static_control_error {wrong:.5f}')
    assert wrong>budget
    # Integrated phase volume of a normalized sharp radial derivative.
    s=Star(1.5)
    for scale in (.004,.002,.001,.0005):
        delta=scale*abs(s.e0)
        u,w=quad(0,1,84)
        r=s.R*(1-scale*(1+u))
        val=(4*pi)**2/3*np.dot(w,r*r*(2*(2*delta+s.y(r)))**1.5)
        if scale!=.004:
            exponent=np.log2(old/val)
            assert abs(exponent-1.5)<.03
        old=val
    print('shell phase exponent',f'{exponent:.5f}')

if __name__=='__main__':
    for k in (1.05,1.5,2.):
        flight(Star(k),.038)
    filter_test()
    print('PASS variable return determinant, wrong section, filter jumps and vacuum scaling')
