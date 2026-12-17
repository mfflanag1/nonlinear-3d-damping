#!/usr/bin/env python3
"""Independent check of the frequency-dependent part of d1_radial_spectrum.py.

Exact on every orbit: (d/dt)^2 (r^2/2) = v^2-rU' = 2E-2(U+rU'/2), hence for every harmonic m>=1
      (U+rU'/2)_m = (m W)^2/2 * (r^2/2)_m .
This tests angles, frequencies and harmonics together. Controls use a wrong power of W and a wrong W.
Second check: the resolvent sum against a direct time-domain solve of (D^2+lambda)u = psi-<psi>.
"""
import numpy as np
from d1_radial_spectrum import Star
for k in (1.1, 1.5, 2.5, 3.2):
    st = Star(k); rng = np.random.default_rng(1)
    e = rng.uniform(.02, .95, 400); kk = rng.uniform(.01, .98, 400); o = st.orbits(e, kk, 256)
    r = np.sqrt(o['s']); a = -st.th(r)-r*st.dth(r)/2; b = o['s']/2
    h = lambda f, m: (f*o['w']*np.cos(m*o['ang'])).sum(1)
    err = ctl1 = ctl2 = 0; sc = np.abs(h(a, 1)).max()
    for m in range(1, 9):
        A, B = h(a, m), h(b, m); W = o['W']
        err = max(err, np.abs(A-(m*W)**2/2*B).max()/sc)
        ctl1 = max(ctl1, np.abs(A-(m*W)/2*B).max()/sc); ctl2 = max(ctl2, np.abs(A-(1.01*m*W)**2/2*B).max()/sc)
    # time-domain resolvent: finite Fourier on a uniform angle grid versus the harmonic sum
    lam = .7*(o['W'].min())**2; f = np.cos(3*r)
    harm = sum(2*h(f, m)**2*(m*o['W'])**2/((m*o['W'])**2-lam) for m in range(1, 80))
    i = 7; N = 512; th = 2*np.pi*np.arange(N)/N; ang = np.minimum(th, 2*np.pi-th)
    ff = np.interp(ang, np.r_[0, o['ang'][i], np.pi], np.r_[f[i][0], f[i], f[i][-1]]); ff -= ff.mean()
    D2 = -2*np.eye(N)+np.roll(np.eye(N), 1, 0)+np.roll(np.eye(N), -1, 0); D2 *= (o['W'][i]*N/(2*np.pi))**2
    u = np.linalg.solve(D2+lam*np.eye(N), ff); direct = (ff*(D2@u)).mean()
    print(f"k={k}: harmonic identity err={err:.1e} controls: wrong power={ctl1:.1e}, 1% wrong frequency={ctl2:.1e}; "
          f"resolvent harmonic={harm[i]:.6f} direct={direct:.6f}")
