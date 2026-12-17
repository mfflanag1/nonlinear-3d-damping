"""The same temporal frequency on many radial harmonics of the star.
Solve for distinct energies, then integrate the radial Gram matrix in r.
Compare with a matrix of artificially locked radial phases.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from orbits import Orbit

def matrix(st,J):
    d=.031
    ell=d*d*1.3
    R=.43
    q,w=roots_legendre(560)
    r=R*(1.5+.5*q)
    weight=np.sqrt(.5*R*w)/r
    lo,hi=st.u0+.36,st.u0+.68
    xlo,xhi=st.freq(hi,ell),st.freq(lo,ell)
    assert xhi>xlo
    xi=J*xhi
    ids=np.arange(J,min(2*J,int(xi/xlo)+1))
    rows=[]
    matched=[]
    for j in ids:
        E=lo if j==J else brentq(lambda a:st.freq(a,ell)-xi/j,lo,hi,xtol=1.e-10)
        ang=st.phase(E,ell,xi/j,r)
        matched.append(E)
        rows.append(np.exp(1j*j*ang)*weight)
    assert np.min(np.diff(matched))>0
    matrix=np.array(rows)
    gram=matrix@matrix.conj().T*R
    coherent=np.tile(matrix[0],(len(ids),1))
    false=coherent@coherent.conj().T*R
    gap=abs(ids[:,None]-ids)
    return np.array([len(ids),np.linalg.eigvalsh(gram)[-1],
                     np.max(gap*abs(gram)*R),np.linalg.eigvalsh(false)[-1]])
for k in (1.1,2.,3.25):
    st=Orbit(k)
    arr=np.array([matrix(st,j) for j in (24,48,96,192,384,768)])
    print("k %.2f, columns count, max eigenvalue, weighted off diagonal, locked phases"%k)
    print(np.round(arr,5))
    assert np.max(abs(arr[:,3]/arr[:,0]-.5))<1.e-10
    assert np.max(arr[:,2])<20.
    assert arr[-1,1]/arr[-3,1]<2.5
    assert arr[-1,3]/arr[-3,3]>3.8
    assert arr[-1,1]<arr[-1,3]/4
print('PASS common-frequency Gram test and coherent-row control')
