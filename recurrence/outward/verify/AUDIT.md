# Author audit and controls

13 December 2026. Research drafts with pending independent review. The results rely on named prior manuscript estimates. No earlier review verdict has been transferred to these new proofs.

## Load-bearing checks

- Main Lemma 2 uses the complete two-frequency Jacobian. A nonparallel character varies transversely with a lattice determinant bounded below. At a circle the Jacobian in amplitude contributes a factor b, also present in phase volume. For parallel characters a fixed-width test loses a full character factor. Balancing free transport against the divergence uses width δ/max(1,|c|)^(1/2). Before summing, write the phase gradient in common coordinates. The Jacobian coefficients can depend on angle, so differentiated modes are not automatically orthogonal.
- With cutoff max(1,|c|) ≤ ε^(−11/20) the tube power is 47/80. Smoothing on scale ε^(9/5) against the vacuum cutoff ε^(11/10) leaves 7/10. The removed vacuum layer costs ε^(11/20) in norm. On a circular slice the radial amplitude and orientation are truncated only for the contact average, with the truncations removed last.
- Main Lemma 3 pairs the ordinary bounded source against the integral of the time supremum of a test. The square root of the physical length appears there. No small L¹ assumption on normalized phase error is used. The first pass gains 1/16. The second pass uses β = 1/32 and τ = 1/128, giving powers 129/256 for the independent average and 65/128 for the ordinary source. Both exceed 1/2. The small margin is asymptotic and gives no practical streaming threshold.
- Main Lemma 4 retains the principal fractional term at both signs. An indefinite matrix with the same eigenvalues need not obey the inverse bound. Lemma 5 uses the adjoint lift and finite-dimensional equivalence only for the coefficient of its first expansion, before restoring the exact error. The contact slice uses the actual lift and the positive Gram matrix of the three circular monomials.
- Branch Theorem 1 takes the early-time limit at fixed ε before sending ε to zero. The absence of a quantitative starting time is essential. The two measurement times in the later linear test are s and 2T−s. The second is at least s, but a derivative on the nonlinear test can cost the entire elapsed time. The phase mismatch is not a force distance.

## Diagnostics

The runner pins the two source files and PDFs, 27 upstream inputs, six local scripts and their reference logs. It compares 14 logs byte for byte and the layout-preserving text from two new three-pass, warning-free builds. The original handoff and catch-up pins are checked separately from the project root.

| New script | What was compared |
| --- | --- |
| tubes.py | Numerical free and divergence norms for a smooth tube at harmonics up to 16,384. The measured balanced powers are 3/4. Fixed and excessively narrow widths lose the gain. The exponent comparisons also use rational arithmetic. |
| coarea.py | A radial-frequency slice computed from Newton orbits on a k = 1.5 star. The independent norm falls by about a factor two when the band is quartered. The parallel norm stays one. The quadrature uses an interpolated slice. |
| arcs.py | A forced time-dependent angular product verifies the short-arc identity to roundoff. Omitting rotations produces an order-one discrepancy. Direct pole integration checks the width factor and its failure on a broad family. |
| resolvent.py | A defective dissipative triangular matrix has bounded distance times inverse norm. Dropping the sign makes the same spectral-distance ratio exceed 10¹⁰. Direct complex quadrature checks the sign and coefficient π in the circular expansion from both sides. |
| branch.py | On three Lane–Emden stars the kinematic torque determinant for a prescribed polynomial quadrupole divided by the predicted limit approaches one. Opposite detuning flips its sign. This does not compute the nonlinear branch or its eigenfunction. |
| phase.py | Rotated-frame identity, phase separation on a finite time mesh and controls with conjugate and flat profiles. The all-time argument is in the proof. |

The inherited checks are the four circular diagnostics, the earlier imposed-field crossing, stellar coarea slicing, weighted restriction and double-pole testing. All numerics are diagnostic. They provide no interval certificate of kernel existence, frequency exclusion, long-time force evolution or recurrence.
