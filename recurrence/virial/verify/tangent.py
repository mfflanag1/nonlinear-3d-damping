"""Tangential pole coordinates checked by velocity finite differences
of periods obtained by shooting. Negative control freezes the energy."""
from chart import Chart
from osc import Model
import numpy as np
k=1.67
m=Chart(k)
r=Model(k,.006)
def omega(y):
    a,c=m.acts(y)[:2]
    return 2*np.pi/r.period(a,c,True)[0]
def dy(x):
    a,c,E,ell=m.acts(x)
    T,D=r.period(a,c,True)
    diff=-2*np.pi/T**2*D
    p,q=2*E-r.P(a),r.P(c)-2*E
    bad=x[0]**2*(diff[0]/p-diff[1]/q)
    return diff[0]*(x[0]**2-a)/p+diff[1]*(c-x[0]**2)/q,bad
print("a          c         dOmega/dy    shooting FD    fixed E")
err=[]
wrong=[]
for a,c in [(0.,3.),(.005,.15),(.3,4.),(1.,1.2),(1.,1.045),(3.,11.),(.03,19.)]:
    x=m.orbit(a,c,.47)
    predicted,bad=dy(x)
    def f(h):
        return omega([x[0],x[1],np.sqrt(x[2]**2+h)])
    h=1e-4
    if x[2]**2>2*h:
        observed=(8*(f(h)-f(-h))-(f(2*h)-f(-2*h)))/(12*h)
    else:
        observed=np.dot([-25,48,-36,16,-3],[f(j*h) for j in range(5)])/(12*h)
    print(f"{a:8.4f} {c:8.4f} {predicted:12.7f} {observed:12.7f} {bad:11.7f}")
    assert predicted<0
    err.append(abs(predicted/observed-1))
    wrong.append(abs(bad/observed-1))
print(f"max relative error {max(err):.2g}, minimum frozen-energy error {min(wrong):.3f}")
assert max(err)<3e-4 and min(wrong)>.3
print("PASS tangential differentiation at fixed position and radial velocity")
