"""Balance behind the lead in HANDOFF.md, measured in the particle code c1_shell_nonlinear.py for an unstable shell (aligned minimum). NUMERICAL EVIDENCE ONLY.
Per particle g = E - om*I (static potential, radial action I, dg/dE = 1 - om/Omega). With f the solution and f_s the static shell:
 K = int g (f-f_s),  W = (1/8 pi) int |grad U_{f-f_s}|^2,  T = int E (f-f_s).  T - W is the exact energy and must be constant.
 K - W is conserved only if the total radial action is. Its drift measures what is missing for an all-time bound.
 Two estimators: sums over the whole shell minus their initial value (K, T), and sums over f-f_s as in the field solver (K', T'). They agree without sampling error.
Usage: python action_balance.py kappa_a w T amp N dt"""
import sys, os, tempfile, numpy as np
src=open('c1_shell_nonlinear.py').read()
def sub(s,a,b): assert s.count(a)==1,a; return s.replace(a,b)
src=sub(src,"f0=Fz.copy(); kick=","""f0=Fz.copy(); GP=[]
for i in range(nL):
    c,lo,hi=CO[i]; q=np.cos(np.pi*(np.arange(24)+.5)/24); GP.append(np.polynomial.chebyshev.chebint(np.polynomial.chebyshev.chebfit(q,1-om/np.polynomial.chebyshev.chebval(q,c),20))*(hi-lo)/2)
def KT(r,pr):
    E=0.5*pr*pr+0.5*L*L/r**2+lin(Vg,r); d=(f0-F0(r,pr))*W; o=np.zeros(4)
    for i in range(nL):
        c,lo,hi=CO[i]; e=E[sl[i]]; G=np.polynomial.chebyshev.chebval((2*e-lo-hi)/(hi-lo),GP[i]); u=(f0*W)[sl[i]]; o+=[np.sum(u*G),np.sum(u*e),np.sum(d[sl[i]]*G),np.sum(d[sl[i]]*(e-(lo+hi)/2))]
    return o
KT0=KT(r,pr); kick=""")
src=sub(src,"    if it%4==0: rec.append(m[::30].copy())","""    if it%4==0: rec.append(m[::30].copy())
    if it%400==0: o=KT(r,pr); BAL.append((it*dt,o[0]-KT0[0],o[1]-KT0[1],0.5*np.sum(m**2/(rg[0]+hb*np.arange(nb+2))**2)*hb,o[2],o[3]))""")
out=os.path.join(tempfile.gettempdir(),f'balance_{os.getpid()}.npz'); args=sys.argv[1:7]; sys.argv=['x']+args+['1',out]; B=[]
so=sys.stdout; sys.stdout=open(os.devnull,'w')
try: exec(compile(src,'c1_shell_nonlinear.py','exec'),{'BAL':B,'__name__':'run'})
finally: sys.stdout=so
os.remove(out); B=np.array(B); n=len(B)//12
print("arguments "+" ".join(args)); print("  window start       W          K        K-W       T-W        K'-W      T'-W")
for i in range(0,len(B)-n+1,n): b=B[i:i+n].mean(0); print(f"  {B[i,0]:9.0f}   {b[3]:.3e}  {b[1]: .3e}  {b[1]-b[3]: .3e}  {b[2]-b[3]: .3e}  {b[4]-b[3]: .3e}  {b[5]-b[3]: .3e}")
