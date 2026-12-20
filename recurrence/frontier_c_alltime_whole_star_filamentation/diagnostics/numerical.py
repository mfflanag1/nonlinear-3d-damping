"""Independent angular quadrature on translated canonical disks."""
from math import cos,sin,pi,fsum
for y,d in ((.12,.7),(.4,.25),(.5,1.)):
    area, actions = [], []
    for i in range(512):
        t = 2*pi*(i+.5)/512
        u,v = (2*y)**.5*cos(t),(2*y)**.5*sin(t)
        x = u+d
        area.append((x*u+v*v)/2)
        actions.append((x*x+v*v)/2)
    assert abs(fsum(area)/512-y)<1e-13
    assert abs(fsum(actions)/512-y-d*d/2)<1e-13
    assert abs(fsum(a*a for a in actions)/512-y*y-2*y*d*d-d**4/4)<1e-13
print("Angular moments including passage through the pole passed")
