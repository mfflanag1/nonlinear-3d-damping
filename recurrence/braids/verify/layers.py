"""Product pairs versus a layer sweep. No orbit solver or continuum proof."""
import numpy as np

rng = np.random.default_rng(233)
n = 480
size = 273
dx = 1/n
grid = (np.arange(n) + .5)*dx
A = size*dx
s = grid[:size]
c = 1/3
weights = 1.1 + .35*np.cos(9*grid)
om = 3 - 1.1*grid - .35*np.sin(9*grid)/9
om_jump = om[:-1] - om[1:]
energy = grid*3 - .55*grid**2 + .35*(np.cos(9*grid)-1)/81
k = 1.16
gamma = (A-s)**k

def check(name, pos):
    empty = np.setdiff1d(np.arange(n),pos)
    i,j = np.triu_indices(size, 1)
    inv = np.sum(om[pos[j]]-om[np.maximum(pos[i],pos[j])])*dx**2
    vac = np.sum((A/2-s[:,None])*om[np.maximum(pos[:,None],empty)])*dx**2
    gap = np.dot(gamma,energy[pos]-energy[:size])*dx
    rank = np.zeros(n)
    rank[pos] = s
    m = np.cumsum(rank>0)[:-1]*dx
    h = np.arange(1,n)*dx-m
    B = np.cumsum(rank)[:-1]*dx-.5*m*m
    W = h*(m*(A-m)/2-B)
    load = np.zeros(n)
    load[pos] = gamma
    gap2 = np.dot(np.diff(energy),np.cumsum(np.pad(gamma,(0,n-size))-load)[:-1]*dx)
    error = max(abs(inv-B@om_jump), abs(vac-W@om_jump),abs(gap-gap2))
    assert error < 2e-15
    G = B+c*W
    assert np.min(G) > -1e-15
    assert np.min(G-.5*B-c*h*m*(A-m)/2)>-1e-15
    print(f"{name:12} gap={gap:.7f} pairs={inv:.7f} vacuum={vac:.7f} layer_agrees={error<2e-15}")
    return gap,inv,vac

base = np.arange(size)
none = check('sorted',base)
assert max(abs(x) for x in none)<1e-15
g,i,v = check('inside',base[::-1])
assert i>.01 and abs(v)<1e-15 and g>.01
g,i,v = check('outward',base+154)
assert abs(i)<1e-15 and v>.003 and g>.01
g,i,v = check('opposed',(base+154)[::-1])
assert v<-.003 and i>0 and i+c*v>0
for count in range(3):
    g,i,v = check('random',rng.permutation(n)[:size])
    assert g>0 and i+c*v>0
print("PASS layers. Suppressing either comparison misses a positive energy gap.")
