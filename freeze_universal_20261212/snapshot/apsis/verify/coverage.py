"""Test the small rectangles by stellar quadrature and independent label counts."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'chords'/'verify'))
from resonance import Deep,turns,require
import numpy as np
from scipy.optimize import brentq

def period_angle(g,a,b):
    sweep,e=turns(g,a,b)
    ya=g.ym(np.sqrt(a))[0]
    j=np.sqrt(2*a*(ya-e))
    T,D=g.orbit(e,j)
    require(e>0 and abs(D-sweep)<1.e-7,('cross-check',e,sweep,D))
    return T,sweep,j

for k in [1.01,1.5,2.75,3.4]:
    g=Deep(k)
    _,jc=g.jc(.29)
    a,b=g.roots(.29,.65*jc)
    T0,D0,J0=period_angle(g,a,b)
    for ell in [4096,8193,16384]:
        h=2
        Q=2**((ell//(8*h)).bit_length()-1)
        p=2*round((Q*D0/np.pi-1)/2)+1
        goal=p*np.pi/Q
        def delta(a,b):return turns(g,a,b)[0]
        b0=brentq(lambda v:delta(a,v)-goal,.75*b,1.25*b,xtol=1e-14)
        margin=10*np.pi/(ell*Q)
        b1=brentq(lambda v:delta(a,v)-goal+margin,.8*b0,b0,xtol=1e-14)
        a1=brentq(lambda v:delta(v,b0)-goal-margin,a,1.2*a,xtol=1e-14)
        P0=period_angle(g,a,b0)
        P1=period_angle(g,a,b1)
        P2=period_angle(g,a1,b0)
        P3=period_angle(g,a1,b1)
        require(P1[0]<P0[0]<P2[0],'period')
        require(abs(P0[1]-goal)<1.e-9,'angle tune')
        # Count integer crossings with strict overhang, enumerating *all*
        # high negative allowed longitudes. Include center grid hits.
        Ms=np.arange(ell,(ell-1)//2,-2)
        count=len(Ms)
        for sigma in np.r_[np.arange(19)*np.pi/(Q*P0[0]),np.geomspace(.01,1e6,77)]:
            levels=[(sigma*T+Ms*D)/(2*np.pi) for T,D,J in [P1,P0,P2]]
            for left,right in zip(levels,levels[1:]):
                count=min(count,int(np.sum(np.ceil(left+1.e-7)<right-1.e-7)))
        require(count>=h,('cover',k,ell,count))
        print('k ell Q',k,ell,Q,'min edge multiplicity',count,'scaled angle and j widths',
              round((P2[1]-P1[1])*ell**2,5),round((P2[2]-P1[2])*ell**2,5))
print('PASS both edges, both parities, angle localization and sampled multiplicity')
