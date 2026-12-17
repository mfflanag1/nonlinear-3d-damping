"""Numerical check of the paired action formula. Run from area_test.
The frozen packet provides the finite stellar and angular discretization.
"""
from pathlib import Path
import sys
from io import StringIO
from contextlib import redirect_stdout
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre, lpmv
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'fixed_angle'/'verify'))
from maps import Trial, Map, T, alpha


def gap(y):
    return y[-1]-y[0]


def test(c, scale, panels, perturb=None, drift=None):
    initial=(1+scale)*c.seed if perturb is None else c.seed+scale*perturb
    flow=c.integrate(initial,T,rtol=3.e-13)
    m=Map(c,flow)
    x,w=roots_legendre(panels)
    p=np.r_[0.,(x+1)*np.pi/4,np.pi/2]
    z,E,tr,shear,det=m.graph(p,.45-.14*np.cos(2*p),tol=7.e-13,steps=10)
    assert np.max(np.abs(det))<1.e-8 and np.max(shear)<-.05
    integral=np.pi/4*(w@E[1:-1])
    # Reintegrate trajectory and action, no tangent matrix or graph residual in the ODE.
    def field(t,p,z):
        a=m.coeff(t)
        lat=m.ys*lpmv(m.m,m.l,z[:,None])
        az=np.exp(1j*p[:,None]*m.m)
        return 2*np.real((az*lat)@a)
    def segment(y,back):
        def ode(t,flat):
            p,z=flat.reshape(4,-1)[:2]
            assert np.max(abs(z))<.99
            phase=np.exp(1j*p[:,None]*m.m)*m.coeff(t)
            lat=m.ys*lpmv(m.m,m.l,z[:,None])
            up=m.ys*lpmv(m.m,m.l+1,z[:,None])
            dz=((m.l+1)*z[:,None]*lat-(m.l+1-m.m)*up)/(1-z[:,None]**2)
            H=2*(phase.real*lat).sum(axis=1)
            dp=2*(phase.real*dz).sum(axis=1)
            dh=2*(phase.imag*m.m*lat).sum(axis=1)
            d=0*p if drift is None else 2*np.real((np.exp(1j*p[:,None]*m.m)*lat)@drift(t))
            sign=-1 if back else 1
            return np.stack([dp,dh,sign*(z*dp-H),-sign*d]).ravel()
        sol=solve_ivp(ode,(T,0.) if back else (0.,T),y.ravel(),method='DOP853',
                      rtol=2.e-13,atol=4.e-15)
        assert sol.success
        return sol.y[:,-1].reshape(4,-1)
    y=np.stack([p,z,0*p,0*p])
    terminal_plus=0*p
    terminal_minus=0*p
    wrong=0*p
    for j in range(3):
        base=y[2].copy()
        y=segment(y,False)
        mid=y[2].copy()
        terminal_plus+=field(T,y[0],y[1])
        y[0]=2*alpha-y[0]
        terminal_minus+=field(T,y[0],y[1])
        y=segment(y,True)
        wrong+=2*mid-base-y[2]
        y[0]*=-1
    assert max(abs(y[0]+2*np.pi-p))<1.e-9 and max(abs(y[1]-z-E))<1.e-9
    return np.array([gap(y[2]),integral,gap(wrong),-T*gap(terminal_plus+terminal_minus),
                     -T*gap(terminal_plus-terminal_minus),np.max(shear),max(abs(E[[0,-1]])),gap(y[3])])


def main():
    for L,cells,occ in [(8,220,18),(12,220,18),(12,440,32)]:
        with redirect_stdout(StringIO()):
            c=Trial(L,cells,occ,3)
        print(f"radial {cells} background {occ}x{occ}",flush=True)
        for k in (12,24):
            A,Q,W,S,B,sh,close,_=test(c,0.,k)
            print(f'cutoff {L} nodes {k} A {A:+.10e} integral {Q:+.10e} wrong {W:+.7e} shear {sh:+.4f} ends {close:.2e}',flush=True)
        assert 8.e-5<A<1.2e-4 and abs(A-Q)<1.e-10 and abs(A-W)>8.e-5 and close<1.e-8
        for step in (1.e-3,1.e-4):
            d=(test(c,step,4)[0]-test(c,-step,4)[0])/(2*step)
            print(f'scale step {step:.0e} slope {d:+.9e} predicted {S:+.9e} wrong {B:+.7e} error {abs(d-S):.2e}',flush=True)


        assert abs(d-S)<2.e-9 and abs(d-B)>3.e-4
        # A second, non-scaling perturbation at fixed degree two and spin.
        h=np.zeros_like(c.seed)
        for sign in (-1,1):
            idx=c.basis.index((sign*6,6))
            h[idx,:9]=(c.j*abs(c.b))[:9]
        assert np.linalg.norm(h)>0 and np.all(h[c.l<=2]==0)
        for eps in [1.e-4,1.e-5]:
            plus=Map(c,c.integrate(c.seed+eps*h,T,rtol=3.e-13))
            minus=Map(c,c.integrate(c.seed-eps*h,T,rtol=3.e-13))
            def deriv(t):return (plus.coeff(t)-minus.coeff(t))/(2*eps)
            predicted=test(c,0.,4,drift=deriv)[-1]
            direct=(test(c,eps,4,h)[0]-test(c,-eps,4,h)[0])/(2*eps)
            print(f'sixth step {eps:.0e} slope {direct:+.9e} predicted {predicted:+.9e} error {abs(direct-predicted):.2e} tangent zero {-A/direct:+.7e}',flush=True)
        assert abs(direct-predicted)<2.e-6 and abs(predicted)>.001
    print('PASS signed action, reflected signs, scale and sixth-harmonic responses')

if __name__=='__main__':
    main()
