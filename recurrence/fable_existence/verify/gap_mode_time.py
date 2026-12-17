"""Time domain check of Theorem 7(a). Runs the particle code c1_shell_nonlinear.py with the one-sided law of gap_mode.py and a small kick.
The code never uses the operator K. Prediction: after the continuum has mixed, one oscillation remains with constant amplitude at the frequency z0 < om.
Control: quadratic edge, where K has no eigenvalue 1, so the oscillation must decay. Usage: python gap_mode_time.py kappa_a w T amp N dt"""
import sys, os, tempfile, numpy as np, gap_mode as G, c1_shell_kepler as C
from scipy.optimize import brentq
x,w,T,amp,N,dt=sys.argv[1:7]; src=open('c1_shell_nonlinear.py').read(); kap=float(x)/1.40995538
def sub(s,a,b): assert s.count(a)==1,a; return s.replace(a,b)
src=sub(src,"p,s,ws,Lg,wL,hist=S.build(kap,w,nL=nL)","p,s,ws,Lg,wL,hist=BUILD")
src=sub(src,"P=lambda q: np.sqrt(q*q+w*w) if sg>0 else np.sqrt(Dl**2+w*w)-np.sqrt(q*q+w*w)","P=lambda q: LAW(q,w)[0]")
src=sub(src,"if sg<0: p=S.Pot(0*S.R) ","pass ")
for name,law in (('one-sided kink',G.kink),('control: quadratic edge',G.quad)):
    b=G.build(law,kap,float(w),0.,nL=6); mu,low=G.operator(law,kap,float(w),0.,*b[:5]); z0=None
    if mu(low-float(w))>1: y=brentq(lambda y:mu(low-np.exp(y))-1,np.log(float(w)),np.log(low-.5)); z0=low-np.exp(y)
    out=os.path.join(tempfile.gettempdir(),f'gapmode_{os.getpid()}.npz'); sys.argv=['x',x,w,T,amp,N,dt,'1',out]
    stdout=sys.stdout; sys.stdout=open(os.devnull,'w')
    try: exec(compile(src,'c1_shell_nonlinear.py','exec'),{'BUILD':b,'LAW':law,'__name__':'run'})
    finally: sys.stdout=stdout
    d=np.load(out); os.remove(out); F=d['rec']/d['r']**2; h=float(d['dt']); t=h*np.arange(len(F)); n=int(round(150/h)); win=np.hanning(n)[:,None]
    print(name+(f": predicted frequency z0 = {z0:.5f}" if z0 else ": no real mode predicted")); line=[]
    for i in range(0,len(t)-n+1,n):
        X=F[i:i+n]; X=X-X.mean(0); fr=np.linspace(.9,1.1,401); Y=np.array([abs((X*win*np.exp(-1j*f*t[i:i+n])[:,None]).sum(0))**2 for f in fr[::8]]).sum(1); line.append(2*np.sqrt(Y.max()*(d['r'][1]-d['r'][0])/2)/win.sum())
    print("   oscillating field by window of length 150: "+" ".join(f"{v:.2e}" for v in line))
    m=len(t)//2; X=F[m:]-F[m:].mean(0); wi=np.hanning(len(X))[:,None]; fr=np.linspace(.96,1.04,1601); tt=t[m:]
    E=np.exp(-1j*np.outer(fr,tt)); Y=(abs(E@(X*wi))**2).sum(1); print(f"   peak frequency in the second half: {fr[np.argmax(Y)]:.5f}")
