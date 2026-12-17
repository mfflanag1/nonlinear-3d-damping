"""Test the derivative cost on a bound stellar orbit and the weighted
past estimate on translated and stretched sources."""
import numpy as np
from scipy.integrate import solve_ivp
from star import Star

s=Star(1.5)
lo,hi=.51,1.14
j=np.sqrt(2*(s.U(hi)-s.U(lo))/(1/lo**2-1/hi**2))
def rhs(t,z):
    x=z[:2]
    r=np.linalg.norm(x)
    a=s.acc(x)
    theta=-s.U(r)
    # U''+2U'/r = theta^3 in the central units.
    up=-np.dot(x,a)/r
    upp=theta**3-2*up/r
    H=up/r*np.eye(2)+(upp-up/r)*np.outer(x,x)/r**2
    M=z[4:].reshape(4,4)
    return np.r_[z[2:4],a,M[2:].ravel(),(-H@M[:2]).ravel()]
def per(t,z):
    return z[:2]@z[2:4]
per.direction=1
z=np.r_[lo,0,0,j/lo,np.eye(4).ravel()]
sol=solve_ivp(rhs,[0,135],z,method="DOP853",rtol=1e-11,atol=1e-13,events=per)
assert sol.success
turns=sol.y_events[0]
norms=[]
J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
for n in [1,4,12,18]:
    M=turns[n,4:].reshape(4,4)
    st=np.linalg.norm(M,2)
    defect=np.linalg.norm(M.T@J@M-J)
    print('turn %d derivative %.6f per turn %.6f symplectic defect %.2g'%(n,st,st/n,defect))
    norms.append(st)
    assert defect<1e-7
assert 3*norms[0]<norms[-1]<22*norms[0]
def ratio(R):
    # Physical times t=-R*x, x in [1,2]. Reverse cumulative integral
    # over that interval includes all earlier forcing.
    x=(np.arange(8000)+.5)/8000
    a=np.sin(np.pi*x)**2
    dt=R/len(a)
    h=(np.cumsum(a[::-1])[::-1]-.5*a)*dt
    m=1+R*(1+x)
    source=np.sum(m*a*h)
    return source/np.sum((m*a)**2),source/np.sum(m*a*a)
rows=[ratio(r) for r in (1,10,100,1000)]
for i,r in enumerate(rows):
    print('scale %d squared-weight %.6f single-weight %.6f'%(10**i,*r))
assert max(x[0] for x in rows)<.5 and rows[-1][1]>100
print('PASS stellar variational growth and weighted history. Single weight fails on these sources.')
