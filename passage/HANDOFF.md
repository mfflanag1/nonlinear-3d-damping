# Forward XVII · Handoff

All new work is under nonlinear_3d_damping/passage/. From there run `sh verify/reproduce.sh`. It checks the prior source when present, verifies the manifest, runs the seven programs serially and compares exact logs on the project installation. It builds the paper three times under work/, checks for warnings and box diagnostics, and compares extracted PDF text. The tests require the local Python with NumPy and SciPy, TeX and Poppler. There are no downloads. Work directories are outside the release manifest.

## Next global problem

Fix the two disjoint opposite populations from Forward XVI, a nonzero small streaming amplitude, and an outgoing unstable orbit. Keep simultaneous inversion and a half-turn about the spin axis if helpful. The reversible map on phase space is \(R(x,v)=(Qx,-Qv)\) with \(Q=\operatorname{diag}(1,-1,-1)\). A crossing of the exact fixed set of this reversal by a nonconstant outgoing trajectory would give an actual orbit returning to the same equilibrium by uniqueness and reversal. For the chosen branch the crossing must lie beyond the local cone of Proposition 3. A small force distance alone does not imply this phase identity.

Check first whether the outgoing trajectory can meet this fixed set. For a candidate rapid loop, enforce both particle tests in (33) over the complete trajectory. For a scalar streaming weight the projection onto the spin axis must also return on the active patches. A single nonzero net energy change or squared angular momentum change falsifies such a loop. A candidate with an error bound should account for the full tails and the phase-space continuum. Agreement at finitely many orbits is only a diagnostic.

Even one such loop would give a homoclinic trajectory, which converges in force. An infinite sequence of excursions requires a separate global return argument. In particular the local matching in Theorem 1 leaves a middle spectral subspace and chooses its own Hamiltonian correction. It is not a shadowing theorem for a chain of arbitrary resets. One would need to control the mismatch after the nonlinear excursion and continue the same particles in a fixed compact phase set, including all slow and neutral directions.

## Alternative rigidity route

For an orbit returning rapidly at both ends, Theorem 5 gives equality of incoming and outgoing central actions on every occupied trajectory. Determine whether a time-dependent self-consistent potential can be transparent to both actions on this whole open set. A natural first test is the time integral of the potential on every unperturbed torus, projected against both action derivatives. At a fixed temporal frequency the radial and apsidal channels probe different sets. A proof must control the kernel over the continuous frequency range and the nonlinear replacement of the true orbit by an unperturbed orbit. A result only for fixed temporal bandwidth or for tails with quantitative rates must keep those hypotheses.

## Independent review order

1. Check the conditional statement of Theorem 1 before using any eigenmode. Verify projection onto both time directions by compactly supported Hamiltonians, the two quadratic constraints, reversibility, the conical section through zero and the uniform fixed point on the double interval.
2. Verify that differentiating the shadowing error is legitimate for \(1<k<2\). The proof compares the flow derivatives and uses the Hölder derivative of the cutoff. Audit the short continuation at each end.
3. Independently challenge Forward XVI, Theorem 9, Section 4, in particular the real-axis exclusion and count. If it fails, retain the matching statement conditional on tails and separate Theorems 5 and 7 from Theorem 4.
4. In Theorem 4 check the factor proportional to the inserted mode in the error of (24), the order of choosing a radial pair versus its amplitude, and the reflection term in the full rotation optimization. No uniform translation modulus across modes is assumed.
5. In Theorem 5 try to change the integer cycle matrix across the zero set of the target weight, shrink a normal circle at a pole, or pass through a radial orbit in the inactive region. Recheck the central scale and the shear argument at \(k=2\).
6. Theorem 7 uses only \(C^1\) closeness in the visits. Check the finite-dimensional linking proof in Lemma 6, the mean-angle equation, compactness of positive-level loops, the fixed-period action exclusion for the adjusted family and the uniform constants after the parameter box is shrunk.

No external model review, registry updates, pushes or modifications to older releases are required by this handoff.
