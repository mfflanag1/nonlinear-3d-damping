# Forward XVI · Handoff

Work is isolated in nonlinear_3d_damping/tumbling/. From that directory run `sh verify/reproduce.sh`. This checks SHA-256 hashes, runs seven diagnostics serially with the designated Python and single-threaded BLAS, rebuilds the paper in a fresh work directory, checks for warnings and box errors, and compares the extracted texts. The work tree is disposable. No downloads are required. The preceding Forward XV release in beats/ had manifest digest 1c62ec2320b2ec4fcdbf861213b436c05322d54d46f57d9413321492b532ef4f on recheck.

## Priorities for a fresh mathematical review

1. Reconstruct the phase response from the Poisson bracket with the stated convention. In particular check the pole, the time reversal of the three generators, the angular selection rule, the \(3/8\) channel weight, the two frequency signs and the negative imaginary part of the upper boundary logarithm.
2. Check the endpoint estimates in Lemma 7 and Section 4, including the coalescing tiny turns and the changing energy domain. Seek a sequence of unit energy potentials concentrating at the center that breaks Lemma 10. Verify the half-derivative mapping at both ends of each regular orbit and the localization of the low-energy Abel data.
3. Try to invalidate the passage from any finite number of branches to infinitely many at one fixed equilibrium. It needs the **additional** real-axis exclusion, trace summability and a homotopy on complete annular sectors. Pointwise positivity at zero alone does not give the required bound.
4. Audit the time-one compactness and the measure-valued left eigenvector argument of Lemma 11. Check the simultaneous inversion restriction and the full three spin constraints. In the nonlinear bootstrap check the phase derivative estimate when the stellar cutoff has an unbounded second derivative. The forced trajectory comparison is only on a fixed negative energy collar.
5. Check both time directions in the two spectral integrals in Section 8. Derive the difference formula by transporting the second prescribed solution along the first flow. Test the contraction in the weighted supremum metric, which needs the spatial Hölder ball to be closed, and the separate argument for continuity of endpoint data in phase \(C^1\).
6. In Section 9 inspect the restart at a more negative time with a different spectral cut. Check that the old path has exactly the fast coordinate used, that it is approximated in the shifted subexponential norm, and that the common support and connected positivity persist in the infinite limit. The required mode amplitudes have no uniform lower bound.
7. In Theorem 12 drop all parity assumptions. Verify the moment bound for translations, the phase convergence input, the logarithmic derivative estimate, the spectral strip and the parametrization by compact balls. Arbitrary conserved Casimirs without a specified phase limit do not supply that input.

## Remaining target

Find or exclude a single initially small solution with one common compact phase support for all future time and persistent changes of force shape after arbitrary translations and rotations. A useful sufficient witness would be two sequences of late times whose fields have rigid-orbit distance bounded below by a fixed positive constant. Another direction is a compactness and rigidity theorem forcing every limit trajectory to have stationary shape and selecting a unique final orbit.

Three approaches here stop short.

* Recenter the delayed trajectories at their departures. The limit is an ancient orbit. Reversing it produces relaxation.
* Insert slower modes in an exponential tail. Chart radii may shrink with the cut. Our diagonal construction takes summably small changes in a weighted norm, which enforces convergence. Repeating it with this topology cannot give persistent excursions.
* Apply the exponential converse to arbitrary confined solutions. That proof assumes the phase limit and exponential force control. Neither follows from compact support alone.

A useful next calculation is the global fate of a branch leaving one of these streaming equilibria. One can work on its conserved phase histogram with the common symmetries, and test whether an outgoing branch can return to a small neighborhood of a second unstable state with quantitative control of the next departure. A first necessary check is a second visit with common particle confinement and a bound on how much of the growing projection can be independently varied. Even a single connecting trajectory does not imply recurrence. No such connection has been established here.
