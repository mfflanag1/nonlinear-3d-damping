# Initial regularity and persistent outer matter

14 December 2026 · [Six-page paper](paper/main.pdf) · [Author audit](verify/AUDIT.md) · [Reentry](HANDOFF.md)

**Dynamic lower bound independent of all previous papers.** At a large radius R, take one time interval of length R^(3/2) starting at the initial time. Under a root-mean-square spatial moment bound of order α, let a mass comparable to m = R^(−α) occupy a shell of relative width O(m) in time average. In 3D the spatial moment integrates the angular L² norm of the density in radius. In spherical symmetry it is proportional to the ordinary mass moment. There is no bound assumed on phase derivatives through the interval, force derivatives or speeds.

Theorem 1 recovers a population of order m already in a phase region of volume O(m³) in Kepler units at time zero. Those same particles stay nearly circular throughout the interval. Theorem 1 gives the associated cost of velocity regularity at time zero. The proof first uses only the integral of exterior mass and the corresponding integral of absolute force error along all trajectories, then verifies both from the spatial moment by angular orthogonality.

| Smallness at time zero | Spatial moment order at which this occupation becomes impossible |
|---|---|
| Phase H¹ | 1/6 |
| Phase C¹ | 1/3 |
| Phase C² | 1/8 |
| Order 3/2 velocity differences in phase L² | Every positive order in the theorem |

**Sharpness uses the earlier periodic and many-frequency examples.** They realize the powers below the critical orders. For uniform C² approximation take k > 2. For other exponents see Theorem 2, including the regularity of the stellar edge. The moment in the example is bounded at the chosen power. The radius of support across examples diverges. There is no assumption in Theorem 1 of a harmonic annulus or of a barrier preventing crossings. It does require occupation and a spatial estimate over time. Neither theorem is a decay threshold for general data.

Run `sh verify/reproduce.sh` here with the companion directories present. No external verification has yet been performed on these results.
