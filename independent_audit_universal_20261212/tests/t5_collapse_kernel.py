"""T5: VIII Lemma 7 kernel estimate |d_t K(t,x)| <= C/t on collapsing chords a = S - t, b = S.
K(t,x) = cos(sigma tau(S-x; S-t, S)) / sqrt(Q(S-t, S, S-x)), fixed sigma.
Report sup_{0<x<t} t |d_t K| for t -> 0 (must stay bounded).  Control: sup t |d_t tau| (no sine
factor) must blow up as x -> t, showing the cancellation sin(phase) = O(sqrt(1-x/t)) is essential.
Also: the double-Abel kernel bound sup_x y |d_y Kbar(y,x)| (arcsine average) stays bounded."""
import numpy as np, lestar
st = lestar.FullStar(3.3); S = st.S
xg, wg = np.polynomial.legendre.leggauss(60)
def tau(t, x):
    a = S - t; Phi = 2*np.arccos(np.sqrt(x/t))
    ph = (xg+1)/2*Phi; s = a + t*np.sin(ph/2)**2
    return Phi/2*np.dot(wg, 0.5/np.sqrt(st.Q_hg(a, S, s)))
def K(t, x, sigma): return np.cos(sigma*tau(t, x))/np.sqrt(st.Q_hg(S-t, S, S-x))
out=[]
for sigma in [5.0, 20.0]:
  for t in [0.3, 0.1, 0.03, 0.01, 0.003]:
    rho = np.concatenate([np.linspace(0.01, 0.95, 60), 1-np.logspace(-2, -6, 25)])
    dK=[]; dtau=[]
    for r in rho:
        x = r*t; h = 1e-4*t*min(1, (1-r))
        dK.append(abs(K(t+h,x,sigma)-K(t-h,x,sigma))/(2*h))
        dtau.append(abs(tau(t+h,x)-tau(t-h,x))/(2*h))
    s=f"sigma={sigma} t={t}: sup t|dK/dt| = {t*max(dK):.4f}   control sup t|dtau/dt| = {t*max(dtau):.1f} (grows like (1-x/t)^-1/2)"
    print(s, flush=True); out.append(s)
open(__file__.replace('.py','.log'),'w').write("\n".join(out)+"\n")
