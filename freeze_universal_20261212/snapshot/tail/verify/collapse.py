"""Fixed-outer-turn kernel under collapse. Check derivative size and a flat test."""
from star import *
from scipy.special import roots_legendre
sigma=0.165
nodes,ww=roots_legendre(96)
def kernel(t,x):
    # Integrate from the inner endpoint at the physical arcsine angle zero.
    theta=2*np.arccos(np.sqrt(x/t))
    phi=(1+nodes[:,None])*theta/2
    q=Q(S-t,S,S-t*np.cos(phi/2)**2)
    assert q.min()>0
    time=theta/4*(ww@q**(-.5))
    return np.cos(sigma*time)/np.sqrt(Q(S-t,S,S-x))
def evaluate(t):
    # Differentiate at fixed x, not at fixed x/t.
    x=t*np.array([1.e-4,.012,.07,.32,.49,.8,.94,.995,.9995])
    h=t*1.e-4
    d=(kernel(t+h,x)-kernel(t-h,x))/(2*h)
    # A flat nonzero test should not solve the collapsing integral.
    # Remove the exponential at t to retain dynamic range.
    r=np.sin(np.pi*(1+nodes)/4)**2
    flat=np.exp((1-1/r)/t)
    obs=np.pi/2*ww@(flat*kernel(t,t*r))
    diag=kernel(t,np.array([t]))[0]
    assert diag>1 and obs>0
    return np.max(abs(d)),diag,obs
scaled=[]
for t in (1.6,.8,.4,.2,.1,.05,.025):
    deriv,diag,obs=evaluate(t)
    print('width %.4f t*max|dK/dt| %.5f diagonal %.5f rescaled flat integral %.5f'%
          (t,t*deriv,diag,obs))
    scaled.append(t*deriv)
assert max(scaled)<1.2*min(scaled) and min(scaled)>1
print('PASS shrinking chords, fixed-x derivative scaling and flat nonzero control.')
