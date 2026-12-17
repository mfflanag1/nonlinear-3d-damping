"""Floating convergence probes for the finite-width k=3/2 seed.
Separate angular, action, star, background and time changes. This file
is experimental and no output of it is read by the certificate.
"""
from maps import Trial,Map,T,alpha
from adjust import Adjust
from stellar import assemble
import numpy as np
from scipy.optimize import brentq
from contextlib import redirect_stdout
from io import StringIO

p=np.array([0.,np.pi/12,np.pi/6,np.pi/2])
z=np.array([.31,.373,.52,.80])


def assess(c,initial,rtol=2.e-12,eight=False):
    h=c.integrate(initial,8*T if eight else T,rtol)
    a=Map(c,h)
    u,E,tr,shear,det=a.graph(p,z,tol=rtol)
    assert max(abs(det))<3.e-7 and np.min(abs(shear))>.25
    assert abs(E[0])+abs(E[-1])<1.e-7
    print(f"  paired z={u[1]:.9f} dz={E[1]:+.8e} tr0-2={tr[0]:+.7e} tr90-2={tr[-1]:+.7e}")
    if eight:
        uu,e,t,b,d=a.graph(p,z,'eight',tol=rtol)
        print(f"  direct z={uu[1]:.9f} dz={e[1]:+.8e} at phi=0 dz={e[0]:+.8e} max |det-1|={max(abs(d)):.2e}")
        assert max(abs(d))<2.e-6
    return np.array([u[1],E[1],tr[0],tr[-1]]+([uu[1],e[1],e[0]] if eight else []))


def refine():
    records={}
    for name,N,M,Nb,Na,L,tol,direct in [
        ('time1',8,220,18,3,5,5.e-9,True),
        ('time2',8,220,18,3,5,2.e-12,True),
        ('ang',12,220,18,3,5,2.e-12,True),
        ('a20',20,220,18,3,5,1.e-11,True),
        ('a24',24,220,18,3,5,1.e-11,True),
        ('rad',12,440,18,3,5,2.e-12,True),
        ('pol',12,440,32,3,5,2.e-12,True),
        ('patch',12,440,32,5,5,2.e-12,True),
        ('launch',12,440,32,3,9,2.e-12,False)]:
        print(f"{name} Lmax={N} radial={M} occupation={Nb}x{Nb} patches=3x{Na}x{Na} seed={L} tol={tol:.1e}")
        with redirect_stdout(StringIO()):
            c=Trial(N,M,Nb,Na,L)
        val=assess(c,c.seed,tol,direct)
        assert 3.4e-4<val[1]<3.7e-4 and val[2]<-.002 and val[3]>.002
        if direct: assert abs(val[5])>1.e-3 and abs(val[6])>2.e-3
        records[name]=val
    assert max(abs(records['time1']-records['time2']))<2.e-7
    assert max(abs(records['ang'][:4]-records['time2'][:4]))<5.e-5
    assert max(abs(records['ang'][4:]-records['time2'][4:]))>2.e-4  # control
    assert max(abs(records['a20']-records['a24']))<1.e-6
    assert max(abs(records['patch']-records['pol']))<6.e-5
    print("PASS paired orbit, independently evolved eight-step map and refinement checks")


def correct():
    data=assemble(1.5,300,22,3)
    for N in [6,8]:
        c=Trial(N,data=data)
        a=Adjust(c)
        q,h,res,sval=a.fit(steps=14)
        assert res<3.e-12
        print("projected through",N)
        feedback=assess(c,q,eight=True)
        assert abs(feedback[1])>.0009
        fine=Trial(12,data=data)
        new=np.zeros_like(fine.seed)
        new[:len(q)]=q
        reference=fine.integrate(new)
        unresolved=np.linalg.norm(fine.odd(reference.y[:,-1].reshape(new.shape))/a.qscale)
        print(f"  same launch at cutoff 12, normalized odd norm {unresolved:.6e}")
        assert unresolved>1.e-5
        value=assess(fine,new)
        assert value[1]<-5.e-4
        # Shearing only the sixth harmonic, holding all other initial
        # components at the projected solution.
        jj=fine.basis.index((6,6))
        kk=fine.basis.index((-6,6))
        probe=np.array([np.pi/12])
        def evaluate(t,read=False):
            mix=new.copy()
            mix[[jj,kk],:]=new[[jj,kk],:]*t
            h=fine.integrate(mix)
            u,E,tr,B,det=Map(fine,h).graph(probe,np.array([.373]),tol=3.e-11)
            if read:
                print(f"  scale {t:.8e}, observed dz {E[0]:+.2e}")
                return assess(fine,mix)
            return E[0]
        if N==6:
            assert evaluate(-1.)>0
            root=brentq(evaluate,-1.,1.,xtol=2.e-10)
            remaining=evaluate(root,True)
            assert abs(remaining[1])<1.e-9 and max(abs(remaining[2:]))>1.e-6
    print("PASS projected closures rejected by characteristics and angular refinement")


if __name__=='__main__':
    refine()
    correct()
