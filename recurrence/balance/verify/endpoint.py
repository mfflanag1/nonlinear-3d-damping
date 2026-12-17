"""Test time cuts using direct u-grid Fourier analysis and a separate k-space integral."""
import numpy as np
from scipy.special import erf

num = 32768
du = 40/num
u = np.arange(-num//2,num//2)*du
k = np.fft.fftshift(np.fft.fftfreq(num,du))*2*np.pi
dk = k[1]-k[0]
def ft(f):
    return np.fft.fftshift(np.fft.fft(np.fft.ifftshift(f)))*du/np.sqrt(2*np.pi)
def norm(f):
    return np.sqrt(np.vdot(f,f).real*dk)
h = np.exp(-u*u/2)
def direct(a,b,carrier,shift,lo,hi):
    f = a*u+b
    return h*np.exp(1j*((carrier*u)+shift+f*(hi+lo)/2))*(
        (hi-lo)*np.sinc(f*(hi-lo)/(2*np.pi)))
def transformed(a,b,carrier,shift,lo,hi):
    # Gaussian Fourier kernel integrated after completing the square.
    z = k-carrier+1j*b/a
    delta = erf((z-a*lo)/np.sqrt(2))-erf((z-a*hi)/np.sqrt(2))
    return np.sqrt(np.pi/2)*np.exp(1j*(shift+b*(k-carrier)/a)-.5*(b/a)**2)*delta/a
def case(a):
    t=.375
    pieces=((-1.0,-.35,-6.,.12,5.),(-.35,.62,2.25,-.47,-3.),(.62,1.1,1.,.6,4.))
    full=np.zeros(num,complex)
    part=full.copy()
    predicted=full.copy()
    for l,r,c,b,p in pieces:
        full+=direct(a,b,c,p,l,r)
        if l<t:
            part+=direct(a,b,c,p,l,min(t,r))
            predicted+=transformed(a,b,c,p,l,min(t,r))
    assert norm(ft(part)-predicted)<3.e-13
    projection=ft(full)*(k<=a*t)
    return norm(ft(part)-projection),norm(ft(part)-ft(full)*(k<=-a*t))
rows=[]
for a in (48,96,192,384,768):
    good,bad=case(a)
    print('a=%3d   cut %.7e  reversed %.7e  a*error %.6f'%(a,good,bad,a*good))
    rows.append((good,bad))
p=np.log2(np.array(rows[1])/np.array(rows[-1]))/3.
print('orders %.5f %.5f'%tuple(p))
assert abs(p[0]-1)<.08 and abs(p[1]-.5)<.08
# Removing the uniform u derivative gives a full cancellation with a larger intermediate impulse.
for a in (64,256,1024):
    # b(s,u) = h(u) exp(-iasu) sgn(-s) / sqrt(a), -1<s<1
    val=np.sqrt(np.sum(abs(h)**2)*du/a)
    derivative=np.sqrt(np.sum(abs((-u-1j*a)*h)**2)*du/a)
    print('no derivative control  a=%4d   half norm %.6f   derivative %.6f'%(a,val,derivative))
assert a*val>40 and derivative>40
print('PASS direct endpoint scaling, reversed cutoff rejected, derivative loss detected')
