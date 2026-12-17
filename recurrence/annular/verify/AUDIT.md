# Author audit

14 December 2026 · No independent review of this paper

## Analytical risks checked

The harmonic interval is deliberately wider than the moving overlap and the correction reserve. The stationary angular law has height of order δ⁻², while the uncorrected density discrepancy is of order δ². At fixed δ the dipole lift can be large. The signed correction is supported strictly inside a set of positive values. The required displacement can be chosen independently of the primary depth because the differentiated density B′ has no support in the primary.

The positive bridge is an invariant ellipsoid at the inner edge. In the actual potential its value at a fixed outer energy depends on W. Its total effect is made small after the large distance has been fixed. Setting it to zero permanently would destroy the connected-star claim. The two-sided Poisson continuation uses a concave angular ceiling, with derivative controlled by the enclosed mass even in a vacuum. Velocity sections at the translated edge are protected by turning conditions.

Both copied excess densities have zero mass. The strict force gap follows by taking divergence, fixing the barycenter, removing the common radial background and using compactness of the group variables along any minimizing sequence. The gap is in global L². A local comparison in a frame following the primary need not see this change. The second sequence permits arbitrarily large absolute first moments.

## Independent numerical quantities and controls

| File | Test | Negative control |
|---|---|---|
| [band](band.py) | Direct polar velocity integral, harmonic restoration and continuation of the two exterior ODEs for three thicknesses at zero bridge | Omit lift, then incorrectly impose E²−l ≥ 0 away from the harmonic region |
| [shoot](shoot.py) | Regular polytropic center at three indices with a positive bridge, two-component boundary fit and finite-difference determinant | Leave the mass parameter fixed when introducing the bridge |
| [fibers](fibers.py) | Cartesian evaluation of the joint velocity margins near both ends of the shifted overlap | A naive energy-only split has disjoint velocity sections despite overlapping positions |
| [motion](motion.py) | Newton mass quadrature for a compensated regular concentration, then ODE transport inside and outside the translated part | Translate the whole harmonic background too |

The first test uses a high finite-order approximation for flat joins, a truncated binomial expression for a small density deficit and an interpolated Green lift. Its angular deficit check is relative to constant density. The second treats a prescribed boundary target and a polytrope with the original energy edge, independently of the first continuation. The fourth uses a model compensated source. The trajectory error is a comparison with frame transport using that source. None is a numerical proof or a long-time integration of a self-consistent star. During preparation the first run of the band script had a Python unpacking typo, and the initial shooting call used an unsupported solver keyword. Both were corrected before producing test results.

## Reproduction

Use `sh verify/reproduce.sh` from this packet root. Pins are checked before and after. The diagnostics run with one low-priority process at a time. The three-pass build checks warnings and compares extracted PDF text. Portable instructions accompany the review archive. The campaign file preserves the early proposal for moving only the outer layer and records the change to the simpler moving-primary proof.
