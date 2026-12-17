"""Test independent and parallel force characters on a stellar frequency slice."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'square'/'twist'/'verify'))
from stellar import Star
star=Star(1.5)

# Hold the radial frequency fixed by varying energy with angular momentum.
def omega(E,j):
    T,D=star.orbit(E,j)
    return np.array([2*np.pi/T,(D-np.pi)/T])
j0=.23*star.circle(-.35)[1]
v0,p0=omega(-.35,j0)
grid=np.linspace(.67*j0,1.33*j0,17)
trace=[]
for j in grid:
    E=brentq(lambda E:omega(E,j)[0]-v0,-.415,-.285,xtol=4e-11)
    trace.append(omega(E,j))
trace=np.array(trace)
assert abs(trace[:,0]-v0).max()<1.e-9
assert min(np.diff(trace[:,1]))>1.e-5
q,w=leggauss(96)
a,b=grid[0],grid[-1]
x=np.linspace(a,b,1501)
z=(x[:-1,None]+x[1:,None])/2+q*(b-a)/3000
w=w/3000.
def norm(delta,index):
    f=CubicSpline(grid,trace[:,index])(z)
    off=(f-[v0,p0][index])/delta
    return np.sqrt((np.sinc(off/(2*np.pi))**2@w).sum())
rows=[]
for m in (4,6,8,10):
    delta=np.ptp(trace[:,1])*2.**-m
    rows.append((norm(delta,1),norm(delta,0)))
    print('band 2^-%d  transverse %.6e   parallel %.6e'%(m,*rows[-1]))
assert abs(np.log2(rows[-2][0]/rows[-1][0])/2-.5)<.02
assert min(r[1] for r in rows)>.9999
print('PASS fixed stellar frequency slice, parallel mode escapes independent estimate')
