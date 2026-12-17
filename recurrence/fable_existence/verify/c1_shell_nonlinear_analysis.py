"""Splits the recorded field perturbation into the part oscillating near the resonance frequency 1 and the slow mean, window by window (window 100, every 200).
Usage: python c1_shell_nonlinear_analysis.py run.npz [run2.npz ...]. A time stepping error moves markers slowly in energy and shows up in the mean, also in the control."""
import numpy as np, os, sys
for f in sys.argv[1:]:
    d=np.load(f); rec,r,dt=d['rec'],d['r'],float(d['dt']); F=rec/r**2; t=dt*np.arange(len(F)); W=int(round(100/dt)); dr=r[1]-r[0]; h=np.hanning(W)[:,None]
    fr=2*np.pi*np.fft.rfftfreq(8*W,dt); band=(fr>.8)&(fr<1.2); print(os.path.basename(f)); print("  window start   oscillating part   slow mean   frequency")
    for i in range(0,len(t)-W+1,2*W):
        x=F[i:i+W]; mean=x.mean(0); Y=np.fft.rfft((x-mean)*h,axis=0,n=8*W); P=(abs(Y)**2).sum(1); k=np.argmax(np.where(band,P,0))
        print(f"  {t[i]:8.0f}       {np.sqrt((abs(Y[k])**2).sum()*dr)*2/h.sum()/np.sqrt(2):.3e}        {np.sqrt((mean**2).sum()*dr):.3e}   {fr[k]:.4f}")
