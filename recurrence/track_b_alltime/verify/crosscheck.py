"""Falsifiers for the coefficient tables, separate from the integer lower sum."""
from pathlib import Path
import subprocess
import sys
import numpy as np
from scipy.integrate import solve_ivp

work=Path(sys.argv[1])
def read(path):
    with path.open() as f:
        Q,H,N,J=map(int,f.readline().split())
        # The angular and trigonometric tail is not used in this ODE comparison.
        rows=np.loadtxt(f,dtype=np.int64,max_rows=30*H+1)
    assert rows.shape==(30*H+1,6)
    return Q,H,rows.reshape((len(rows),3,2))

for case,k in [('edge',1.),('interior',1.01)]:
    Q,H,lo=read(work/(case+'.in'))
    out=work/(case+'-224.in')
    subprocess.run([sys.executable,'-B','verify/tables.py',str(out),case,'224'],
                   check=True,stdout=subprocess.DEVNULL)
    q,h,hi=read(out)
    assert (q,h)==(Q,H)
    assert np.all(np.maximum(lo[:,:,0],hi[:,:,0])<=np.minimum(lo[:,:,1],hi[:,:,1]))
    print(case,"144 vs 224 bit all",3*len(lo),"table intervals intersect")
    # Alternative dependent variable u(r)=r theta(r), u''=-r (u/r)_+^n.
    # Evaluate at both ends of the k interval. Allow 3e-10 absolute FP slack.
    r=np.sqrt(np.arange(1,len(lo))/H)
    for offset in [0.,1.e-10]:
        n=k+offset+1.5
        def rhs(r,z):
            return z[1],-r*max(0,z[0]/r)**n if r else 0.
        sol=solve_ivp(rhs,(0,r[-1]),[0,1],t_eval=r,method='DOP853',max_step=.008,
                      rtol=3.e-14,atol=1.e-15)
        assert sol.success
        u,v=sol.y
        ref=np.column_stack([2*r*u,u/r+v,np.exp(-r**2/5)])
        def outside(reference):
            return np.maximum(lo[1:,:,0]/Q-reference, reference-lo[1:,:,1]/Q)
        assert np.max(outside(ref))<=3.e-10
        bad=ref.copy()
        bad[:,1]=2*v
        assert np.max(outside(bad))>0.01
        print(f"k={k+offset:.10f} alternate ODE at {len(r)} nodes within FP slack")
        print("EXPECTED FAIL | derivative 2u' for A instead of u/r+u'")
print("PASS ODE checks. Higher precision uses same recurrence. SciPy is not a proof.")

