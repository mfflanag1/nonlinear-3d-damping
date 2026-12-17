"""Compare uncertified floating diagnostics, with exact labels and shape."""
from pathlib import Path
import math, re, sys
pattern=re.compile(r"(?<![A-Za-z0-9_])[-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][-+]?[0-9]+)?")
def check(a,b):
    if pattern.sub('#',a)!=pattern.sub('#',b):raise ValueError('non-numeric content changed')
    x=pattern.findall(a)
    y=pattern.findall(b)
    if len(x)!=len(y) or not x:raise ValueError('numeric count')
    for j,(s,t) in enumerate(zip(x,y)):
        if s==t:continue
        if '.' not in s and 'e' not in s.lower():raise ValueError(('integer',j,s,t))
        if not math.isclose(float(s),float(t),rel_tol=2.e-5,abs_tol=1.e-11):
            raise ValueError(('outside tolerance',j,s,t))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('keep assertions enabled')
    for a,b in [('x 1.0','x 1.001'),('x 1e-12','x 5e-10'),('n 1','n 2'),('a 1','b 1')]:
        try:check(a,b)
        except ValueError:continue
        raise AssertionError('negative control')
    check(*(Path(p).read_text() for p in sys.argv[1:]))
