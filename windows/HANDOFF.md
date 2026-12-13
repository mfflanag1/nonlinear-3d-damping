# Forward XII · Review map

13 December 2026 · [Results and qualifications](STATUS.md) · [Manuscript](paper/main.pdf) · [Audit](verify/AUDIT.md)

This directory is self-contained for rebuilding the PDF and the ten numerical checks. Run `sh verify/reproduce.sh` here. The script checks the SHA-256 manifest, uses one low-priority local process at a time, stores output in a fresh directory in `work/`, compares the numerical logs byte for byte and compares the extracted PDF text. It does not replay the external spectral certificates or establish the mathematical claims.

## Read the 3D argument first

1. Start with Lemma 4 and Section 14. Check the moving moment condition when mass escapes the compact core. Check that translations and boosts are handled separately, and that the centered complement is invariant and coercive. The force estimate for arbitrary data takes place first modulo translations. Recovering the full compact field uses the position moment after the free and coupled pieces have been recombined.
2. Test Theorem 18 with phase spikes supported on the cutoff layer, large velocities and an arbitrary angular spectrum. The retained perturbation has bounded weighted energy. The discarded part has small free field for every time even though its weighted phase norm may be infinite. The power \(2/7\) results from balancing the two layer estimates. The earlier spherical sections are unnecessary here apart from the amplitude and elementary geometric bounds.
3. Check the order of limits in Theorem 20. First take the linear continuous-spectrum average uniformly on bounded data by compactness of the force map. For pure stars the time dependence of the stationary response is controlled by testing the kinetic equation on smooth invariant functions. Approximate these tests before taking the small-amplitude limit. In the reverse direction the variance of the absolute cosine matters because the template can rotate.
4. Read Lemma 21 and Theorem 22 independently of the damping criterion. Check the two-return matrix derivative at vanishing angular momentum and the time change in the spacetime norm. The coefficient on the returned phase gradient must be exactly one. Check the uniform adjoint input for rotation derivatives and the time derivative. In the moving-particle calculation the velocity constraint comes from the two endpoint positions. There is no assumed lower bound on a global Jacobian.
5. Corollary 23 drops the small supremum-distance bootstrap. It pays for shorter time pieces. Check the length factor in the squared kernel norm before summing them. Avoid extrapolating the result to all future time at fixed amplitude.

## Read the radial argument separately

* Sections 3–5 give the frequency slice, radial observation and forced response. Check the sign and measure in the response, the compact traces including zero extension, high-harmonic summability and the input needed on the exterior side of a resonant crossing. Condition (R) is stronger than the necessary and sufficient qualitative test in Theorem 17.
* Sections 7–8 separate two issues. Angular-momentum-dependent Casimirs pin the observed stationary response. The Schauder map selects an actual comparison. The small-angular-momentum mask keeps a uniform density lower bound at the center. The averaged initial distribution differs from the actual input.
* Sections 10–11 explain why the unmodified source estimate cannot just be sharpened by assuming Newton coupling. Recheck the demodulated time triangle and the non-self-consistent reference in (27). The frozen field must include its constant Poisson mismatch. The local virial uses the full time-dependent acceleration. The power margin \(1/180\) is small.
* Sections 12–13 give the lower bound and the qualitative criterion. The two adjoint gap tests are different. The first sees phase information and the second converts it to a force signal. An embedded mode in the qualitative theorem has a diagonal sequence of observation times. Only a genuine gap is used in the inverse-amplitude lower bound.

## Decisive next test

The important missing estimate is at fixed amplitude. In the spherical case a useful target is a bound on the tail of the time-integrated squared force relative to a fixed comparison selected from the dynamics. Proving only a smaller power of amplitude in the uniform remainder would still allow a persistent signal. In the gap regime the complex observable in (29) gives a concrete quantity to follow beyond inverse amplitude. Its derivative contains a quadratic term. Whether that term transfers energy irreversibly to the continuous spectrum is undetermined. For general 3D data the nonlinear evolution of the stationary projection must also be controlled after the slow time ceases to be bounded.

No external model review was performed. Prior release files and the separate radial project were left untouched.

