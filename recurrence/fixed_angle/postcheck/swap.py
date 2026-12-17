"""Adversarial checks using both extracted paths and both extracted fields.
Run in the extracted verify directory via stdin. The proof uses certify.py.
"""
import os
import runpy
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
os.environ['CERT_BITS']='172'
def branch(v):
    os.environ['NEG']=str(v)
    return runpy.run_path(str(Path('certify.py').resolve()))
one,two=branch(0),branch(1)
for key,side,other in [('A',one,two),('B',two,one)]:
    fun=side['path_checks']
    with redirect_stdout(StringIO()):
        good=fun()
        fun.__globals__['h']=other['h']
        wrong=fun()
        fun.__globals__['h']=side['h']
    proper=max(float(row[-1]) for row in good)
    swapped=min(float(row[-1]) for row in wrong)
    assert proper<4.5e-8 and swapped>1.e-4
    print(f'{key} max matched {proper:.8e} min substituted {swapped:.8e} ratio {swapped/proper:.1f}')
print('PASS both swapped-field controls lose the path certificate')
