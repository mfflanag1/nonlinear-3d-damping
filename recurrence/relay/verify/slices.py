"""Stellar slices. Compare orbital primitive, velocity and radial pairings.
The scattering matrices here are manufactured small complex rotations.
No numerical high-frequency cutoff for the stellar resolvent is assumed.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from orb import Model,torus
pi=np.pi
def run(k):
    M=Model(k,.008)
    m=5
    a0,c0=.00025,1.24
    x=2*pi/M.period(a0,c0,True)[0]
    # Different stellar ovals on a common frequency slice.
    heights=np.array([a0-.000001,a0,a0+.000001])
    def orbit(a):
        c=brentq(lambda y:2*pi/M.period(a,y,True)[0]-x,1.19,1.30)
        return torus(M,a,c,16384)
    data=[orbit(a) for a in heights]
    assert max(abs(d[1]-x) for d in data)<1.e-9
    # Orthogonal quadrature coordinates for radial vector L2.
    rgrid=np.linspace(.012,1.13,90001)
    dr=rgrid[1]-rgrid[0]
    y=np.clip((rgrid-.35*.072)/(.65*.072),0.,1.)
    b=(4*y*(1-y))**6*rgrid*np.sqrt(dr)
    spread=0.
    defect=0.
    vectors={}
    for j in (m,2*m,3*m):
        rows=[]
        for E,o,oe,th,r,wb,V in data:
            n=len(r)//2+1
            ang=PchipInterpolator(r[:n],th[:n],extrapolate=False)(rgrid)
            v=-np.sin(j*np.nan_to_num(ang))*np.sqrt(dr)/(pi*j*rgrid)
            coef=np.exp(-1j*j*th)
            radial=v@b
            angle=np.mean(V*coef)
            speed=np.mean(wb*coef)/(1j*j*o)
            defect=max(defect,abs(radial/angle-1),abs(speed/angle-1))
            rows.append(v)
        v=np.array(rows)
        vectors[j]=v
        spread=max(spread,max(np.linalg.norm(v-v[1],axis=1))/np.linalg.norm(v[1]))
    # A real angle construction of the jumps on each orbit, compared
    # against the signed triple integral after Fourier elimination.
    chi=np.array([.37,.84,.51])
    weights=np.array([.14,.79,.22])
    oe=np.array([d[2] for d in data])
    q=-(vectors[m]@b)
    assert min(q)>0
    v3=vectors[3*m]
    v2=vectors[2*m]
    def scatter(v):
        e=v[1]/np.linalg.norm(v[1])
        return (v@v.T)+(.004+.007j)*np.outer(v@e,v@e)
    B3,B2=scatter(v3),scatter(v2)
    F3=2*pi/(3*m)*((chi/2*weights)@B3)
    p=np.arange(256)*2*pi/256
    A=chi[:,None]*np.cos(m*p)
    def onto_lower(N,F):
        # Reconstruct both incoming signs, then differentiate the product
        # spectrally before projecting. D V is measured by its orbit mode.
        L=2*np.real(1j*N*x*F[:,None]*np.exp(1j*N*p))
        prod=-A*L*oe[:,None]
        d=np.fft.ifft(1j*np.fft.fftfreq(len(p),1/len(p))*np.fft.fft(prod,axis=1),axis=1)
        return np.mean(d*np.exp(-1j*(N-m)*p),axis=1)
    l2=onto_lower(3*m,F3)
    l1=onto_lower(2*m,2*pi/(2*m)*((l2*weights)@B2))
    reading=2*np.real((l1*weights)@q)
    direct=0j
    for i,j,l in np.ndindex(3,3,3):
        direct+=(weights[i]*weights[j]*weights[l]*chi[i]*chi[j]*chi[l]
                 *oe[j]*oe[l]*q[l]*B3[i,j]*B2[j,l])
    predicted=2*(2*pi)**2*2*m*m*x*x/8*direct.real
    single=2*np.real((onto_lower(2*m,2*pi/(2*m)*((chi/2*weights)@B2))*weights)@q)
    omit=abs(2*np.real((l2*weights)@q)/predicted-1)
    print(f"k={k:.2f} slice_x={x:.7f} primitive_error={defect:.3g} vector_radius={spread:.3g} "
          f"two={reading:.6g} one={single:.6g} relative={abs(reading/predicted-1):.3g} omit={omit:.2g}")
    assert spread<.01 and defect<2.e-5
    assert reading>0>single and abs(reading/predicted-1)<1.e-9 and omit>.9
for k in (1.1,1.5,2.4,3.35):
    run(k)
print("PASS equal-frequency stellar ovals, primitive and velocity normalizations, one-step sign and two-step sign")

