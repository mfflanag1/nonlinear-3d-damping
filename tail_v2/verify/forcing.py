"""Independent complex quadrature for a moving-endpoint Abel forcing.
Take c=0 and W from direct integration across a fixed cut with K=exp(b+s).
Adjust the profile to satisfy W(0)=0. Compare with the differentiated double
Abel integral using the exact inner integral. Include a nonzero-trace control.
"""
import mpmath as m
m.mp.dps=36
# v(s)=exp(-s)(1+3s) on [-1,0], with K=exp(b+s).
# W(b)=-exp(b) integral_0^1 (1-3t)/sqrt(b+t) dt
def W(b,wrong=False):
    return -2*m.exp(b)*((1+3*b)*(m.sqrt(b+1)-m.sqrt(b))-
                        (b+1)**m.mpf('1.5')+b**m.mpf('1.5'))+int(wrong)
def wp(b):
    # Differentiate under the integral before doing t integration.
    return W(b)+m.exp(b)*((1+3*b)*(1/m.sqrt(b)-1/m.sqrt(1+b))-
                          3*(m.sqrt(1+b)-m.sqrt(b)))
def left(z,wrong=False):
    return m.diff(lambda x: 2*m.sqrt(x)*m.quad(
                   lambda u:W(x*(1-u*u),wrong),[0,1]),z)
def right(z):
    def fun(angle):
        s=m.sin(angle)
        if abs(s)<m.mpf('1e-80'):return m.mpf(2)
        return 2*m.sqrt(z)*s*wp(z*s*s)
    return m.quad(fun,[0,m.pi/2])
for raw in ['0.0000004+0.0000007j','0.002+0.6j','0.61-0.48j','0.99999+0.002j']:
    z=complex(raw)
    x=m.mpc(str(z.real),str(z.imag))
    val=right(x)
    err=abs(left(x)-val)
    control=abs((left(x,True)-val)*m.sqrt(x))
    assert err<m.mpf('1e-28') and abs(control-1)<m.mpf('1e-28')
    print(raw,'absolute residual below 1e-28, scaled trace control',m.nstr(control,9))
print('PASS complex split forcing derivative and nonzero-trace control.')
