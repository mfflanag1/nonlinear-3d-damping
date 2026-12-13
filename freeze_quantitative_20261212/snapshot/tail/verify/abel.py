"""Abel endpoint coefficients by subtracted integrals, including inversion.
No values of the gamma function used in the quadrature.
"""
import mpmath as mp
mp.mp.dps=58
alpha=4+mp.sqrt(2)/3
def beta(t):return mp.sqrt(mp.pi)*mp.gamma(-t-mp.mpf('.5'))/mp.gamma(-t)
def residue(t):
    # Integral in rho=(u/z) split at 1/2. Taylor-subtract below that point.
    h=mp.mpf('.5')
    n=int(mp.floor(t+h))+1
    co=[mp.binomial(2*i,i)/4**i for i in range(n+1)]
    poly=sum(co[i]*h**(i-t-h)/(i-t-h) for i in range(n))
    # Taylor remainder = co[n] rho^n 2F1(1,1/2+n,1+n;rho).
    # Power substitution removes the small positive residual exponent.
    def rem(z):
        d=n-t-h
        return h**d/d*co[n]*mp.hyp2f1(1,h+n,n+1,h*z**(1/d))
    return (poly+mp.quad(rem,[0,1])+
            mp.quad(lambda y:2*(1-y*y)**(-t-1-h),[0,mp.sqrt(h)]))
for t in (alpha,2*alpha,alpha+1,2*alpha+1,3*alpha+mp.mpf('.5')):
    b=residue(t)
    inv=residue(t+.5)
    err=abs(-(t+1)*b*inv/mp.pi-1)
    print('t',mp.nstr(t,10),'finite part',mp.nstr(b,15),'inverse product',mp.nstr(-(t+1)*b*inv/mp.pi,12))
    assert abs(b-beta(t))<mp.mpf('1.e-36') and err<mp.mpf('1.e-34')
print('PASS independent finite parts and twofold Abel inversion.')
