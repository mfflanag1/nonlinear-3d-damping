"""Integrate the matched core in Cartesian coordinates across the no-twist region."""
import numpy as np
from scipy.integrate import solve_ivp
from orbits import Star,pi


def sample(model,b,s,patched=True):
    # x=b*(.45,.20), v=(0,s). The interior has exact central frequency one.
    def rhs(t,state):
        x,y,u,v=state
        r=np.hypot(x,y)
        z=r/b-1.
        if patched and z<=0:
            K=1.
        elif not patched or z>=1:
            K=model.phi(r,1)/r
        else:
            # C4 potential interpolation with beta(5,5) transition.
            f=z**5*(126-420*z+540*z**2-315*z**3+70*z**4)
            df=630*z**4*(1-z)**4/b
            K=1.+f*(model.phi(r,1)/r-1.)+df*(model.W(r)-r*r/2)/r
        return u,v,-K*x,-K*y
    def outer(t,state):
        return np.dot(state[:2],state[2:])
    outer.terminal=2
    outer.direction=-1
    sol=solve_ivp(rhs,(0.,17.),[.45*b,.2*b,0.,s],method="DOP853",
                  rtol=5.e-13,atol=8.e-15,max_step=.11,events=outer)
    t1,t2=sol.t_events[0]
    a,h=sol.y_events[0][:,:2]@[1.,1j]
    return np.array([pi/(t2-t1),np.angle(-h/a)/(t2-t1)])


def check(k):
    S=Star(k)
    print(f"k {k}")
    for b in [.035,.018,.009]:
        def base(s):
            return pi/S.periods(s*s/2,0.)[0]
        # Check the lost twist and its recovery at a larger speed.
        flat=max(np.max(abs(sample(S,b,t*b)-[1.,0.])) for t in [.32,.62,.79])
        stellar=abs(np.diff([sample(S,b,t*b,False)[0] for t in [.32,.79]])[0])
        assert flat<2.e-10 and stellar>.08*b**2
        bounds=[]
        for s in [6*b,13*b,.59,1.02]:
            f,d=sample(S,b,s)
            bounds.append([abs(f-base(s))/b**2,abs(d)/(b*s+b**2),(1-f-2*d)/s**2])
        e,p,q=np.array(bounds).T
        # Actual detuning slope and curvature at an interior speed.
        h=.002
        a,t,u=[sample(S,b,.74+sh)@[1.,2.] for sh in [-h,0.,h]]
        slope=(u-a)/(2*h)
        curvature=(u+a-2*t)/h**2
        control=(base(.74+h)-base(.74-h))/(2*h)
        print(f"b {b:.3f}, harmonic {flat:.1e}, unpatched spread {stellar:.2e}, "
              f"freq {max(e):.4f}, drift {max(p):.4f}, min detuning {min(q):.4f}, "
              f"slope err {abs(slope-control):.4f}, curvature {curvature:.4f}")
        assert max(e)<2 and max(p)<1 and min(q)>.10
        assert slope<-.25 and abs(slope-control)<1.5*b and abs(curvature)<5.


if __name__=="__main__":
    check(1.12)
    check(2.95)
    print("PASS matched central plateau loses twist and crossing frequencies recover detuning")
