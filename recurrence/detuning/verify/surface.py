"""Radial Newton Hessian of a smoothed turning density. Also probe the interior invariant twist."""
from dynorbit import Star,np
from scipy.integrate import cumulative_trapezoid
def hessian(b):
    d=np.r_[0.,np.geomspace(1.e-12,.3,18000)]
    r=1+d
    rho=1/np.sqrt(d+b)
    g=cumulative_trapezoid(rho*r*r,r,initial=0.)/r**2
    square=(rho-2*g/r)**2+2*(g/r)**2
    vals=[np.trapezoid(r*r*square*(b+d)**p,d) for p in (.5,0.,-.5)]
    return np.array(vals)
report=[]
for b in (1.e-3,1.e-5,1.e-7,1.e-9):
    good,plain,wrong=hessian(b)
    print(f'b {b:.0e} weighted {good:.6f} plain {plain:.5f} missing chain factor {wrong:.4f}')
    report.append((good,plain,wrong))
assert report[-1][0]<1.5*report[0][0]
assert report[-1][2]>900*report[0][2] and report[-1][1]>3*report[0][1]
for k in (1.09,2.,3.36):
    star=Star(k)
    def mass(r):
        return -star.R*r*r*star.sol(star.R*r)[1]/star.g
    def circle(r):
        return mass(r)/r**3
    for r in (.2/star.R,.95/star.R):
        dm=star.c*r**2*(-1-star.U(r))**star.n
        analytic=1/np.sqrt(1+r*dm/mass(r))
        a=r*(1-1.e-5)
        b=r*(1+1.e-5)
        # one radial epicycle from linearized centripetal force at fixed j
        j2=r*mass(r)
        def acc(x):
            return j2/x**3-mass(x)/x**2
        ratio=np.sqrt(circle(r)/((acc(a)-acc(b))/(b-a)))
        print(f'k {k} LE radius {r*star.R:.2f} angle fraction {ratio:.7f} analytic {analytic:.7f} harmonic-core control {abs(ratio-.5):.5f}')
        assert abs(ratio-analytic)<1.e-7 and abs(ratio-.5)>.0005
print('PASS weighted Hessian, singular unweighted control and nonconstant interior apsidal ratio')
