"""A deforming material disk, under a time-dependent twist.
Numerical increments from tracked particles versus only the two endpoint arcs.
The segment and arc avoid the test particle, which can be on the boundary.
"""
import numpy as np

def theta(z):
    assert np.min(abs(z)) > 1e-7
    return np.sum(np.angle(z[1:]*np.conj(z[:-1])))

def motion(z,t):
    # Area-preserving linear squeeze, differential rotation, translation.
    u = 1.48*z.real+1j*z.imag/1.48
    out = u*np.exp(-1j*((1.8-.31*abs(u)**2)*t+.32*np.sin(t/4)*abs(u)**2))
    return out+.8*np.sin(.12*t)+.43j*np.sin(.32*t)

def transported_tan(z,dz,t):
    u = 1.48*z.real+1j*z.imag/1.48
    du = 1.48*dz.real+1j*dz.imag/1.48
    a = -.31*t+.32*np.sin(t/4)
    return np.exp(-1j*(1.8*t+a*abs(u)**2))*(du-2j*u*a*(du*np.conj(u)).real)

def trials(T,n):
    time = np.linspace(0,T,n)
    polar = np.linspace(.88,1e-5,n)
    q = 1j*np.exp(.13j)
    p = .88+.22j
    qp = q*np.exp(1j*polar[0])
    path = np.r_[np.linspace(p,qp,n)[:-1],q*np.exp(1j*polar)]
    qtrack = motion(q,time)
    d = theta(transported_tan(q,1j*q,time))
    l = theta(motion(p,time)-qtrack)
    arc = theta(motion(path,T)-qtrack[-1])-theta(motion(path,0)-qtrack[0])
    # Exact chord near the missing endpoint has a small direction error.
    qout = 1.22j
    z = -.38+.22j
    exterior = theta(motion(z,time)-motion(qout,time))-theta(motion(p,time)-motion(qout,time))
    seg = np.linspace(p,z,n)
    ea = theta(motion(seg,T)-motion(qout,T))-theta(motion(seg,0)-motion(qout,0))
    loop = motion(np.exp(1j*np.linspace(0,2*np.pi,n)),T)
    cut = np.count_nonzero(np.diff(np.signbit(loop.real-motion(qout,T).real)))
    assert abs(exterior)<2*np.pi*(cut+5)
    return abs(arc-(d-l)),abs(exterior-ea),d-l,exterior,cut

for dur in (75,190,340):
    a,b,own,ext,cross = trials(dur,55001)
    print(f"T={dur} tangent_residual={a:.6g} exterior_ok={b<1e-8} self_turns={own/(2*np.pi):.3f} exterior_turns={ext/(2*np.pi):.3f} vertical_hits={cross}")
    assert a < .002 and b < 1e-8 and abs(own)>10 and abs(ext)>10
    assert abs(own - np.angle(np.exp(1j*own))) > 6
print("PASS lifted chord, tangent, exterior and line count. Principal endpoint angles lose full turns.")
