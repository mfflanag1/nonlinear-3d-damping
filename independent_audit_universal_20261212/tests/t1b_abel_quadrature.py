"""T1b: direct high-precision quadrature of the Abel coefficient at the exponents used in VIII
(t = alpha, 2 alpha, alpha + 1/2, 2 alpha + 1, for alpha = 4 + sqrt2/3 and alpha = 4.2).
I(u) = int_u^delta z^t (z-u)^{-1/2} dz.  The non-Taylor part is extracted with an exact Taylor
part computed from the convergent upper-end series, so a wrong symbol cannot be absorbed."""
import mpmath as mp
mp.mp.dps = 60
def bsym(t): return mp.sqrt(mp.pi)*mp.gamma(-t-mp.mpf(1)/2)/mp.gamma(-t)
delta = mp.mpf('0.5'); lines=[]
for alpha in [mp.mpf(4)+mp.sqrt(2)/3, mp.mpf('4.2')]:
  for t in [alpha, 2*alpha, alpha+mp.mpf(1)/2, 2*alpha+1]:
    def I(u): return mp.quad(lambda w: 2*(u+w*w)**t, [0, mp.sqrt(delta-u)/8, mp.sqrt(delta-u)/2, mp.sqrt(delta-u)])
    # exact Taylor part: sum_i b_i u^i delta^{t+1/2-i}/(t+1/2-i)  (converges for u < delta)
    def tay(u): return mp.nsum(lambda i: mp.binomial(2*i,i)/mp.mpf(4)**i*u**i*delta**(t+mp.mpf(1)/2-i)/(t+mp.mpf(1)/2-i),[0,mp.inf])
    for u in [mp.mpf('1e-3'), mp.mpf('1e-6')]:
      c=(I(u)-tay(u))/u**(t+mp.mpf(1)/2)
      s=f"alpha={mp.nstr(alpha,10)} t={mp.nstr(t,10)} u={mp.nstr(u,2)} extracted={mp.nstr(c,20)} b(t)={mp.nstr(bsym(t),20)} rel={mp.nstr(abs(c/bsym(t)-1),3)}"
      print(s); lines.append(s)
open(__file__.replace('.py','.log'),'w').write("\n".join(lines)+"\n")
