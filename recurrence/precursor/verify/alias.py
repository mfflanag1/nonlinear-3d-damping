"""Same temporal frequency, three different orbital harmonics.
Separate the earlier inner-turn contribution using values in the gap.
"""
import numpy as np
from scipy.optimize import root
from scipy.interpolate import PchipInterpolator
from orb import Model, torus
pi=np.pi
def run(k):
    h=Model(k,.008)
    at=.135
    ct=1.44
    e,x,*_=torus(h,at,ct,1024)
    L=2*e*at-h.B(at)
    n=54
    def column(N,L0):
        def fun(y):
            a,c=y
            E,_=h.Eder(a,c)
            return [2*E*a-h.B(a)-L0,2*pi/h.period(a,c,True)[0]-n*x/N]
        z=root(fun,(at,ct),tol=2.e-10)
        assert z.success and np.linalg.norm(fun(z.x))<2.e-9
        a,c=z.x
        _,fr,_,th,r,_,_=torus(h,a,c,4096)
        assert abs(N*fr/(n*x)-1)<1.e-8
        ang=PchipInterpolator(r[:2049],th[:2049])
        def f(R):
            return np.where(R<r[0],0.,np.sin(N*ang(np.maximum(R,r[0]))))
        return np.sqrt(a),f
    a,f=column(n+1,L)
    b,g=column(n-1,L)
    middle=[column(n,L+q) for q in np.linspace(-.00032,.00032,5)]
    radii=np.array([v[0] for v in middle])
    assert a<radii[0]<radii[-1]<b and min(np.diff(radii))>0
    R=np.r_[.5*(a+radii[0]),.5*(radii[:-1]+radii[1:]),
            radii[-1]+.25*(radii[-1]-radii[-2])]
    A=np.stack([p[1](R) for p in middle],axis=1)
    H=np.column_stack((f(R),A))
    truth=np.array([1.,.6,-.4,.2,-.5,.33])
    y=H@truth+2*g(R)
    recovered=np.linalg.solve(H,y)
    blind=np.linalg.solve(A[1:],y[1:])
    missed=np.linalg.norm(blind-truth[1:])
    cond=np.linalg.cond(H)
    err=max(abs(recovered-truth))
    print(f"k={k:.2f} neighboring_turns={a:.6f},{b:.6f} selected={radii[0]:.6f}:{radii[-1]:.6f}"
          f" cond={cond:.2f} recover={err:.2g} missed={missed:.4g}")
    assert err<1.e-8 and missed>.1 and cond<1.e5 and max(abs(g(R)))==0.
    assert np.linalg.matrix_rank(np.column_stack((H[:,1:],H[:,1])))<6
for k in (1.21,2.15,3.2):
    run(k)
print("PASS stellar rows at one frequency, separation in a gap and omitted or duplicate row controls")
