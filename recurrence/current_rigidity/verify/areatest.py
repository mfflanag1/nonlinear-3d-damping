"""Material circles in a strongly changing radial potential.
Track the volume enclosed by actual transported loops in a radial phase plane.
"""
from radialclock import Star,np,brentq
star=Star(1.6)
j=.63
E=-.48
def potential(r,t):
    return star.U(r)+j*j/(2*r*r)+.25*np.sin(1.5*t)/np.sqrt(r*r+.3)
def force(r,t):
    m=np.ones_like(r)
    use=r<1
    m[use]=-star.R*r[use]**2*star.sol(star.R*r[use])[1]/star.g
    return -m/r**2+j**2/r**3+.25*np.sin(1.5*t)*r/(r*r+.3)**1.5
def curve(E,t):
    a=brentq(lambda r:potential(r,t)-E,.05,.7)
    b=brentq(lambda r:potential(r,t)-E,.7,5.)
    angle=2*np.pi*np.arange(1536)/1536
    r=a+.5*(b-a)*(1-np.cos(angle))
    w=np.sqrt(2*np.maximum(0.,E-potential(r,t)))*np.sign(np.sin(angle))
    w[[0,len(w)//2]]=0.
    return r,w
def area(r,w):return (np.roll(r,-1)-np.roll(r,1))@w*.5
r,w=curve(E,0.)
base=area(r,w)
def level(t):return brentq(lambda e:area(*curve(e,t))-base,-.68,-.21)
smallest=1.
for i,t in enumerate(np.linspace(0.,2.,401)):
    if i>0:
        w+=.0025*force(r,t-.005)
        r+=.005*w
        w+=.0025*force(r,t)
    if i in (40,100,180,320,400):
        delta=potential(r,t)+w*w*.5-level(t)
        err=abs(area(r,w)/base-1)
        print('t %.2f area error %.3g energy range [% .6g,% .6g]'%(t,err,delta.min(),delta.max()))
        smallest=min(smallest,-delta.min(),delta.max())
        assert err<.0004 and smallest>.0004
# Shrinking a loop in both radial coordinates destroys area and can avoid intersection.
r,w=curve(E,0.)
from scipy.optimize import minimize_scalar
center=minimize_scalar(lambda x:potential(x,0.),bounds=(.1,3.),method='bounded').x
control=potential(center+.8*(r-center),0.)+.5*(.8*w)**2-E
assert max(control)<-.01
print('PASS action circle intersections on a time-varying star, contracting control misses')
