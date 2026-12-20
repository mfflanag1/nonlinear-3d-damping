"""Offline diagnostic driver. Only the rational start-data tests carry over to exact trials."""
import json
import sys
import pathlib
import numpy as np
from star import BASE,build,demand
from trial import run,loadlib,Transport

def setup_check(model):
    rays, rows, f, center = model
    wt = rays[1,1]['wt']
    _,Q = rows[0]
    S = np.eye(len(f))+2j*Q
    demand(np.max(abs(f-S@f.conjugate()))<1e-11,"outgoing forced phase")
    demand(np.max(abs(f-(np.eye(len(f))-2j*Q)@f.conjugate()))>.1,
           "reversed outgoing phase mutant")
    demand(np.max(abs(center-f))<.0001,"center projection")
    nu = rays[1,1]['twist']
    demand(19.73 < -wt@nu < 19.75,"twist mass")
    demand(34.7 < wt.sum() < 34.8,"arc mass")
    if len(f)==24:
        dat = json.loads((BASE/'diagnostics'/'principal24.json').read_text())
        qa,qb = np.array(dat[4]),np.array(dat[5])
        fa,fb = np.array(dat[2]),np.array(dat[3])
        demand(np.max(abs(qa+1j*qb-Q))<.00035,"16B Q check")
        demand(np.max(abs(fa+1j*fb-f))<.00002,"16B forced check")
        demand(np.max(abs(np.array(dat[0])-wt))<.00005,"16B weight check")
    G = wt@abs(f)**2
    print(f"labels={len(wt)} alpha={np.sqrt(2*np.max(abs(nu*f))):.6f} G={G:.7f}"
          +f" max center projection={np.max(abs(center-f)):.2e}")

def kernel_check(libpath):
    """Independent reference permutation, conjugate extension and direct DFT kick."""
    rng = np.random.default_rng(507)
    data = dict(wt=np.array([.1,.2]), twist=np.array([-.7,-1.8]))
    n=16
    v = Transport(loadlib(libpath),.0625,2,(n,1),4,data)
    v.z[:] = rng.normal(size=v.z.shape)+1j*rng.normal(size=v.z.shape)
    v.z[:,:,n//2]=0
    v.q[:] = .1*(rng.normal(size=v.q.shape)+1j*rng.normal(size=v.q.shape))
    v.prev[:] = v.q
    b = np.zeros_like(v.z)
    for k in range(v.slots):
        for j in range(1-n//2,n//2):
            i = k+j
            if i<0:
                b[:,k,j] = np.conj(v.z[:,-1-i,-j]-
                                (2j*np.pi*v.q[-j-1] if -j<=4 else 0))
            elif i<v.slots:
                b[:,k,j] = v.z[:,i,j]
    x = np.arange(n)
    U = np.exp(2j*np.pi*x[:,None]*x[None,:]/n)
    l = np.arange(1,5)
    grad = -2*((v.q.T*l)@U[l]).imag
    phase = v.h**2*(np.arange(v.slots)+.5)[None,:,None]*v.twist[:,None,None]*grad[:,None,:]
    def ref(sign):
        r = ((b@U)*np.exp(sign*1j*phase))@U.conj()/n
        r[:,:,n//2] = 0
        return r
    v.shift()
    demand(np.max(abs(v.z-ref(1)))<1e-11,"C stream and kick vs direct DFT")
    demand(np.max(abs(v.z-ref(-1)))>.01,"reversed kick mutant")

def grid(scratch,model,cut,h,ma,se,save=False,curves=None):
    kw = dict(trial_path=scratch/'traces.npz') if save else {}
    v = run(model,cut,h,ma,se,12,scratch/'kick.dylib',probe=save,**kw)
    if curves is not None:
        curves.append(v['work'][::round(.15/h)])
        if save:
            curves.append(v['stored'])
    values = v['work'][[round(s/h) for s in (3,6,7.5,9,10.5,12)]]
    lost = v['loss'].sum()
    defect = abs(values[-1]-lost-v['spectrum'].sum())
    independent = values[2]-v['partial'][:2].sum()-v['spectrum'].sum()
    count = sum(1 for r,l in model[0] if r<=cut)
    suffix = ' '.join(f'{x:.5f}' for x in values)
    print(f'{2*cut:2} {count:2} {h:.3f} {ma[0]:3}/{ma[1]:2} {se[0]:2}/{se[1]:2} '
          +suffix+f"   {v['loss'][0]:.5f} {v['loss'][1]:.5f} {independent:.5f}",
          flush=True)
    demand(defect<2e-9,'crossing budget vs Parseval and both exits')
    demand(values[2]-values[-1]>1.3,'sampled drop')
    demand(independent>1.3,'retained norm drop')
    if save:
        print('max |applied amplitude| p=2,4,...,24')
        print(' '.join(f'{x:.4e}' for x in v["hits"][:cut]))
        print('max |omitted feedback| p=26,28,30,32')
        print(' '.join(f'{x:.4e}' for x in v["hits"][cut:]))
        print(f"secondary stored energy at 7.5 and 12: {v['partial'][2]:.6f} {v['spectrum'][1:].sum():.6f}")
        print(f"both accumulated exits by 7.5: {v['partial'][:2].sum():.6f}")
        demand(count==63 and len(v['hits'])==16,"all occupied branches")
        demand(v['hits'][12]>1.e-6 and v['hits'][15]>1.e-6,"omitted-row mutant")
        demand(lost>.15,"erase escaped energy mutant")
    return values

def main(scratch):
    print("Finite binary64 diagnostic at k=1; exact-wave error unknown.")
    print("D0 rays h  angle/width (principal, other)  scaled work at 3 6 7.5 9 10.5 12  edge Nyquist stored-drop")
    lib = scratch/'kick.dylib'
    kernel_check(lib)
    a = build(8,16,28,28,56,42,96)
    setup_check(a)
    curves = [.15*np.arange(81)]
    c = []
    for n in (1,2,4,6,8):
        c.append(grid(scratch,a,n,.075,(64,18),(16,6),curves=curves if n<=2 else None))
    demand(np.max(abs(c[0]-c[-1]))>.75,'delete overtone mutant')
    z = run(a,2,.075,(64,18),(16,6),6,lib,clock=0)
    demand(abs(z['work'][-1]-6)<1.e-11 and abs(c[1][1]-6)>.4,
           'zero twist mutant')
    bad = run(a,2,.075,(64,18),(16,6),6,lib,feedback=-1.)
    demand(abs(bad['work'][-1]-bad['loss'].sum()-bad['spectrum'].sum())>.05,
           'feedback sign mutant')
    b = build(16,24,40,36,72,64,128)
    setup_check(b)
    high = grid(scratch,b,12,.05,(128,48),(32,9),True,curves)
    np.savetxt(scratch/'work.dat',np.asarray(curves).T,fmt='%.6f')
    low = grid(scratch,b,6,.05,(128,48),(16,6))
    half = grid(scratch,b,6,.025,(128,48),(16,6))
    mid = grid(scratch,b,8,.05,(128,48),(32,9))
    demand(np.max(abs(low-half))<.05,'time refinement')
    demand(np.max(abs(mid-high))<.01,'row refinement')
    demand(np.max(abs(c[-1]-mid))<.25,'cross-grid check')
    print("PASS discrete flux, independent DFT, 16B comparison, refinement, seven mutants")

if __name__=="__main__":
    main(pathlib.Path(sys.argv[1]).resolve())
