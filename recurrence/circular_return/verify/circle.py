"""Compare the circular prediction to actual Newton orbits near and off contact."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star


def contact(star):
    outer = star.circle(0.)[0]
    def edge(r):
        y,m = star.profile(r)
        return 2*np.sqrt(m/r**3)-np.sqrt(y**star.n+m/r**3)
    res = minimize_scalar(lambda r: -edge(r), bounds=(.3,outer),
                          method='bounded', options={'xatol': 1.e-11})
    assert res.success
    return res.x, -res.fun, outer, edge


def energy(star,r):
    y,m = star.profile(r)
    return -y + m/(2*r)


def observe(star,r,h):
    E = energy(star,r)
    T,D = star.orbit(E,(1-h*h)*star.circle(E)[1])
    return (2*D-2*np.pi)/T


if __name__ == '__main__':
    for k in (1.15,1.5,2.,2.75,3.25):
        star = Star(k)
        r,x,b,edge = contact(star)
        assert .4 < r < b-.03
        print('index %.2f   r %.7f   x %.9f   corner %.9f' % (k,r,x,edge(b)))
        vals=[]
        for h in (.006,.003,.0015):
            # Along three approach directions the drop is quadratic.
            v = [(x-observe(star,r*(1+z*h),h))/h**2 for z in (-1.,0.,1.)]
            c = .73*r
            off = (edge(c)-observe(star,c*(1+h),h))/h**2
            print('  h %.4f   normalized drops % .6f % .6f % .6f   off % .5f' % (h,*v,off))
            vals.append(v+[off])
        vals=np.array(vals)
        assert np.min(vals[:,:3])>1.e-3
        assert np.max(abs(vals[0,:3]/vals[-1,:3]-1)) < .06
        assert abs(vals[0,3]/vals[-1,3])<.34
        assert vals[-1,1] < min(vals[-1,0],vals[-1,2])
    # A different index can put this maximum at a corner instead.
    _,_,b,edge=contact(Star(1.01))
    assert edge(b)>edge(b*.9999)
    print('PASS physical-time circular maxima, off-stationary and corner controls')
