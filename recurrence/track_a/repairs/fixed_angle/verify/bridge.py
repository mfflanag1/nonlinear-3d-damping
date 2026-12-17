"""Test the full continuum of sixth harmonic coefficients.
Requires both endpoint verifications, repeated separately.
"""
if not __debug__:
    raise RuntimeError("checks must be enabled")
import os
import runpy
from pathlib import Path
from flint import arb as R, acb as C
os.environ['NEG']='0'
base=runpy.run_path(str(Path(__file__).with_name('certify.py')))
os.environ['NEG']='1'
alt=runpy.run_path(str(Path(__file__).with_name('certify.py')))

def diff(key):
    return {k:[u-v for u,v in zip(a,alt[key][k])] for k,a in base[key].items()}

assert base['coeff'].keys()==alt['coeff'].keys()
assert base['initial'].keys()==alt['initial'].keys()
for k,values in base['initial'].items():
    for i,a in enumerate(values):
        if (k,i)==((6,6),0):
            assert a>R('0.000202') and alt['initial'][k][i]<0
        else: assert abs(a-alt['initial'][k][i])<R('1e-40')
d=diff('q')
m=base['mean_square'](d,diff('h'),True)
a=b=c=R(0)
for (l,k),row in base['q'].items():
    if not k: continue
    factor=C(0,R.pi()*k/3).exp()
    x=(row[0](C(1))*factor).imag
    y=(d[l,k][0](C(1))*factor).imag
    a+=8*x**2
    b+=8*x*y
    c+=8*y**2
assert c>0
low=(a-b*b/c).sqrt()
print('affine lower bound',low,'stationary coefficient',b/c)
assert low>R('.000132')
tube=R('2e-5')
T=base['T']
w=R('.12')
err=(R('1.22')*T).exp()*(tube+R('1e-15')+
        T*((1+1/w)*R('1e-14')+R('1.28e-15')+R('1.48e-15')/w+(m[0].sqrt()+m[1].sqrt()/w)/4))
print('tube error',base["fnum"](err),'true uniform margin',base["fnum"](low-2*err))
assert m[0].sqrt()<R('2e-7') and m[1].sqrt()<R('2e-12')
assert low-2*err>R('2e-5')
print('PASS affine interval, all harmonics, normalized L2 tube 2e-5')
