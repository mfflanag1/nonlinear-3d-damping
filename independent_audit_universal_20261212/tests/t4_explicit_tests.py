"""T4: explicit period tests on the full N=3.3 star, per chord, metric |int v cos(sigma tau)/sqrt(H)| / int |v|/sqrt(H).
Controls: wrong sign P' - sigma^2 s/2; generic v = s; and off-resonance (sigma shifted by 1%)."""
import numpy as np
from scipy.optimize import brentq
src=open('t6_period_nullspace.py').read().split('lines = [f"star')[0]
exec(src)
out=[]
for sigma in [8.0, 16.0, 40.0]:
    for (a, p) in [(0.3, None), (2.0, None), (0.15, 'surface')]:
        lo,hi = 1/sigma, S-3/sigma
        # choose level through (a, b_guess)
        bguess = hi-0.5 if p=='surface' else min(a+6, hi)
        pp = int(round(sigma*T(a,bguess)/(2*np.pi))); L=2*np.pi*pp/sigma
        b = brentq(lambda b: T(a,b)-L, a+0.01, hi, xtol=1e-15)
        s=s_of(a,b); Q=st.Q(a,b,s); tau=CUM@(0.5/np.sqrt(Q))
        def rel(v, sg=sigma):
            return abs(np.dot(WF, v*np.cos(sg*tau)/np.sqrt(Q)))/np.dot(WF, abs(v)/np.sqrt(Q))
        r = dict(one=rel(np.ones_like(s)), test2=rel(st.dP(s)+sigma**2*s/2), wrong=rel(st.dP(s)-sigma**2*s/2),
                 s=rel(s), one_offres=rel(np.ones_like(s), sigma*1.01))
        line=f"sigma={sigma} p={pp} a={a} b={b:.6f}: " + "  ".join(f"{k}={v:.2e}" for k,v in r.items())
        print(line, flush=True); out.append(line)
open(__file__.replace('.py','.log'),'w').write("\n".join(out)+"\n")
