"""Finite spherical shell dynamics. Test the sign and factor of the field-work identity on moving mass.
This diagnostic has no continuity limit or claim about late-time behavior.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre, betaincinv
from star import Star

s=Star(1.5)
grid=np.linspace(1.e-6,s.R,26001)
pot,m0,_=s.values(grid)
U=CubicSpline(grid,pot)
mass=CubicSpline(grid,m0)
def star_field(r):
    return np.where(r>=s.R,s.M,mass(r))
def star_U(r):
    return np.where(r>=s.R,-s.M/r,U(r))

n=6144
i=np.arange(n)+.5
rad=np.interp(i*s.M/n,m0,grid)
speed=np.sqrt(2*(s.e0-star_U(rad))*betaincinv(1.5,2.5,(i*np.sqrt(3))%1))
mu=2*((i*np.sqrt(2))%1)-1
unit=s.M/n
j2=(speed*rad)**2*(1-mu*mu)
# Paired directions are integrated by representing each spherical shell
# with a 2D phase point. This update preserves the specific angular momentum.
def force(r):
    order=np.argsort(r)
    m=np.empty_like(r)
    m[order]=(np.arange(n)+.5)*unit
    return -m/r**3

def norm2(r):
    ends=np.sort(np.r_[0.,r,s.R])
    y,w=roots_legendre(12)
    middle=.5*(ends[1:]+ends[:-1])
    half=.5*np.diff(ends)
    R=middle[:,None]+half[:,None]*y
    mm=unit*np.searchsorted(np.sort(r),middle)
    # Above the last shell and stellar surface the discrepancy is exactly 0.
    return np.dot(half,(((mm[:,None]-star_field(R))/R)**2)@w)
def evolve(steps):
    dt=4.8/steps
    x,y=rad.copy(),np.zeros(n)
    vx=speed*mu+.064*x
    vy=speed*np.sqrt(1.-mu**2)
    r=rad.copy()
    def energy():
        return .5*(vx*vx+vy*vy)+star_U(r)
    e0=energy()
    start=norm2(r)
    previous=e0.copy()
    prev_norm=start
    accel=force(r)
    residual=[]
    totalabs=0.
    for it in range(steps):
        vx+=.5*dt*x*accel
        vy+=.5*dt*y*accel
        x+=dt*vx
        y+=dt*vy
        r=np.hypot(x,y)
        accel=force(r)
        vx+=.5*dt*x*accel
        vy+=.5*dt*y*accel
        if (it+1)%(steps//6)==0:
            now=energy()
            f=norm2(r)
            residual.append(unit*np.sum(now-previous)-.5*(f-prev_norm))
            totalabs+=unit*np.sum(abs(now-previous))
            previous,prev_norm=now,f
    assert np.max(abs((x*vy-y*vx)**2-j2))<1e-11
    work=unit*np.sum(now-e0)
    expected=.5*(f-start)
    print(f'steps={steps} work={work:+.8f} half-field change={expected:+.8f} absolute={totalabs:.6f} max segment error={max(abs(np.array(residual))):.3e}')
    assert abs(work+expected)>.005 and abs(totalabs-expected)>.005
    return max(abs(np.array(residual))), abs(work-expected)
a,b=evolve(192)
c,d=evolve(768)
assert c<.00001 and d<.00001
assert c<a and d<b
print('PASS six successive intervals of a spherical shell model, sign and absolute-work controls')
