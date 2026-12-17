"""Unforced scalar two-species model, g_2 collision. Test the distinction
between a widening force signal and a larger late time-square norm. This is
a different mean field, not a stellar simulation or verification of a limit.
"""
import numpy as np
def solve(T,dt,ny,nth,delta,alpha=.43):
    sig=.092
    om=2+np.linspace(-.65,.65,ny)[None,:,None]
    ph=2*np.pi*np.arange(nth)[None,None,:]/nth
    tag=np.array([-1.,1.])[:,None,None]
    wt=np.exp(-.5*((om-2)/sig)**2)
    wt*=.008/(2*nth*wt.sum())
    base=wt*(1+alpha*tag*np.cos(ph))
    packet=wt*tag*np.cos(2*(ph+T*om))
    mass=base+(delta/T)*packet
    assert mass.min()>0
    th=ph+0*mass
    d=np.zeros_like(th)
    n=round((2*T+28)/dt)
    t=np.arange(n)*dt
    val=np.empty(n)
    for i,u in enumerate(t):
        c=np.cos(th)
        s=np.sin(th)
        val[i]=(mass*(c+.9*tag*(2*c*c-1))).sum()
        d+=(dt if i else dt/2)*val[i]*s*(1+3.6*tag*c)
        th+=dt*(om+d)
    def l2(J): return (dt*(val[J]@val[J]))**.5
    late=t>=T+35
    return np.array([T*l2(abs(t-T)<15)/delta,
            T*l2(late)/delta**.5, max(abs(val[late]))/delta,
            t[late][np.argmax(abs(val[late]))]/T])
delta=.04
values=[]
for args in [(64,.1,220,12),(96,.1,280,12),(144,.1,360,12),(144,.05,440,16)]:
    r=solve(*args,delta)
    values.append(r)
    print(f"T={args[0]} dt={args[1]:.2f} grid={args[2]}x{args[3]} "
          f"T_in/delta={r[0]:.8f} T_out/sqrt_delta={r[1]:.8f} late_peak/delta={r[2]:.7f} center/T={r[3]:.6f}")
ctrl=solve(144,.1,360,12,delta,alpha=0.)
change=max(abs(values[-2][:3]/values[-1][:3]-1))
print(f"grid_change={change:.4g} late_without_winding={ctrl[1]/values[-2][1]:.4g}")
assert change<.015 and abs(r[3]-2)<.04 and ctrl[1]<.05*r[1]
assert max(abs(q[0]/r[0]-1) for q in values)<.015 and r[1]>1.8*values[0][1]
print("PASS finite scalar nonlinear feedback, matched first profiles, later physical peak and no-winding control")

