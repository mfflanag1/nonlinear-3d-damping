"""Numerical diagnostics for the local quadrupole estimate. No CAP."""
from lane_emden import Star, quad, np, pi, brentq, solve_ivp
from numpy.linalg import norm

def angles(s):
    # Compare the directly integrated angle to the slope integral on a
    # zero-angular-momentum orbit, with the turning point at the origin.
    U=lambda r:s.e0-s.y(r)
    Ec=lambda r:U(r)-.5*r*s.yp(r)
    tt,tw=quad(0,1,242)
    td=pi/2*tt**3
    wd=tw*1.5*pi*tt**2
    th,wt=quad(0,pi/2,160)
    err=[]
    slope=[]
    lost=[]
    for E in np.linspace(U(0)+.08,.72*s.e0,9):
        rc=brentq(lambda r:Ec(r)-E,1e-8,s.R)
        jc=np.sqrt(-rc**3*s.yp(rc))
        b0=brentq(lambda r:U(r)-E,rc,-s.mass/E*1.05,xtol=1e-15)**2
        z=b0*np.sin(th)**2
        inv=np.sqrt((b0-z)/(2*(E-U(np.sqrt(z)))))
        inv0=np.sqrt(b0/(2*(E-U(0))))
        lim=2*np.dot(wt,(inv-inv0)/z)
        assert lim>0
        for frac in (.00005,.0002,.04,.5,.98):
            J=jc*frac
            g=lambda r:2*r*r*(E-U(r))-J*J
            a=brentq(g,0.,rc,xtol=1.e-15)**2
            b=brentq(g,rc,-s.mass/E*1.05,xtol=1.e-15)**2
            y=a+(b-a)*np.sin(td)**2
            r=np.sqrt(y)
            A=2*(E-U(r))
            lo=np.divide(2*a*(s.y(r)-s.y(np.sqrt(a))),y-a,out=np.zeros_like(y),where=y!=a)
            hi=np.divide(2*b*(s.y(r)-s.y(np.sqrt(b))),y-b,out=np.zeros_like(y),where=y!=b)
            L=np.where(y-a<a*1.e-6,2*(E-Ec(np.sqrt(a))),A+lo)
            H=np.where(b-y<b*1.e-9,2*(E-Ec(np.sqrt(b))),A+hi)
            C=np.where(y<(a+b)/2,L/np.maximum(b-y,1.e-50),-H/np.maximum(y-a,1.e-50))
            delta=2*np.dot(wd,J*C**(-.5)/y)
            value=(delta-pi)/J
            assert value>0
            slope.append(value)
            if frac<=.0002:err.append(abs(value/lim-1))
            if frac in (.00005,.0002):
                # This alternative would be constant for quadratic edge opening.
                lost.append(value/J)
    ratio=np.array(lost[::2])/lost[1::2]
    print('k=%g slope=%.5g..%.5g edge_relative_error=%.3g wrong_power_min_ratio=%.5g'%(
           s.k,min(slope),max(slope),max(err),min(ratio)))
    assert max(err)<.002 and min(ratio)>3.8

def tube(s):
    # Smooth degree-two test. Compare the actual L2 tube norm with
    # its tangent-disk limit, using the exact cap volume before taking limits.
    r,w=quad(0,s.R,520)
    V=np.sqrt(2*s.y(r))
    h=r*r*np.exp(-r*r/2.)
    hp=r*(2-r*r)*np.exp(-r*r/2.)
    energy=np.dot(w,r*r*hp**2+6*h*h)/(4*pi)
    leading=np.sqrt(2*pi*np.dot(w,h*h*V)/energy)
    data=[]
    for mu in (.08,.02,.005,.00125):
        cap=4*pi/3*(V**3-np.maximum(V**2-(mu/r)**2,0.)**1.5)
        val=np.sqrt(np.dot(w,r*r*h*h*cap)/energy)
        assert val<leading*mu*(1+1e-8)
        data.append(val/mu)
    print('  tube ratio %.6g -> %.6g expected %.6g'%(data[0],data[-1],leading))
    assert abs(data[-1]/leading-1)<3e-5 and 4*data[-1]/data[-2]>3.9

def blocks(s,frac):
    # Solve the full 6D trajectory and all 36 variational entries from
    # apocentre. Measure the period directly by the next apocentre.
    E=s.e0-.23
    rc=brentq(lambda r:s.e0-s.y(r)-r*s.yp(r)/2-E,1e-8,s.R)
    J=frac*np.sqrt(-rc**3*s.yp(rc))
    r0=brentq(lambda r:2*r*r*(E-s.e0+s.y(r))-J*J,rc,s.R)
    start=np.r_[r0,0.,0.,0.,J/r0,0.,np.eye(6).ravel()]
    eye=np.eye(3)
    def rhs(t,y):
        x=y[:3]
        r=norm(x)
        if r<.001:
            alpha=1/3-s.n*r*r/30
            beta=-s.n/15
        else:
            alpha=-s.f(r,1)/r
            beta=(s.f(r)**s.n-3*alpha)/r**2
        A=y[6:].reshape(6,6)
        B=-(alpha*eye+beta*np.outer(x,x))@A[:3]
        return np.concatenate((y[3:6],-alpha*x,A[3:].ravel(),B.ravel()))
    def apo(t,y):return np.dot(y[:3],y[3:6])
    apo.direction=-1
    sol=solve_ivp(rhs,(0.,4*pi*r0/np.sqrt(2*(E-s.e0+1))),start,
        method='DOP853',rtol=2e-11,atol=8e-13,events=apo)
    assert sol.success and len(sol.t_events[0])>=2
    end=sol.y_events[0][1]
    c,d=end[:2]/norm(end[:2])
    Q=np.kron(np.eye(2),np.array([[c,-d,0],[d,c,0],[0,0,1]]))
    D=end[6:].reshape(6,6)
    M=Q.T@D
    ind=[0,1,3,4]
    H=M[np.ix_(ind,ind)]-np.eye(4)
    N=M[np.ix_([2,5],[2,5])]
    err=norm(H@H)/(1+norm(H))
    normal=abs(N.trace()-2*c)+abs(np.linalg.det(N)-1)
    wrong=D[np.ix_(ind,ind)]-np.eye(4)
    ctrl=norm(wrong@wrong)/(1+norm(wrong))
    print('  J/Jc=%.5g in_plane=%.3g normal=%.3g omit_rotation=%.3g'%(frac,err,normal,ctrl))
    assert err<2e-6 and normal<2e-6 and ctrl>.005
    assert norm(N-np.eye(2))>.01

if __name__=='__main__':
    for k in (1.05,1.5,2.,2.8,3.25):
        s=Star(k)
        angles(s)
        tube(s)
        if k in (1.05,2.,3.25):
            for frac in (.0002,.57,.9999):blocks(s,frac)
    print('PASS radial slope, tube mass and 6D variation. Wrong power and missing rotation rejected.')
