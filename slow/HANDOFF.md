# Forward II — guide for a fresh referee

Read [the manuscript](paper/main.pdf) with [the source](paper/main.tex) and [the self-checks](verify/AUDIT.md). The two new forward papers have had no independent review. The earlier scattering audits do not cover them.

## Priority checks

1. Start at Lemma 5. Try to generate a nonzero invariant torque from a fast covariance with embedded modes or accumulation at frequency zero. Check both domain cuts, the trace in a real Hilbert space and the order of limits. Verify that the covariance is available only for compact observables.
2. Work backwards to Proposition 4. Check the use of the generalized Antonov inequality on the energy projection, slope of the Casimir near vacuum, loss of mass far outside the star, and the use of a *truncated* center. Momentum is assumed zero. The center of mass of an escaping tail is never bounded by its mass alone.
3. Test renormalization at the initial trace, disintegration at almost every action pair and coupling of two signed populations. The comparison argument of Proposition 6 assumes regularity of \(q_*/p+P\Phi[q_*]\). It does not give unrestricted uniqueness.
4. Check the polarization identity for conservation without the angular momentum cutoff, the translated minimizers and the exterior penalty needed for the prepared-data center estimate. Then attack Theorem 9 by choosing time-dependent translations and rotations of arbitrary templates. The two-time estimate precedes the template statement.
5. For Proposition 7 inspect the weighted Hilbert–Schmidt estimate and the spectral representation of the covariance. This refinement is logically dispensable for both shape and static obstruction results.
6. Verify the sign and harmonic normalization in both probes. The comparison example in Section 7 only uses the static construction from Forward III. The rest of this proof is independent of Forward III.

## Where to push next

The fixed-amplitude problem needs information beyond compact slow intervals. One route is a stability estimate for the rotating population uniform in slow time together with an analysis of resonant forcing at the next order. A competing route is decay of the fast field around an evolving, shape-changing reference, including a characterization of true linear eigenfields. Neither follows by taking the limits in the opposite order.

Use a disposable copy for reproduction. From its root run `sh verify/reproduce.sh`. The script verifies the SHA-256 manifest, compares two logs byte for byte and compares extracted PDF text after a clean build. The generated working files are excluded from the manifest.
