"""Resolve the tangential velocity integral, including a degenerate negative control."""
import numpy as np
from scipy.special import roots_legendre
pi=np.pi
z,w=roots_legendre(1650)
g=(z+1)*pi/2
u=np.sin(g)
amp=1.+.23*np.cos(2*g)+.37*np.cos(3*g)
weights=amp*w*pi/2
q,wq=roots_legendre(50)
q=.6+.3*q
def rms(phase,X):
    integral=np.exp(-1j*X*q[:,None]*phase)@weights
    return np.sqrt(.5*(wq@abs(integral)**2))
defect=[]
for X in [32,128,512,2048]:
    direct=np.sqrt(X)*rms(u*(1+.04*u*u),X)
    flat=np.sqrt(X)*rms(1-(1-u)**2,X)
    defect.append([direct,flat])
    print(f"X={X:4d} sqrt X times rms, simple {direct:.6f}, flattened {flat:.6f}")
a=np.array(defect)
assert max(a[:,0])/min(a[:,0])<1.25 and a[-1,1]/a[0,1]>2.5
assert a[-1,1]>5*a[-1,0]
print("PASS velocity tangency and failure after flattening the frequency map")
