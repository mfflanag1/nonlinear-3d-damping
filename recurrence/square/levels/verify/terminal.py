"""Ordered work under actual Hamiltonian motion versus the terminal free
triangle minus the time integral of one differentiated free primitive."""
import numpy as np
from numpy.polynomial.legendre import leggauss
d=.25
delta=.23
r,w=leggauss(36)
P=r[:,None]
X=(2*np.pi/52)*np.arange(52)[None,:]
def av(A):return w@A.mean(axis=1)
def force(t,x):
    return (1.+.4*np.sin(3*t))*np.sin(x)-.8*np.cos(4*t+.3)*np.cos(2*x-.7*t)
def deriv(t,x):
    return (1.+.4*np.sin(3*t))*np.cos(x)+1.6*np.cos(4*t+.3)*np.sin(2*x-.7*t)
Cp=-10*P*(1-P**2)**4
Cpp=-10*(1-P**2)**4+80*P**2*(1-P**2)**3
def free(t):
    v=t*(r+1)/2
    phase=X+P*(v-t)[:,None,None]/delta
    A=force(v[:,None,None],phase)
    Ap=deriv(v[:,None,None],phase)
    impulse=np.einsum('i,ijk->jk',t*w/2,A)
    change=np.einsum('i,ijk->jk',t*w*(v-t)/(2*delta),Ap)
    return P*impulse,-Cp*impulse,-Cpp*impulse-Cp*change
def suffix(t,n):
    x,p=np.broadcast_arrays(X,P)
    h=(1-t)/n
    for j in range(n):
        y=t+j*h
        u,v=p/delta,d*force(y,x)
        a,b=(p+h*v/2)/delta,d*force(y+h/2,x+h*u/2)
        c,e=(p+h*b/2)/delta,d*force(y+h/2,x+h*a/2)
        g,k=(p+h*e)/delta,d*force(y+h,x+h*c)
        x=x+(h/6)*(u+2*a+2*c+g)
        p=p+(h/6)*(v+2*b+2*e+k)
    return (p*p-P*P)/(2*d)
p1,pc,_=free(1.)
triangle=.5*av(p1*pc)
errors=[]
for n in [16,32,64]:
    direct=error=0.
    for t,dt in zip((1+r)/2,w/2):
        work=suffix(t,n)
        A=force(t,X)
        direct+=dt*av(-Cp*A*work)
        error+=d*dt*av(A*free(t)[2]*work)
    errors.append(abs(direct-triangle+error))
    print("steps %2d work %.8f terminal %.8f correction %.8f defect %.3g"%
          (n,direct,triangle,error,errors[-1]))
assert errors[-1]<1e-7 and errors[0]>30*errors[-1]
assert abs(direct-triangle)>1e-4 and abs(direct-triangle-error)>1e-3
print("PASS transported work with a sign-sensitive primitive correction")
