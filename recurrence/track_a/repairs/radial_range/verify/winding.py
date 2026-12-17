"""One winding for two analytic, area-preserving comparison maps.
These cylinder maps are controls, not an orbital-plane field.
The shear conjugate of a twist closes identically despite nonzero
kicks. The kick-only map has a nonzero splitting at high precision.
"""
import mpmath as mp

mp.mp.dps = 146
twopi = 2*mp.pi


def point(r, q, conjugate):
    k = mp.mpf('.5')*r**mp.mpf('-1.5')
    def loop(p):
        x, y = q, p
        A,B,C,D = mp.mpf(1),mp.mpf(0),mp.mpf(0),mp.mpf(1)
        orbit=[]
        for _ in range(r):
            orbit.append((x,y))
            if conjugate:
                y -= k*mp.sin(x)
                c = k*mp.cos(x)
                C,D = C-c*A,D-c*B
            x += (twopi+y)/r
            A,B = A+C/r,B+D/r
            y += k*mp.sin(x)
            c = k*mp.cos(x)
            C,D = C+c*A,D+c*B
        return x-q-twopi,y-p,A,B,C,D,orbit
    p=mp.mpf(0)
    for _ in range(10):
        h,e,A,B,C,D,orbit=loop(p)
        if abs(h)<mp.mpf('1e-135'):
            break
        p-=h/B
    assert abs(h)<mp.mpf('1e-128') and B>.5
    assert abs(A*D-B*C-1)<mp.mpf('1e-130')
    assert abs(B*(C+(D-1)*(1-A)/B)-(A+D-2))<mp.mpf('1e-130')
    return e,A+D-2,B,orbit


for r in [8,12,20,28]:
    a=mp.pi/(2*r)
    value=point(r,a,False)[0]
    assert abs(point(r,a,True)[0])<mp.mpf('1e-128')
    fixed,trace,B,orb=point(r,mp.mpf(0),False)
    assert abs(fixed)<mp.mpf('1e-125')
    h=mp.mpf('1e-18')
    numerical=B*(point(r,h,False)[0]-point(r,-h,False)[0])/(2*h)
    assert abs(trace-numerical)<mp.mpf('1e-24')*abs(trace)
    assert max(abs(point(r,x,False)[0]) for x,y in orb)<mp.mpf('1e-120')
    print(f" r={r:2d} kick |E(pi/2r)|={mp.nstr(abs(value),7)} "
          f"|trace-2|={mp.nstr(abs(trace),7)} graph checks={r}")
    assert abs(value)>mp.mpf('1e-100') and abs(trace)>mp.mpf('1e-100')
assert abs(trace)<mp.mpf('1e-45') and float(2+trace)==2.
print("PASS one-winding trace, orbit zeros, conjugate and precision controls")
