# Author checks for the quantitative periodic construction

14 December 2026. Pending independent verification. No previous external verdict applies to this proof.

## Checks of the mechanism

The first angular inverse in the paper is derived from a weighted average with support in (−1,1). Its logarithmic companion has lower normal flux one. The width normalization adds an exact homogeneous solution before cutting off. It is essential for bounding the derivative lift at a fixed fraction of the shell width.

At fixed density tolerance the lower and upper joins may be checked using the concavity of the squared-radius ceiling, including in vacuum. The primary is attached by the two independent central parameters. The outer continuation uses the true potential and extends the cutoff through negative values of E²−l. The temporary zero bridge is only a comparison. All final examples have a positive bridge. The stationary partition applies smooth functions to dimensionless margins. With unscaled flat margins its derivatives could be much larger than the asserted powers.

The compensated radial density has integral zero. Its translate gives no center shift. In the inner frame the stationary primary retains its full force while the background contributes precisely the acceleration of the origin. The signed terms see only the harmonic force. Their phase volume and derivative bounds use the cancellation of the first derivative of H²−l on the circular set.

The physical dilation rescales phase volume by D^(3/2). The outer H¹ cost is at most a constant times D^(−1/4) δ^(−3/2), so D ≥ δ^(−6−4ν) suffices. Energy errors are O(δ) before the final dilation by the L¹ and force L² bounds, even when the initial C¹ error is only O(δ^ν). The latter exponent accounts for the stellar edge.

For the optimized gap, the strongly concentrated inner field first excludes remote frame translations by the norm comparison in physical units. Only inside the resulting translation range do we use the exact vanishing cross term. The coefficient 4π in the squared cost can be computed both by the explicit force of the unit ball and by one third of 16π² times its squared density norm. The estimates are relative to the displacement difference and permit arbitrarily close pairs of phases.

## Seven diagnostics and controls

| Program | Quantity computed | Deliberately changed calculation |
|---|---|---|
| [band](band.py) | Direct polar velocity integral, width-normalized lift, and outward and inward Poisson continuations | Skip the lift or trim negative E²−l |
| [shoot](shoot.py) | Two-parameter regular central fit with a positive bridge and a differential determinant | Leave the mass parameter fixed |
| [join](join.py) | Couple the computed inner edge to the actual connecting law and then to three regular polytropic centers | Use data at the wrong matching sphere |
| [reserve](reserve.py) | Velocity quadrature of the scaled split, spline differentiation, lift of the derivative, and integration back to density | Omit the derivative of the logarithm |
| [fibers](fibers.py) | Moving velocity intersections in Cartesian variables | Use only an energy split and lose a cap |
| [motion](motion.py) | Particle integration with a compact excess and an unchanged harmonic background | Move the entire background |
| [gap](gap.py) | Minimize the directly integrated field difference for a concentrated primary in a pair of homogeneous balls | Co-translate both fields and lose the gap |

Band uses finite-order joins, a short convergent binomial expansion and a tabulated correction. Shoot uses a prescribed target. Join replaces that target by an integrated inner transition with a positive bridge. It neglects the inner bridge's harmonic density in constructing the band, bounded in this run by 2.2 × 10⁻¹⁷, and tests only the interior join. The inactive outer law is not needed inward. The central laws use a polytropic energy edge without the final smoothing. These are finite geometries for checking matching, not a certification of a smallness tolerance.

Reserve uses a sampled bound on the signed correction and tests the identity by a separate velocity integral. The estimate on every positive fiber is analytical. Motion uses a model excess evaluated by radial mass quadrature. Gap minimizes over an axial translation in a piecewise constant density model, with the actual vector force integrated over space. It does not establish the global minimum over the Euclidean group for the true profiles. The asymptotic constant 2√π is approximately 3.544908. The control with the whole star moving has zero optimized cost.

The inherited shoot, fibers and motion tests are unchanged from the original qualitative packet. Band now uses the logarithm divided by the width. Join, reserve and gap are new. No test is a simulation of the complete self-consistent periodic solution. For the earlier development history, the preliminary band and shooting scripts each had a coding error before producing their first results. The retained versions run without those errors.

## Reproduction

Run `sh verify/reproduce.sh` at the manuscript root. The script verifies all manifest entries twice, executes seven low-priority single-worker checks, compares the output to recorded logs byte for byte, builds LaTeX three times without shell escape, rejects diagnostics and compares extracted PDF text. Exact byte reproduction is environment dependent. The standalone archive gives portable instructions.
