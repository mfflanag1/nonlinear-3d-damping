"""Generate witnesses in double precision. Discovery only.
The separate verifier starts from the decimal files.
"""
import json,os
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.fft import dct
from scipy.special import gammaln,lpmv
from central import central,two
from adjust import Adjust
from maps import T,Trial,Map
from numpy.polynomial.chebyshev import cheb2poly

N=28
K=23
variant=os.environ.get("NEG")=="1"
path=Path(os.environ["SAVE"])
path.mkdir(exist_ok=True)
case=Trial(6,data=central())
q,h,err,smin=Adjust(case).fit(steps=28)
print("projected residual",err)
small=q[:,:2]/np.array([1.,8.])
saved=[]
for (m,l),pair in zip(case.basis,small):
    if m>=0:
        saved.append([int(l),int(m),*[f"{x:.14f}" for x in pair]])
if variant:
    assert saved[-1][:2]==[6,6]
    saved[-1][2]='-0.00010000000000'
print(saved)
data=two(Trial(N,data=central()))
for l,m,*a in saved:
    for p in set([m,-m]):
        data.seed[data.basis.index((p,l))]=np.array(a,float)*[1.,8.]
# The interpolation values are computed separately at Lobatto nodes.
t=T*(1-np.cos(np.pi*np.arange(K+1)/K))/2
t[0],t[-1]=0.,T
def solve():
    y=data.seed.astype(complex).ravel()
    out=[y]
    for i in range(K):
        sol=solve_ivp(data.fun,(t[i],t[i+1]),y,rtol=4.e-14,atol=3.e-19,method='DOP853')
        y=sol.y[:,-1]
        out.append(y)
    return np.array(out)[::-1].reshape(K+1,*data.seed.shape)
a=dct(solve()/[1.,8.],type=1,axis=0)/K
a[0]*=.5
a[-1]*=.5
print('temporal tail',np.linalg.norm(a[-2:]),'angular tail',np.linalg.norm(a[:,data.l>=N-1]))
modes=[]
for l0,(m,l) in enumerate(data.basis):
    if m<0: continue
    cols=[]
    for idx in [0,1]:
        y=a[:,l0,idx]
        vals=[[format(w.real,'.17e'),format(w.imag,'.17e') if m else "0"] for w in y]
        cols.append(vals)
    modes.append([int(l),int(m),cols])
(path/'population.json').write_text(json.dumps(dict(N=N,K=K,initial=saved,modes=modes),separators=(',',':'))+'\n')

class CMap(Map):
    def __init__(self,c):
        super().__init__(c,None)
        self.rows=2
        self.A=np.einsum("ma,tma->tm",self.k,a[:,self.idx]*[1.,8.])
    def coeff(self,t):
        return np.polynomial.chebyshev.chebval(2*t/T-1,self.A)
H=CMap(data)
p0=np.pi/12
g=H.graph(np.array([p0]),np.array([.37]),tol=1.e-12)
print("p,E,t",g)
H.rows=2
zc=round(g[0][0],8)
def trajectory(p,z,parts=3,deg=11):
    y=np.array([p,z])
    polys=[]
    for rep in range(3):
        for step in range(2*parts):
            rev=step>=parts
            a1=step if not rev else 2*parts-step
            a2=a1+(-1 if rev else 1)
            u=T*a1/parts
            v=T*a2/parts
            nodes=u+(v-u)*(.5+.5*np.cos(np.pi*np.arange(deg+1)/deg))
            nodes[0],nodes[-1]=v,u
            out=solve_ivp(H.vel,(u,v),y,rtol=5.e-14,atol=5.e-16,method='DOP853',t_eval=nodes[::-1])
            vals=out.y[:,::-1]
            b=dct(vals,type=1,axis=1)/deg
            b[:,0]*=.5
            b[:,-1]*=.5
            polys.append([[format(w,'.17e') for w in cheb2poly(u)] for u in b])
            y=out.y[:,-1].copy()
            if step==parts-1: y[0]=2*np.pi/3-y[0]
            if step==2*parts-1: y[0]*=-1
    print("z0",z,"res",y-np.array([p-2*np.pi,z]))
    return polys
parts=3
trials=[]
for z0 in [zc-6.e-6,zc+6.e-6]:
    trials.append([f"{z0:.8f}",trajectory(p0,z0,parts,11)])
(path/'paths.json').write_text(json.dumps(dict(parts=parts,trials=trials),separators=(',',':'))+'\n')
