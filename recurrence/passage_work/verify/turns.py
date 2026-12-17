"""The central and circular limit from a high-precision polytropic expansion.
The period is integrated using the divided difference polynomial.  At fixed
angular momentum take the derivative of the two-turn parametrization.
"""
import mpmath as mp
mp.mp.dps=70
nodes,weights=mp.gauss_quadrature(18,"legendre")
sines=[mp.sin((1+u)*mp.pi/4)**2 for u in nodes]

def stellar(k):
    n=mp.mpf(k)+mp.mpf('1.5')
    # Enthalpy h''+2h'/r=-h^n. Recurrence for powers of a series from
    # h (h^n)' = n h' h^n. Work in s=r^2 with central value 1.
    h,p=[mp.mpf(1)],[mp.mpf(1)]
    for j in range(1,15):
        h.append(-p[-1]/(2*j*(2*j+1)))
        p.append(sum(((n+1)*i-j)*h[i]*p[j-i] for i in range(1,j+1))/j)
    D=[0,0]+[-2*y for y in h[1:]]
    def two(a,b):
        def phi(s): return mp.polyval(D[::-1],s)
        slope=(phi(b)-phi(a))/(b-a)
        ell=a*slope-phi(a)
        # Second divided difference, using complete homogeneous polynomials.
        def Q(z):
            l1,l2,l3=a+b+z,a*b+b*z+a*z,a*b*z
            seq=[0,0,mp.mpf(1)]
            for i in range(3,len(D)):
                seq.append(l1*seq[-1]-l2*seq[-2]+l3*seq[-3])
            return mp.fdot(D,seq)
        q=[1/mp.sqrt(Q(a+(b-a)*z)) for z in sines]
        return slope/2,ell,4/mp.fdot(q,weights)
    def derivative(a,b):
        # Differentiate numerically in the independent squared turning radii.
        ha=mp.mpf('1e-30')
        def diff(v,w):
            return [(y-z)/(2*ha) for y,z in zip(two(a+v,b+w),two(a-v,b-w))]
        ea,la,oa=diff(ha,0)
        eb,lb,ob=diff(0,ha)
        det=ea*lb-eb*la
        return (oa*lb-ob*la)/det, -ob*la/det
    target=-9*n/(20*mp.sqrt(3))
    for ratio in ('0.00001','0.71','0.999999999999'):
        b=mp.mpf('0.0001')
        slope,wrong=derivative(b*mp.mpf(ratio),b)
        err=abs(slope/target-1)
        print(f"k={k} a/b={ratio} twist={float(slope):.7f}",
              f"center rel={float(err):.3e} one-turn={float(wrong):.3e}")
        assert err<mp.mpf('.001') and slope<0
        if ratio.startswith('0.999'):
            assert abs(wrong/slope)>1.e10
for k in ('1.01','1.50','3.49'):
    stellar(k)
print("PASS central twist for eccentric and near-circular pairs, one-turn control")
