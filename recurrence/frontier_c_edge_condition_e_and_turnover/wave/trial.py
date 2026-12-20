"""Coupled finite grids at k=1. No certification of continuous waves."""
import ctypes as ct
import pathlib
import numpy as np
from star import build,demand

class Transport:
    def __init__(self,lib,h,labels,spacing,maxq,info):
        self.labels, self.h = labels,h
        modes, width = spacing
        self.slots = round(width/h)
        self.modes = modes
        self.maxq = maxq
        demand(modes<=512 and modes>2*maxq and modes<=2*self.slots
               and modes&(modes-1)==0,'FFT shape')
        self.wt = info['wt']
        self.twist = np.ascontiguousarray(info['twist'])
        self.z = np.zeros((labels,self.slots,modes),complex)
        self.buff = np.empty_like(self.z)
        self.q = np.zeros((maxq,labels),complex)
        self.prev = self.q.copy()
        self.roots = np.exp(2j*np.pi*np.arange(modes)/modes)
        m = np.arange(1,maxq+1)[:,None]
        self.deriv = m*self.roots[(m*np.arange(modes))%modes]
        self.lib = lib
        self.dims = (labels,self.slots,modes,maxq)
        self.loss = np.zeros(labels)
    def incoming(self,m):
        return self.z[:,:m,m].mean(axis=1)
    def shift(self):
        self.lib.stream(*self.dims,self.q,self.z,self.buff,self.loss)
        self.z,self.buff = self.buff,self.z
        out = self.wt@self.loss
        # At the intervening integer time extrapolate from two half steps.
        nextq = 1.5*self.q-.5*self.prev
        self.prev[:] = self.q
        phase = np.exp(-1j*self.h**2*self.twist[:,None]*(nextq.T@self.deriv).imag)
        self.lib.kick(*self.dims[:3],self.roots,phase,self.z,self.loss)
        return self.h*np.array([out,self.wt@self.loss])
    def energy(self):
        return self.h*(self.wt@(np.abs(self.z)**2).sum(axis=(1,2)))

def loadlib(path):
    lib = ct.CDLL(str(pathlib.Path(path).resolve()))
    zz = np.ctypeslib.ndpointer(dtype=np.complex128,flags="C_CONTIGUOUS")
    rr = np.ctypeslib.ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
    lib.stream.argtypes = [ct.c_int]*4+[zz,zz,zz,rr]
    lib.stream.restype = None
    lib.kick.argtypes = [ct.c_int]*3+[zz,zz,zz,rr]
    lib.kick.restype = None
    return lib

def run(model,cut,h,main,sec,end,libpath,*,probe=True,
        clock=1.,feedback=1.,trial_path=None):
    rays, rows, forced, center = model
    wt = rays[1,1]['wt']
    alpha = np.sqrt(2*np.max(abs(rays[1,1]['twist']*forced)))
    G = wt@abs(forced)**2
    lib = loadlib(libpath)
    active = {}
    for (r,l),info in rays.items():
        if r>cut:
            continue
        data = dict(wt=info['wt'],twist=clock*info['twist']/alpha**2)
        active[r,l] = Transport(lib,h,len(wt),main if r==1 else sec,cut//r,data)
    active[1,1].prev[0] = forced
    loss = np.zeros(2)
    work = [0.]
    slopes=[]
    hits=np.zeros(len(rows))
    times = round(end/h)
    # Save the complete applied rows before any angular kicks.
    if trial_path is not None:
        size = sum(len(keys) for keys,_ in rows[:cut])
        trace = np.zeros((times,size,len(wt),2),dtype=np.int64)
        grid = np.rint(rays[1,1]['t']*(1<<40)).astype(np.int64)
    principal = []
    partial = []
    stored = [0.]
    for k in range(times):
        offset = 0
        for n,(keys,Q) in enumerate(rows,1):
            if n>cut and not probe:
                break
            xs = [active[r,l].incoming(m) if r<=cut else np.zeros_like(forced)
                   for r,l,m in keys]
            M = np.concatenate(xs)
            q = -feedback*(Q@M)/np.pi
            if n==1:
                q+=forced
                slope = 1-np.imag((wt*forced)@M)/(np.pi*G)
            hits[n-1] = max(hits[n-1],np.max(abs(q)))
            if n<=cut:
                if trial_path is not None:
                    sl=slice(offset,offset+len(keys))
                    vals = q.reshape(len(keys),len(wt))
                    trace[k,sl, :,0] = np.rint(vals.real*(1<<48)).astype(np.int64)
                    trace[k,sl, :,1] = np.rint(vals.imag*(1<<48)).astype(np.int64)
                    if not k:
                        principal.append(offset+keys.index((1,1,n)))
                    offset+=len(keys)
                for (r,l,m),v in zip(keys,q.reshape(len(keys),len(wt))):
                    active[r,l].q[m-1] = v
        slopes.append(slope)
        work.append(work[-1]+h*slope)
        for (r,l),ray in active.items():
            loss += r*ray.shift()
        if trial_path and (k+1)%round(.15/h)==0:
            direct = sum(r*v.energy() for (r,l),v in active.items())/(4*np.pi**2*G)
            demand(abs(direct+loss.sum()/(4*np.pi**2*G)-work[-1])<2.e-9,
                   "independent stored energy vs signed budget")
            stored.append(direct)
        if k+1==round(7.5/h):
            over = sum(r*v.energy() for (r,l),v in active.items() if r>1)
            partial = np.r_[loss,over]/(4*np.pi**2*G)
    if trial_path is not None:
        np.savez(trial_path,trace=trace,grid=grid,
                 alpha=np.int64(np.rint(alpha*(1<<40))),primary=principal,
                 indices=np.array([u for keys,_ in rows[:cut] for u in keys]))
    loss /= (4*np.pi**2*G)
    spectrum = np.array([r*v.energy() for (r,l),v in active.items()])/(4*np.pi**2*G)
    return dict(alpha=alpha,G=G,loss=loss,spectrum=spectrum,hits=hits,partial=partial,stored=stored,
                work=np.array(work),slope=np.array(slopes))
