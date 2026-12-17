"""Pass a stellar orbit through the scaled pulse, then recover the stellar section."""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from star import Star

eps = .038
norm = quad(lambda t:np.exp(-1/(1-t*t)), -1, 1, epsabs=1e-13)[0]
def kick(st, q, z, d):
    def val(r):
        if r<1.e-5:
            return st.e0-1+r*r/6, 1/3-st.n*r*r/30
        y,m = st.sol(r)
        return st.e0-y, m/r**3
    e = st.e0-.37
    u2 = 2*(e-st.e0+1)
    def step(times, initial, pulse):
        def ode(s, a):
            y,v = a[:2],a[2:]
            coeff = val(d*np.linalg.norm(y))[1]
            if pulse and abs(s)<1:
                coeff -= 2*eps*np.exp(-1/(1-s*s))/norm
            return np.r_[v, -d*d*coeff*y]
        flow = solve_ivp(ode, times, initial, method='DOP853',rtol=1.e-12,atol=1.e-14,
                         max_step=.065, dense_output=True)
        assert flow.success
        return flow.sol
    a = brentq(lambda a:2*(e-val(d*a)[0])*a*a-z, 0., 1.25)
    initial = np.array([0., a, np.sqrt(2*(e-val(d*a)[0])), 0.])
    left = step((q,-1.), initial, False)(-1.)
    right = step((-1.,1.), left, True)(1.)
    after = step((1.,-1.), right, False)
    qout = brentq(lambda s:after(s)[:2]@after(s)[2:], -.98,.98)
    v = right[2:]
    ep = np.dot(v,v)/2+val(d*np.linalg.norm(right[:2]))[0]
    j = right[0]*right[3]-right[1]*right[2]
    assert abs(j*j-z)<1.e-10
    signal = (ep-e)/(eps*d*d)
    return abs(signal+2*u2*q), abs(qout-q), abs(signal-2*u2*q)

for k in [1.12, 1.5, 2.6, 3.25]:
    st = Star(k)
    rows=[]
    for d in [.065,.0325,.01625]:
        data=np.array([kick(st,q,z,d) for z in [0.,.38] for q in [-.53,.28]])
        rows.append([data[:,0].max(),data[:,1].max(),data[:,2].min()])
    rows=np.array(rows)
    rates=np.log2(rows[:-1,:2]/rows[1:,:2])
    print(f"k={k:.2f} R={st.R:.5f} scaled kick err {rows[-1,0]:.3e} "
          f"section err {rows[-1,1]:.3e} min orders {rates[:,0].min():.3f} {rates[:,1].min():.3f} "
          f"wrong sign min {rows[:,2].min():.4f}")
    assert np.max(abs(rates-2))<.06 and rows[:,2].min()>1.
print("PASS Cartesian integration at zero and nonzero angular momentum, kick and section orders")
