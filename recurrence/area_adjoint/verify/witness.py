"""Discovery only. The certificate reads decimal files and imports no solver.
Continue the frozen two angular endpoints, independently at each Lobatto knot.
"""
from shots import Path, np, T, Trial, solve_ivp
from central import central, two
from scipy.fft import dct
import json, sys

def write(directory):
    directory.mkdir(exist_ok=True,parents=True)
    c=two(Trial(28,data=central()))
    K=23
    t=T*(1-np.cos(np.pi*np.arange(K+1)/K))/2
    t[0],t[-1]=0.,T
    for s,label in enumerate(('data','second')):
        inputs=json.loads((Path(__file__).resolve().parents[2]/'fixed_angle'/'verify'/label/'population.json').read_text())
        for l,m,*a in inputs['initial']:
            for p in set([m,-m]):c.seed[c.basis.index((p,l))]=np.array(a,float)*[1.,8.]
        y=c.seed.astype(complex).ravel()
        for j in range(1,5):
            out=[y]
            for k in range(K):
                sol=solve_ivp(c.fun,(t[k],t[k+1]),y,rtol=4.e-14,atol=3.e-19,method='DOP853')
                assert sol.success
                y=sol.y[:,-1]
                out.append(y)
            vals=np.array(out)[::-1].reshape(K+1,*c.seed.shape)
            a=dct(vals/[1.,8.],type=1,axis=0)/K
            a[[0,-1]]*=.5
            print(j,s,'time tail',np.linalg.norm(a[-2:]),'last degrees',np.linalg.norm(a[:,c.l>=27]))
            modes=[]
            for i,(m,l) in enumerate(c.basis):
                if m<0:continue
                col=[[[format(w.real,'.17e'),format(w.imag,'.17e') if m else "0"] for w in a[:,i,p]] for p in [0,1]]
                modes.append([int(l),int(m),col])
            result=dict(N=28,K=K,initial=inputs['initial'],modes=modes)
            target=directory/f'piece{j}-{s}.json'
            text=json.dumps(result,separators=(',',':'))+'\n'
            if j==1:
                print('identical first segment',result==inputs)
            else:
                target.write_text(text)

if __name__=='__main__':write(Path(sys.argv[1]))
