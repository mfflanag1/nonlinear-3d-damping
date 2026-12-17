# Reentry for the single-star forward problem

Start with [claims and limits](STATUS.md), then [the proof](paper/main.pdf), [source](paper/main.tex) and [author audit](verify/AUDIT.md). The most useful new forward argument is in §§11–13. Independent review remains outstanding. Proof provenance is in [dependencies](DEPENDENCIES.md).

## Short route through the paper

1. Use §2 through the period formulas, Lemma 4 and the opening of §6. The space is the spherical zero-orbit-mean space with weight \(P_*=-\partial_E f_*\). Its squared energy norm is the phase norm squared less the squared radial force norm. In §12 the primitive \(K\) is the adjoint of \(C\) in the original metric. Changing the adjoint changes the resolvent calculation.
2. Read §11 through Lemma 13. Test the local energy minimum by removing the whole mean velocity. For a pure shift the infinite frequency conclusion comes from the two highest relevant homogeneous velocity coefficients and two complex lines. Check the simple pole case separately. The nonlinear application to finite packets in §11.2 can be skipped on the forward route.
3. Read §12. The field estimate for \(T(z)\) and the absolute continuity argument are independent of the complex line argument. Check the weights at the center, both ends of each frequency interval, the change of metric in (43) and the strong scattering limit. In particular the high-frequency bound loses no inverse imaginary part.
4. Read §13 and the elementary continuation argument at the start of §7. A compactly supported smooth free test has rapidly decreasing current. Its pairing with the true perturbation is compared on each fixed initial time interval and then on an increasing tail. One error is a weighted time integral. The unweighted amplitude does not suffice at arbitrary late times. For the early coefficient use the de-shifted work identity and account for the \(O(\epsilon^4)\) mean motion in those coordinates.
5. For the constructed all-future solutions, read §§1–10, then §11.2. The exact level areas are imposed on the outgoing law before averaging. The mean is solved together with its potential. The finite observation map is linearized by compactness, and the nonlinear equations are solved on finite terminal intervals before passage to the limit. The fields are genuinely time dependent.

## Next mathematical target

For the actual shift let \(B=F_f-F_*\) and \(\psi_s\) be the test in (47)–(49). Preserve the signed pairing in (49) over longer times. The first term has a rapidly decreasing coefficient against a uniformly small field. The outstanding term, after division by the shift amplitude, is
\[
 \epsilon^{-1}\int_0^t\int (f-f_*) B\,\partial_w\psi_s\,dz\,ds .
\]
The direct bound costs \(O(|\epsilon|(1+t)^2)\). A promising refinement is to separate phase drift caused by the stationary part of the field from genuine transfer between frequencies. It would be enough to retain some outgoing signal in a family of tests that continues to have small current. A single linear phase can accumulate a large phase error even if its modulus is unchanged. Check for zero harmonics before using oscillatory cancellation on products. High linear frequencies alone do not prevent rephasing of the nonlinear solution.

A second independent issue is the last occupied particle. Section 13 controls the radial work per crossing, including an arbitrarily small pericenter, by \(C|\epsilon|\). Summing that cost gives only the inverse-amplitude support interval. Seek a signed bound on consecutive crossings, or a one-sided barrier above a fixed negative energy. Small mass outside the star does not give such a bound.

A permanent positive deficit would itself still be weaker than the Rung 7 decision. To prove a negative result, find one fixed small datum with all-future localization and two sequences of force shapes with a fixed positive \(L^2\) gap after optimal translations and rotations. To prove a positive result, identify a limit equilibrium for an open initial class. Results allowing the seed, measurement list or amplitude to depend on the observation horizon do not decide either statement.

## Reproduction

Use a clean extraction of the portable archive. Run the command in the archive README or run **sh verify/reproduce.sh** here with the reference interpreter. The runner creates scratch only below the sibling work directory. Keep this packet and earlier work intact for review.
