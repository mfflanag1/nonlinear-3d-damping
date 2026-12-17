"""Stellar fixed-radius derivatives and the cancellation at repeated periods.
Differentiate the physical-time flow, not the angle coordinates.
"""
import numpy as np
from scipy.optimize import brentq
from orb import Model,torus
def run(k,a,b):
    M=Model(k,.0075)
    E,x,oe,theta,r,wb,V=torus(M,a,b,2048)
    L=2*a*E-M.B(a)
    p,grad=M.period(a,b,True)
    s=.48*a+.52*b
    R=np.sqrt(s)
    w=np.sqrt(2*E-M.B(s)/s-L/s)
    # First route: differentiate the turning points and shooting time.
    t=np.array([a,b])
    dl=(1-t/s)/(2*E-M.P(t))
    ol=-x/p*grad@dl
    ow=w*oe
    assert ol<0 and min(dl)>0
    # Second route: change velocity and angular momentum at fixed r.
    def freq(w0,L0):
        E0=.5*(w0*w0+L0/s+M.B(s)/s)
        def root(t0): return 2*E0*t0-M.B(t0)-L0
        a0=brentq(root,0,s,xtol=1.e-14)
        b0=brentq(root,s,4*b,xtol=1.e-14)
        return 2*np.pi/M.period(a0,b0,True)[0]
    h=min(1.e-5,L*.08)
    err1=abs((freq(w,L+h)-freq(w,L-h))/(2*h*ol)-1)
    h=2.e-5
    err2=abs((freq(w+h,L)-freq(w-h,L))/(2*h*ow)-1)
    def dflow(u):
        _,q,A=M.shoot(s,R*w,E,u,small=True)
        return np.array([R*A[0,1]+w*A[0,2],A[0,2]/(2*s)])/(2*np.sqrt(q[0]))
    lag=.19*p
    d0=dflow(lag)
    d1=dflow(lag+p)
    jumps=[]
    for j in (5,13):
        dn=dflow(lag+j*p)
        jumps.append([np.linalg.norm(dn-d0-j*(d1-d0)),
                      abs((dn-d0)@np.array([ol,-ow])),
                      abs(dn[0]-d0[0]),abs((dn-d0)@np.array([ol,ow]))])
    err,can,bad,flip=np.max(jumps,axis=0)
    print(f"k={k:.2f} a={a:.5f} b={b:.2f} fixed_r_error={max(err1,err2):.3g} "
          f"linear={err:.3g} along_level={can:.3g} no_correction={bad:.3g} wrong_sign={flip:.3g}")
    assert max(err1,err2)<4.e-4 and max(err,can)<4.e-6
    assert min(bad,flip)>.0001
for k in (1.07,1.5,2.45,3.4):
    for a in (.00025,.18):
        run(k,a,1.31)
print("PASS stellar shooting versus finite changes, period subtraction and fixed-frequency cancellation")

