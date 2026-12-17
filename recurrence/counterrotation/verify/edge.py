"""Integrate the stellar trajectories in Cartesian variables, starting at apocentre.
Check the diameter limit and the nontrivial slow Fourier coefficient without using
the return-subtraction formula in the orbit integrations."""
from star import Star,gauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import numpy as np

def diameter(st,E,N=128):
    hi=brentq(lambda r:st.U(r)-E,1.e-8,1.)
    q,w=gauss(N)
    a=np.pi*(1+q)/2
    u=hi**2*np.sin(a/2)**2
    # Divided differences. Avoid cancellation in the central Lane-Emden series.
    def sec(s):
        n=st.n
        z=st.rc**2*s
        core=st.rc**3/st.mc*(1/6-z*(n/120-z*(n*(8*n-5)/15120-z*n*(122*n*n-183*n+70)/3265920)))
        return np.where(z<.006,core,(st.U(np.sqrt(s))-st.U(0.))/s)
    b=hi**2
    inv=np.sqrt((b-u)/(2*(b*sec(b)-u*sec(u))))
    inv0=1./np.sqrt(2*sec(b))
    T=np.pi/2*(w@inv)
    H=np.pi*w@((sec(u)-sec(b))/(b-u)*inv*inv0/(1/inv+1/inv0))
    return T,2*H/T,np.pi/2*w*inv/T,u

def run(k):
    st=Star(k)
    R=1.25/st.rc
    e=st.U(R)
    T,g,wt,u=diameter(st,e)
    assert e < -1 and g>0
    expected=-wt@u/R**2
    vc=st.mass(R)/R
    def flow(t,y):
        x=y[:2]
        return np.r_[y[2:],-st.mass(np.linalg.norm(x))*x/np.linalg.norm(x)**3]
    def apo(t,y):
        return np.dot(y[:2],y[2:])
    apo.direction=-1
    for d in (.1,.025,.00625):
        j=d*R*np.sqrt(vc)
        r=brentq(lambda s:st.U(s)+j*j/(2*s*s)-e,.8*R,R)
        sol=solve_ivp(flow,[0,1.4*T],[r,0.,0.,j/r],events=apo,method="DOP853",
                      rtol=4e-13,atol=3e-15,dense_output=True,max_step=T/70)
        assert sol.success
        period=sol.t_events[0][-1]
        advance=np.angle(sol.sol(period)[0]+1j*sol.sol(period)[1])%(2*np.pi)
        freq=(2*advance-2*np.pi)/period
        x,w=gauss(96)
        t=x*period/2
        # Reflection about the apoapsis gives both halves.
        y=sol.sol(abs(t))
        z=-(y[0]+1j*np.sign(t)*y[1])
        # Orienting the pericentre at zero instead rotates by advance/2.
        osc=(z/R)**2*np.exp(1j*(advance-freq*(t+period/2)))
        coeff=.5*(w@osc)
        wrong=.5*w@((abs(z)/R)**2*np.exp(-1j*freq*(t+period/2)))
        err=abs(coeff-expected)
        print("k %.2f scale %.5f slope ratio %.8f coefficient %.7f error %.3g control %.3g"%
              (k,d,freq/j/g,coeff.real,err,abs(wrong-expected)))
        assert abs(coeff.imag)<2.e-9 and freq>0
        if d<.01:
            assert abs(freq/j/g-1)<.002 and err<.002 and abs(wrong-expected)>.3
if __name__=='__main__':
    for k in (1.05,1.5,2.4,3.25):
        run(k)
    print("PASS Cartesian frequency slope and slow-channel limit on four Lane-Emden stars.")
