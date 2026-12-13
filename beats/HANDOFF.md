# Forward XV · Handoff

The release lives in nonlinear_3d_damping/beats/. It contains only new work. No changes to prior releases, frozen trees or the research registry are required.

## Reproduction

From this directory run `sh verify/reproduce.sh`. It checks the pinned delivery, runs seven programs serially with the specified low-priority Python and one BLAS thread, compares exact logs on this installation, builds the paper in a fresh directory under work/, fails on warnings or box errors and compares extracted PDF text. Build metadata can differ. The script does not download anything.

## Independent review priorities

1. In Lemma 3 try to break the uniform equivalence of the signed metric when radial eigenvalues accumulate at zero. Verify the two sign supports remain separated in radius and the free cross estimate applies to sign-changing inputs.
2. Recompute all third-order temporal frequencies in (10), including the constant term in the primitive at second order. Check the positive margin between \(0.096\) and \(3/32\). Reversing the rotation convention in only one of the two cubic terms gives a wrong frequency shift.
3. In Proposition 4 follow conjugation of the first-order unbounded angular transport on two adjacent Sobolev spaces. Check both directions of the resonance. The reverse direction is present. Derive its test function (16) from the left eigenvectors, then verify the Taylor cancellation on every action sphere. An integrated residual times the interval length would lose the required power.
4. For Lemma 5 check the quadratic turning coordinate, the radial strip, and the integer-uniform resonance sublevel bound through a negative energy collar. Only a local sign of the derivative near zero angular momentum is needed.
5. For Proposition 6 independently derive the modulated energy identity and the linear cancellation involving the extra time derivative of the potential. Check coercivity with the full phase boundary, including possible exterior mass. Check that no force differentiability or confinement is assumed in the field argument. For the particle estimate, start from the freshly prepared leading term plus the small phase error on each short block.
6. Challenge the two-time rigid-motion inequality with times whose optimizing translations are unrelated. For Corollary 7 verify the exact first moment condition in the centered frame and the energy costs for arbitrary non-symmetric perturbations at the old vacuum edge.
7. In Corollary 9 audit the distinction between an analytic multiplier and an analytic distribution. Review the separate appeal to Forward XIII for particle confinement in this corollary only. Its release manifest SHA-256 is 1e7626220f904622a51238a05ab8b4d1a79acf796cec373d458745c28736a9f5.

## What would settle more of Rung 7

A genuine fixed-datum disproof requires a single small, uniformly localized classical trajectory with a nonvanishing force discrepancy at arbitrarily late times, or a theorem implying the existence of one. The present family has field size tending to zero and duration tending to infinity. Passing to its limit gives the equilibrium. Even unlimited control of the two-mode reduced equation alone would leave the transfer error.

A concrete next calculation is to isolate the quadratic remainder \(\int r_h\{a_\eta,\varphi\}\) in Section 5. The present proof bounds its absolute value, leading to an exponential in slow time. A useful replacement must distinguish the orbit-averaged part from the oscillatory part and control the averaged feedback. A formal division by sums of orbital frequencies is insufficient at resonances. One possible test is to project this term onto opposite-frequency pairs of the fast self-gravitating generator, including point spectrum, and determine whether the form can be removed by a bounded quadratic correction. Quantify the truncation errors before extending the horizon. Controlling only an additional fixed power of the amplitude would still leave the qualitative problem.
