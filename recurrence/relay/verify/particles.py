"""Independent nonlinear test in a two-species Hamiltonian action model.

Species +/- have V=cos(theta)+/-0.9*cos(2theta)+0.8*cos(3theta).
Their first background harmonics cancel in the scalar field. The species
see opposite second harmonics. We solve unforced particle trajectories
and an independently differentiated rotation on the same grid.
"""
import numpy as np

def measure(T,dt,ny,na,eps,alpha,bridge=.9):
    sig=.092
    om=2+np.linspace(-.57,.57,ny)[None,:,None]
    ph=2*np.pi*np.arange(na)[None,None,:]/na
    tag=np.array([-1.,1.])[:,None,None]
    wt=np.exp(-.5*((om-2)/sig)**2)
    wt*=.008/(2*na*wt.sum())
    base=wt*(1+alpha*tag*np.cos(ph))
    packet=wt*np.cos(3*(ph+T*om))
    mass=base+eps*packet
    assert mass.min()>0
    a=tag*bridge
    def tr(theta):
        c=np.cos(theta)
        s=np.sin(theta)
        return c+a*(2*c*c-1)+.8*c*(4*c*c-3), -s*(1+4*a*c+2.4*(4*c*c-1))
    th=ph+0*mass
    dx=np.zeros_like(th)
    dth=np.zeros_like(th)
    delta=np.zeros_like(th)
    n=round((3*T+16)/dt)
    t=np.arange(n)*dt
    val=np.empty((n,2))
    for i,u in enumerate(t):
        # Nonlinear transport and direct variation at the unperturbed flow.
        V,dV=tr(th)
        V0,dV0=tr(ph+u*om)
        force=(mass*V).sum()
        tangent=(base*dV0*dth+packet*V0).sum()
        val[i]=force/eps,tangent
        step=dt if i else dt/2
        dx-=step*force*dV
        delta-=step*tangent*dV0
        th+=dt*(om+dx)
        dth+=dt*delta
    windows=[abs(t-c*T)<11 for c in (1,1.5,3)]
    peaks=np.array([abs(val[J,1]).max() for J in windows])
    def rate(J):
        return np.linalg.norm(val[J,0]-val[J,1])/np.linalg.norm(val[J,1])
    return peaks,rate(windows[-1]),val[windows[-1],1]
runs=[]
for T,dt,ny,na in [(72,.10,248,12),(120,.10,328,12),(120,.05,392,16)]:
    peaks,e,last=measure(T,dt,ny,na,2.e-5,.43)
    print(f"T={T} dt={dt:.2f} cells={2*ny*na} early={peaks[0]:.7g} second={peaks[1]:.7g} "
          f"last={peaks[2]:.7g} nonlinear_error={e:.4g}")
    runs.append(peaks)
no=measure(120,.10,328,12,2.e-5,.43,bridge=0.)[0]
grid=max(abs(runs[-2]/runs[-1]-1))
print(f"grid_change={grid:.4g} missing_middle_channel={no[2]/runs[-1][2]:.4g}")
assert e<.02 and grid<.02 and no[2]<.12*runs[-1][2]
assert runs[-1][2]>1.6*runs[0][2]
print("PASS unforced two-species particle trajectories versus tangent dynamics, refinement and missing bridge")

