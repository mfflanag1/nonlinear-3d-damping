"""Exercise the linear cancellation in modulated energy independently of stellar geometry.
Fast angle times a symplectic two-torus, nonlocal negative potential, three actions.
All Fourier products used in the integration-by-parts check are resolved."""
import numpy as np
n=18
shape=(3,n,n,n)
th=2*np.pi*np.arange(n)/n
t,x,y=np.meshgrid(th,th,th,indexing="ij")
p=np.array([.6,.85,1.8])[:,None,None,None]
P=lambda f:f.mean(axis=1,keepdims=True)+np.zeros(shape)
ip=lambda f,g:np.mean(f*g)
def deriv(v,k):
    ar=np.fft.fftfreq(n,1/n).reshape([n if j==k else 1 for j in range(4)])
    return np.fft.ifft(1j*ar*np.fft.fft(v,axis=k),axis=k).real
def pb(f,g):
    return deriv(f,2)*deriv(g,3)-deriv(f,3)*deriv(g,2)
rng=np.random.default_rng(39)
def random_mode():
    basis=np.stack([np.cos(x),np.cos(x+y),np.cos(y),np.sin(x-2*y),
                    np.sin(x),np.sin(y),np.cos(x+y+t),np.sin(y+t),
                    np.cos(x+t),np.sin(x+y+2*t),np.cos(y-2*t),np.sin(x-y+t)])
    return np.einsum('jk,kabc->jabc',rng.normal(size=(3,len(basis))),basis)
B=np.stack([random_mode().ravel() for i in range(13)],axis=1)
B*=np.sqrt(B.shape[0])*.58/np.linalg.norm(B,2)
def U(f):
    return (-B@(B.T@f.ravel()/len(B))).reshape(shape)
def static(h):
    # Invert in the range of the potential by a dense linear solve.
    A=np.stack([(p*(v.reshape(shape)-P(v.reshape(shape)))).ravel() for v in B.T],axis=1)
    return (B@np.linalg.solve(np.eye(13)-B.T@A/len(B),-B.T@h.ravel()/len(B))).reshape(shape)
for step in range(4):
    q=P(random_mode())
    V=static(q)
    a=q/p+P(V)
    g=p*(a-V)
    dq=-pb(q,P(V))
    dV=static(dq)
    da=dq/p+P(dV)
    F=da+pb(a,V)-dV
    r=random_mode()
    phi=U(r)
    linear=ip(r,da+pb(a,V))+ip(g,pb(a,phi))
    both=ip(r+p*phi,F)
    constant=ip(g,da+pb(a,V))
    errors=[np.max(np.abs(V-U(g))),np.max(abs(P(F))),abs(constant),abs(linear-both)]
    wrong=[abs(linear-ip(r-p*phi,F)),abs(linear-ip(r+p*phi,F+2*dV))]
    print("trial %d linear %.7g max defect %.3g min control %.3g"%(step,linear,max(errors),min(wrong)))
    assert max(errors)<2.e-11 and min(wrong)>1.e-6
print("PASS nonlocal equilibrium response, zero projection, constant and linear cancellations.")
