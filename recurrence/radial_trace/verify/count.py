"""Count lattice hits with integer arithmetic. Include low denominators and drift."""
import numpy as np

def experiment(P, denom, length, cutoff):
    # beta=0..denom-1 and alpha=0..denom-1, both divided by denom
    width = 2*length+1
    grid = np.arange(denom)
    visits = np.arange(-P, P+1)
    points, alphas, maxq, worst, site = 0, 0, 0, 0., 0
    for a in grid:
        centers = (-visits*a) % denom
        raw = np.bincount(centers, minlength=denom)
        cum = np.cumsum(np.r_[0, raw[-length:], raw, raw[:length]])
        k = cum[width:]-cum[:-width]
        b = grid[k>=cutoff]
        if not b.size:
            continue
        if a%23==0:
            dist = (b[:,None]+visits*a+denom//2)%denom-denom//2
            assert np.array_equal((abs(dist)<=length).sum(axis=1), k[b])
        points += b.size
        alphas += 1
        # Find the best reduced denominator q<=4*P/K in both coordinates.
        # Test K ||q alpha|| /eta and K ||q beta|| /(P eta) simultaneously.
        q = np.arange(1,4*P//cutoff+1)
        da = abs((q*a+denom//2)%denom-denom//2)
        db = abs((q[:,None]*b+denom//2)%denom-denom//2)
        metric = k[b]*np.maximum(da[:,None],db/P)/length
        metric[q[:,None]*k[b] > 4*P] = np.inf
        m = np.min(metric,axis=0)
        maxq = max(maxq, int(q[np.argmin(metric,axis=0)].max()))
        worst = max(worst, float(m.max()))
        site = max(site, int(k.max()))
    ref = (length/denom)**2/(P*(cutoff/P)**3)
    cost = points/denom**2/ref
    ratio = alphas*denom/points
    print(f"P={P:3d} K>={cutoff:2d} hits={points:6d} max={site:3d} q={maxq:2d} "
          f"joint={worst:.3f} measure/scale={cost:.3f} ratio losing phase={ratio:.1f}")
    assert 0<cost<300 and worst<7 and ratio>7 and site==2*P+1
    assert maxq>=2
for args in [(48, 4096, 26, 16), (96, 8192, 41, 28), (144, 12288, 37, 38)]:
    experiment(*args)
print("PASS simultaneous near-rational locks, exact lattice hits and phase deletion control")
