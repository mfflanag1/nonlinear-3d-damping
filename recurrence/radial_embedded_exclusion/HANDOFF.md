# Radial exclusion handoff

17 December 2026 · Local proposal · Independent review pending

## Decision

The [manuscript](paper/main.pdf) gives a computer-assisted exclusion of every nonzero real radial eigenfrequency for the original attractive compact isotropic \(k=3/2\) and \(k=2\) Lane–Emden stars. The sign is \((D-i\omega)g=-\mathfrak wD\psi\) with positive Poisson coupling. Frequencies are in units of the square root of central density including \(4\pi\). For both stars the explicit high-frequency cut-off is 10. The finite proof covers every intervening frequency including internal thresholds.

The [ledger](STATUS.md) gives the precise scope. The mathematical claim depends on the accompanying interval programs and their arithmetic assumptions. It has passed a local self-audit and clean replay. It has no independent review or submission status.

## Proof route

1. Equation (5) gives a signed field identity. A mode must have zero traces on each regular interior resonant curve. The virial potential proves that joint trace injectivity fails.
2. Lemma 3.1 moves only the outer turning point. The ordered time distributions give an integrated estimate on the sine difference, with a factor that cancels the form denominator. On a slice ending before resonance, use (8). This distinction also handles band endpoints.
3. Bound the top response twice. One estimate keeps just the positive terms. The other adds their excess to a static comparison. A rank-one subtraction and one limiting first-harmonic trace strengthen the static comparison for the first star. Equation (9) removes all frequencies above 10. Equation (10) removes all finite-cover harmonics after 192.
4. The interval program fixes a pericentre row and considers every possible outer-radius cell containing its anchor. It sums earlier cells first and maximizes over anchors before adding different rows. The same spatial coordinate and weight are used for both members of a difference.
5. The exact summation gives worst finite cells \([436,437]/512\) and \([330,331]/512\). A separate integer calculation with a larger common tail also passes. An upper bound on the compressed quadratic form suffices. The signed operator could have negative eigenvalues.

## Checks and review priorities

Start with the [self-audit](verify/AUDIT.md). The fresh command is `./verify/reproduce.sh`. The short check `python -BO verify/check_sums.py verify/logs` verifies the saved group totals with a distinct integer implementation. The [transcript](verify/logs/full-run.log) includes both Arb settings, the three principal mutations to the final test and the scan maxima.

- Inspect the Jacobian and normalization against (3), (5) and (10). In particular the Jacobian in the cell weight has its pericentre factor removed and that factor is restored inside the spatial estimate.
- Compare the time and derivative enclosures, the surface-cell integral and the grouping in [cover.cpp](verify/cover.cpp) directly with §§3 and 5. Review the strict floating-point model and the squared-difference accumulation. Both precision runs share this code.
- Recheck the Schur index signs, the normalized rank-one column and the first radial trace overlap. The earlier workspace supplied auxiliary methods only. Their proofs and checks are present here.
- Treat [scan.py](verify/scan.py) as a diagnostic. A finite trace compression may have a spurious root, as the rational control demonstrates.

## Consequence and boundaries

The radial variance term in Track B all-time Theorem 1.1 vanishes under its original hypotheses. For arbitrary \(p_n\) the normalized potentials converge strongly along each extracted subsequence in \(L^2_\tau\dot H^1_x\) to the slow profile, \(t=p_n+\tau/\delta_n\) and \(0\le\tau\le S\). A nonzero static component can remain. The conclusion is restricted to those shrinking-amplitude sequences and radial symmetry. No mode exclusion is asserted for other angular sectors.

The receipt is local and pending. No registry, previous research package, version-control state, release or external review was used to publish or register this result.
