# Reviewing (54) and resuming the critical estimate

[Research draft](paper/main.pdf) · [TeX](paper/main.tex) · [Scope](STATUS.md) · [Checks](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md) · [Earlier (54)](inputs/flux.pdf)

## What to read first

Start at pages 1–2, then pages 22–24. The new estimate (S) controls a specific part of the nonlinear integral of [the earlier paper](inputs/flux.tex). The physical force is attractive and \(\ell=|X\times v|^2\). Time averages have divisor \(N\) through a first possible exit, even on the final shortened window. The target is the sum of **two** angular derivatives of the smoothed source in the sense of (4), with orders one and two and their own scale factors.

For the shortest independent line of review, check the chart and work calculation in §3, Lemma 2 in §4, and Theorem 8 in §11. Theorem 8 does not require the long comparison of self-consistent forces, the crossing theorem, or the other new theorems. Its conclusion is about transport on short blocks. Permanent confinement by the product test in Theorem 7 additionally uses the earlier first-exit argument.

## Proof checks in order of risk

1. **Test (53) on the full momentum range.** In §§3–5 the sources reaching the central shell have \(B\lesssim M\) for the speed and angular momentum bins of (9). In §11 only \(AB\lesssim M\) is available. Recompute the terminal bisection term in this range and the \(A^2\) gain on the angular drift. Pair the projected discrepancy with its projection squared as an operator, bounding the gradient of the test in two different norms. Check flat and preserved measures separately. Try nonlinear observables that are indicators of thin density intervals.
2. **Try to invalidate (11)–(18) at an inner turning point.** In (11) the two legs give a sine. At fixed stellar frequency, differentiate the radial speed squared in the rescaled momentum variable. Check that the mixed derivative estimate survives energy substitution. In (17) first integrate the square-root singularity in each variable by Schur's inequality. A pointwise square at an individual turn need not be integrable. In the endpoint comparison count a parent once, with both free children launched from true endpoints. The \(L^1\) discrepancy cannot be inserted as an \(L^2\) bound.
3. **Reconstruct (24)–(26) and the longer groups.** The interior work stays inside the translated test. Linearization is only in the outside change. At each dyadic merge the factor multiplying the second child's work changes along the same true labels. Summing independent short-block absolute values for the exterior would require \(M h_2 d\) to be large. Only \(M h_1 d\) is large. Check the velocity averaging argument for the contribution outside the small ball.
4. **Try to break the delayed test (48).** For each \(H\) choose an arbitrary earlier or later real launch time in (44) before estimating errors. Use a difference of two increments from the same launch for both endpoints. Keep the first leg in both shifted tests. Enlarge the windows in each list to the common dyadic length, account for overlap, and check that constants multiplying \(M^{-1/2}\) have no hidden positive powers of \(M\). For (51) the source projection is on \(h/J\) before the physical cutoffs, and the width outside the signed slope interval is \(|j'|h_2/4\). The projection in the receiving factor is on \(h\).
5. **Challenge the obstruction separately.** Derive (40) from the time derivative of enclosed mass. The force at both ends has to vanish on the tested shell. Check all logarithms in (35)–(38), the seam error in (42), the contribution of the stellar target and the common phase used across each segment. Check the last paragraph of §9 against any claim that the observations can be realized by true evolution. No such claim is made.

## Exact next target

Use \(D_H^{\rm nl}\) and \(\mathcal L_\tau\) from §11. Let \(B^\theta_{\le}\) include the angular bands through the greatest power of two at most \(\tau^{-3/4}\). For the grid and logarithmic choices of §2 the remaining quantity is
\[
 \frac1N\int_I \sum_{j=1,2}
 \left\|S_j\sum_{H\ {\rm completed}}
  R_{s-e_H}(B^\theta_{\le}-\mathcal L_\tau)D_H^{\rm nl}\right\|_1 ds .
\]
The sums use complete groups. Its difference from (4) is bounded by a positive power of \(d\) by (S), the very high angular estimate and the unfinished group argument. The absolute value goes **after** the sum over \(H\). Proving a power gain here would settle the conditional confinement step under the earlier guard and critical force bound.

At a fixed output \((j',\xi)\) the unresolved argument of the block transform is \(\xi+j'(s-e_H)\). For \(j'\asymp d^{-1}\) and \(s-e_H\asymp d^{-1}\), a low output can sample the receiving band of (28). A way to look for cancellation is to compare two different block endpoints on this same Fourier line, using (53) whenever the line traverses the narrow region, while retaining the signed work shifts outside it. Another sufficient route is the adaptive minimum in (47). Its smallness is open. Reusing an \(L^2\) bound at different times as if all projections were orthogonal at a single snapshot would lose the actual evolution.

The independent observations in §9 satisfy strong static constraints and can defeat amplitude estimates for the signed replacement. They cannot defeat the true-solution result by themselves. The initial-data relaxation question and the possibility of a single confined solution with a recurrent absolute force gap remain separate.

## Reproduction

From a fresh extraction run `sh verify/reproduce.sh`. The script uses `FILTERED_WORK_PYTHON` if set. It checks two manifests before and after the runs, executes six numerical diagnostics serially and rebuilds the three PDFs for text comparison. It writes scratch in an adjacent work/filtered_work directory. This is a local research packet with pending review. It runs no external review or publication service.
