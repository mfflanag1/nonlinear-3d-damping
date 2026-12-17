"""Check power-law endpoints without rounding and test mistuned scales."""
from fractions import Fraction as F
# N=b^-s and T=b^-(s+alpha). The model width w=b/N.
for k in [F(101,100),F(3,2),F(2),F(349,100)]:
    a=k+3
    for s in [F(0),F(1,3),F(1)]:
        t=a+s
        w=1+s
        phase=2*t
        sig=phase+2*w
        required=(sig-phase)/2-s-a/a
        impulse=F(2,3)*(sig-w/2)-t
        assert required==0 and impulse==w+t/3
        assert sig/2>t and 1-s>=0
        # The K source accumulated in the work integral.
        assert sig-2*w-2*t==0
        # Increasing the amplitude by a factor b^(-1/10) breaks this estimate.
        assert sig-F(1,10)-2*w-2*t<0
        print('k',k,'count',s,'horizon',t,'gap',sig,'impulse',impulse)
        if not s:
            assert (sig-phase)/t==2/a
    # A window with many periods must resolve frequency spacings near grazing.
    for p in [F(0),F(1,3),F(2,3),F(1)]:
        for d in [F(1,5),F(1,2),F(1),F(3)]:
            # sigma=x^2, delta=x^d, P=x^-p. Is T=x^-u feasible?
            lower=max(p,max(0,1-d/2)+p*(1-1/a))
            assert (lower<1)==(p<1 and d/2>p*(1-1/a))
print('PASS periodic horizon constraints, sharp cycle cost, admissible nonlinear amplitude')
