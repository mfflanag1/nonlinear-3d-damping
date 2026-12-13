"""T5b: t|d_t K| as x/t -> 1 (sup over bands of rho = x/t). Bounded => cancellation works; control t|d_t tau| ~ (1-rho)^-1/2."""
import numpy as np
exec(open('t5_collapse_kernel.py').read().split('out=[]')[0])
out=[]
sigma=5.0; t=0.01
for one_minus in [1e-1,1e-2,1e-3,1e-4,1e-5,1e-6]:
    r=1-one_minus; x=r*t; h=1e-3*t*one_minus
    dK=abs(K(t+h,x,sigma)-K(t-h,x,sigma))/(2*h); dt=abs(tau(t+h,x)-tau(t-h,x))/(2*h)
    s=f"1-x/t={one_minus:.0e}: t|dK/dt|={t*dK:.4e}  control t|dtau/dt|={t*dt:.4e}  ratio-to-(1-x/t)^-1/2={t*dt*np.sqrt(one_minus):.4f}"
    print(s); out.append(s)
open(__file__.replace('.py','.log'),'w').write("\n".join(out)+"\n")
