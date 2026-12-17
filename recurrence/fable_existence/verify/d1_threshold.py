#!/usr/bin/env python3
"""Critical index k_c with c(Sigma)=1, the mode frequency below it, and which harmonics hit the continuum."""
import numpy as np
from scipy.optimize import brentq
from d1_radial_spectrum import Star, setup, cnum
def cS(k, g=(24, 40, 28, 192)):
    st = Star(k); S = st.orbits(np.array([0.]), np.array([0.]), 384)['W'][0]**2
    return cnum(setup(st, *g), S*(1-1e-12)), S
for g in [(16, 28, 20, 128), (24, 40, 28, 192), (30, 56, 40, 256)]:
    print("grid", g, "k_c = %.9f" % brentq(lambda k: cS(k, g)[0]-1, 1.23, 1.25, xtol=1e-11))
Wmax = 2/np.sqrt(3)
print("k      omega0      Omega_min   gap=1-w0^2/Sigma   2*omega0   continuum n=1 [Omega_min,Omega_max]   resonant?")
for k in (1.01, 1.05, 1.1, 1.15, 1.2, 1.23):
    st = Star(k); d = setup(st); S = st.orbits(np.array([0.]), np.array([0.]), 384)['W'][0]**2
    lam = brentq(lambda x: cnum(d, x*S)-1, .2, 1-1e-12, xtol=1e-13)*S; w = np.sqrt(lam); m = np.sqrt(S)
    print(f"{k:.2f}  {w:.8f}  {m:.8f}  {1-lam/S:.6e}      {2*w:.6f}   [{m:.6f}, {Wmax:.6f}]   {m < 2*w < Wmax}")
