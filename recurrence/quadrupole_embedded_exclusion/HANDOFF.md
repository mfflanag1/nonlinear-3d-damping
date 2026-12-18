# Continuing the nonradial exclusion

Read [STATUS.md](STATUS.md) for scope and [the manuscript](paper/main.pdf) for definitions. The main theorem excludes real positive modes in degree two and every degree from 524,288 onward for both requested stars. The independent replay checks integer arithmetic, while the derivations and interval enclosures await independent review.

## How the quadrupole closes

Normalize a nonzero field to energy one, including the exterior term. Pair opposite orbital harmonics in the exact weak field equation. A mode has response one and its orbit coefficients vanish at every interior resonance. No angular translation constraint or centering condition enters. The proof applies the scalar bound only to fields satisfying these necessary conditions.

1. The time and apsidal derivatives are controlled by the inverse radial polynomial. The new curvature checks on the regularized angle give \(\pi/32\le\Delta_L\le\pi\) at fixed energy, with a better lower bound near circles. These inequalities also regularize crossings in higher degrees.
2. The slow pair \((-1,2)\) has no uniform monotonicity in the two turning radii separately. The proof compares along each radius and also at fixed energy. In the third comparison the loss at the circle is exactly offset by the factor \(B-X\) in phase volume. The estimate near \(a=0\) is uniform as the frequency approaches zero.
3. For ordinary pairs, maximize over all consistent pole panels at each fixed pericentre before adding strips. The \(64\)-by-\(32\) mesh uses every outer panel starting at the strip's lower corner. A separate branch covers a terminal orbit even at equality. The signed primitive of \(r^2\cos(d\theta-j\varphi)\) controls the size and variation of the orbit tests.
4. Static payment first uses a positive Sturm comparison. Above \(3/16\), impose additional certified zero traces on the full static Green operator. A rank-sixteen approximation only proposes vectors. A Hilbert–Schmidt remainder and an interval Gram estimate cover the infinite-dimensional complement. At \(9/8\) switch to kinetic payment. From 2 to 64 integrate in \(\nu^2/\omega^2-1\). Beyond 64 control the first harmonic above the pole by a periodic integral and all later harmonics by kinetic Parseval.

The finite proof is most sensitive close to a slow circular maximum in the first star and just above the switch to frequency integration in the second. The raw positive diagnostic has its largest values elsewhere. Its trial basis is useful for ruling out obvious candidates before building a mesh.

## Why the degree cutoff is effective

The ordinary harmonics are counted at common relative frequency on each outer-radius panel. The radial Green kernel localizes in both the turning angle and the polar angle. Applying the polar version after one integration by parts keeps the count from growing too quickly with \(\omega/\ell\). For \(j>0,n<0\), keep \(h\) fixed and order the integer solutions in \(L\). The gap to a circle controls the number of solutions, and the opposite ordering controls distance from a radial orbit. The two extreme solutions and the remaining ones have different small-denominator estimates. The exact second angular moment improves the weighted sum. This gives the two decreasing tests of Section 7, independently of any trial-space truncation.

The cutoff is large. The worst bound at \(2^{19}\) is in the lower-frequency case for \(k=2\). In that case the main cost is the sum over negative radial indices. A practical next experiment would retain the joint dependence of \(\Delta_L\), \(T_L\), \(g\), \(\kappa\) and the normalized time density instead of using uniform bounds on a whole energy slice. Any smaller cutoff needs a new check of monotonicity and both starting values.

## Next finite degree

For \(\ell=3\), the equatorial indices are \(\pm1,\pm3\). The pairs \((-1,3)\) and \((-2,3)\) need a fixed-energy analysis. The latter changes sign when \(\kappa=2/3\). Select the positive representative on each side. The present bound for the quadrupole primitive uses a Cartesian quadratic and does not apply unchanged to these harmonics. A useful first test is the rectangular Galerkin residual with all field equations retained, followed by a direct comparison between the energy-slice estimate and the full kernel bound. The only range requiring new work in the present units is \(0<\omega<162\) for degree three.

## Audit priorities

- Check the factors of two in the phase measure, the polar derivative and the curvature of the apsidal integrand.
- Check that the signed primitive enclosures contain intermediate points and that shell tests are bracketed on an entire frequency cell.
- In the fixed-energy comparison check both exits of the rectangle. In the ordinary comparison check both panels at the diagonal and the terminal alternative independently.
- Distinguish the lower panel value of \(B\) from the actual \(B\) when using the displacement integral. The final frequency integration uses the universal bound after canceling the latter, and enforces a nonnegative kernel up to the rounded endpoint. These changes were included in both final precision runs.
- Recheck the angular count at the two extremes, the polar localization estimate and the periodic variation before summing the azimuthal weights.

The package contains its own versions of the profile and orbit routines adapted from the local studies named in the paper. There are no numerical dependencies on those studies. Keep this lane separate from any radial, dipole or other audit. The pending handoff receipt has not been synchronized.
