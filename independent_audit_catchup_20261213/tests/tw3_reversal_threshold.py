"""XXVI Theorem 2 says 5/2<=k<7/2 suffices and does not locate the first index. Locate it numerically (information only)."""
import numpy as np
from le import Star
def outer_num(k):
    n=k+1.5; st=Star(n); z=1/n; c=st.circ(0.0)[0]; mi=st.milne(np.sqrt(c)); m,t,g=mi['m'],mi['t'],mi['g']
    return 6*n*m**2+(8*n**2-14*n+20)*m-12*n**2+60*n-60, m, t/(2*n)
lo,hi=2.0,2.4
for _ in range(40):
    mid=0.5*(lo+hi)
    if outer_num(mid)[0]>0: lo=mid
    else: hi=mid
print(f"outer-circle sign of T_L changes at k* = {0.5*(lo+hi):.8f} (n*={0.5*(lo+hi)+1.5:.8f})")
for k in (2.0,2.2,2.5,3.0,3.4):
    v,m,tt=outer_num(k); print(f"k={k}: polynomial={v:+.5f}, m at outer circle={m:.5f} (paper bound m<1/8 for k>=5/2: {m<0.125}), t/2n={tt:.9f}")
