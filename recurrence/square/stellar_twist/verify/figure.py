"""Rebuild the Lane--Emden boundary data embedded in the manuscript."""
from pathlib import Path
import numpy as np
from stellar import Star

def data():
    star=Star(1.5)
    actions,frequencies=[(0.,0.)],[(2/np.sqrt(3.),0.)]
    for e in np.linspace(0,1,65)[1:]:
        c,j=star.circle(e-1)
        y,mass=star.profile(c)
        m=c**3*y**star.n/mass
        a=np.sqrt(mass/c**3)
        b=a*np.sqrt(1+m)
        actions.append((e,j))
        frequencies.append((b,a-.5*b))
    # Exactly radial corner by regularized r quadrature, then positive-j
    # states from independent Cartesian integration along the cutoff.
    nodes,weights=np.polynomial.legendre.leggauss(96)
    th=(nodes+1)*np.pi/4
    r=star.R*np.sin(th)
    T=np.pi/2*np.sum(weights*star.R*np.cos(th)/np.sqrt(2*star.profile(r)[0]))
    edge=[(2*np.pi/T,0.)]
    for q in np.linspace(0,1,41)[1:-1]:
        period,delta=star.orbit(0.,q*j)
        edge.append((2*np.pi/period,(delta-np.pi)/period))
    edge.append(frequencies[-1])
    slopes=np.diff(np.array(frequencies)[:,1])/np.diff(np.array(frequencies)[:,0])
    assert np.all(np.diff(slopes)>0) and slopes[0]<0<slopes[-1]
    assert np.all(np.diff(np.array(edge)[:,1])>0)
    return actions,frequencies,edge

def section(rows):
    text=[]
    for name,curve in zip(('Actions','Circle','Cutoff'),rows):
        text.append('\\def\\plot'+name+'{%' )
        for i in range(0,len(curve),4):
            text.append(' '.join('(%.6f,%.6f)'%p for p in curve[i:i+4]))
        text.append('}')
    return '\n'.join(text)

if __name__=='__main__':
    tex=(Path(__file__).resolve().parents[1]/'paper'/'main.tex').read_text()
    rows=data()
    assert section(rows) in tex
    print('PASS boundary data from the stellar ODE and Cartesian trajectories')
