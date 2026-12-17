"""Direct radial matrices at fixed orbital frequency on actual stellar slices."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from orb import Model,torus
pi=np.pi

def slice_grid(k):
    m=Model(k,.008)
    # Divided differences, with quadratic endpoint extrapolation in angle.
    phi=np.linspace(0,pi,2049)
    def calc(a,c,full=False):
        E,_=m.Eder(a,c)
        s=a+(c-a)*np.sin(phi/2)**2
        j=2*E*a-m.B(a)
        z=s[1:-1]
        Q=(2*E*z-m.B(z)-j)/((z-a)*(c-z))
        d=1/np.sqrt(Q)
        vals=np.r_[(4*d[0]-d[1])/3,d,(4*d[-1]-d[-2])/3]
        th=cumulative_simpson(vals,x=phi,initial=0)
        x=2*pi/th[-1]
        return (E,j,x,np.sqrt(s),th*x/2) if full else x
    x=calc(.12,1.4)
    assert abs(x-torus(m,.12,1.4,1024)[1])<2.e-7
    rows=[]
    for a in np.linspace(.032,.30,321):
        c=brentq(lambda y:calc(a,y)-x,.67,2.45,xtol=1.e-11)
        E,j,o,r,angle=calc(a,c,True)
        assert E<m.e0 and abs(o/x-1)<1.e-7
        rows.append((j,PchipInterpolator(r,angle,extrapolate=False)))
    return x,rows

def norms(x,rows,nr):
    dj=np.gradient([r[0] for r in rows])
    assert min(dj)>0
    dj[[0,-1]]*=.5
    r=np.linspace(.11,1.42,nr)
    th=np.array([ip(r) for j,ip in rows])
    th=np.nan_to_num(th)
    W=x/pi*np.sqrt(dj[:,None]*(r[1]-r[0]))/r
    def top(A):
        return np.sqrt(np.linalg.eigvalsh(A@A.T)[-1])
    v=[]
    for j in (16,32,64,128,256):
        true=top(W*np.sin(j*th))
        frozen=top(W*np.sin(j*th[len(rows)//2]))
        v.append((true,frozen))
    return np.array(v)
for k in (1.24,2.1,3.31):
    freq,table=slice_grid(k)
    coarse=norms(freq,table[::2],4800)
    fine=norms(freq,table,9600)
    n=16*2.**np.arange(len(fine))
    p=[np.polyfit(np.log(n),np.log(col),1)[0] for col in fine.T]
    c=max(abs(coarse[:,0]/fine[:,0]-1))
    print(f"k={k:.2f} frequency={freq:.7f} slopes={p[0]:.4f},{p[1]:.4f} grid={c:.4g} "
          +"sqrt_n_times_norm="+" ".join(f"{z:.4f}" for z in np.sqrt(n)*fine[:,0]))
    assert -.67<p[0]<-.32 and abs(p[1])<.06 and c<.16
print("PASS half-derivative stellar slice test with independently shot period and frozen-angle control")

