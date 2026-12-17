"""Direct finite-channel eigenproblem, time-domain generator and
differentiated dispersion. This model does not certify stellar roots."""
import numpy as np
from scipy.integrate import quad_vec

# Paired dynamic channels and a static pole in one angular order.
tau=np.array([0.,1.,-1.])
B=np.array([-.72,.13,-.13])
M=np.diag(tau)-np.outer(B,np.ones(3))
vals,vec=np.linalg.eig(M)
ix=np.argmax(vals.imag)
z=vals[ix]
assert z.imag>.1 and z.real>0
# The observable is -sum h, normalize it to one.
h=vec[:,ix]/(-np.sum(vec[:,ix]))
lam=-1j*z
g,err=quad_vec(lambda t:np.exp(-(lam+1j*tau)*t),0,np.inf,epsabs=1.e-12,epsrel=1.e-12)
# The reversed generator is minus the pullback, no complex conjugation.
C=-np.dot(g,h)
def disp(y):
    return 1.-np.sum(B/(tau-y))
step=1.e-5
pred=1j*(disp(z+step)-disp(z-step))/(2*step)
wrong=-np.vdot(g,h)
print("frequency %.8f%+.8fi, pairing %.8f%+.8fi"%(z.real,z.imag,C.real,C.imag))
print("direct derivative error %.3g conjugation error %.3g"%(abs(C-pred),abs(C-wrong)))
assert abs(disp(z))<1e-12 and abs(pred-C)<1e-7 and abs(wrong-C)>.2
# Check transversality over every phase by singular values, then sample.
for m in [2,-2]:
    rows=np.array([lam*C,-1j*m*C])
    mat=np.column_stack((rows.real,-rows.imag))
    grid=np.linspace(0,2*np.pi,40001)
    y=mat@np.array([np.cos(grid),np.sin(grid)])
    sd=np.linalg.svd(mat,compute_uv=False)
    print("order %+d min paired %.6g energy alone %.3g spin alone %.3g"%
          (m,sd[-1],np.min(abs(y[0])),np.min(abs(y[1]))))
    assert abs(np.linalg.det(mat)-m*z.imag*abs(C)**2)<1.e-10
    assert abs(np.min(np.linalg.norm(y,axis=0))-sd[-1])<1.e-6
    assert np.max(np.min(abs(y),axis=1))<.001 and sd[-1]>.1
print('PASS both phases are detected. Either scalar alone has a null direction.')
