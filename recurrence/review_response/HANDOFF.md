# Reentry after Forward XX

Read [current status](STATUS.md), [review response](RECONCILIATION.md), [self-audit](verify/AUDIT.md), the [new source](sphere/paper/main.tex) and the [original decision problem](../../handoff/CODEX.md). This record supersedes the pending-audit language in the frozen records. The independent report checks the XVI–XVII baseline only. Nothing here has independent approval.

Run `sh verify/reproduce.sh` from this directory for the 33 log comparisons and three builds. Use `nice -n 10 sh handoff/check.sh` from the project root for the historical baseline. Use the specified Miniforge interpreter, one BLAS and OMP thread, no bytecode and reduced priority. Outputs from reproduction stay in `work/`. Preserve the review directory and all pinned packages. No automatic external calls, registry update, push or release.

## Decision point for the next attack

XX §5 attacks the possibility in the [XIX handoff](../trapping/HANDOFF.md) that many individually small near-zero carriers sustain an even nonspherical field. The resulting question is whether a weak exact pulse can convert a significant fraction of its normalized force energy into **nonzero physical frequencies**, avoiding the shrinking band. A concrete sufficient condition to rule out a visible pulse is
\[
 \frac1T\int_0^T\int_{\mathbb R}\|G_{s+\delta t}-G_s\|_2^2\,ds\,dt=o(1)
\]
for one fixed \(T>0\) and \(G=-\nabla\Pi P\) as in XX. Corollary 4 would force its scaled energy to vanish. This additional temporal regularity has not been proved for the self-consistent solution.

1. Work first on compact regular action bands. At a fixed nonzero physical frequency, use energy and momentum transmission together. Compare the two fast Fourier channels using the frequency derivatives in both actions. At a fold, partition before trading a frequency integral for an action integral. Do not assume global apsidal monotonicity.
2. Keep track of which branch is actually observable. A vanishing time integral of the normalized force energy still permits a short burst. Seek a bound for its duration or a lower estimate from the spectral projection. The known incoming asymptotic only controls the very early part of the branch. Avoid postulating that its radius remains comparable to \(\delta^2\).
3. Try to establish a uniform spatial envelope through the first departure, or isolate the first place the ratio of force to extrapolated projection becomes large. Track the radial and odd sectors separately. The uniform conclusion in XX applies only to even nonspherical degrees.
4. If a proposed crossing survives, apply the exact, then the approximate, tests of XVIII–XIX with their own hypotheses. For an approximate match equation (8) in XX is unavailable. A second excursion still needs attachment and iteration on a common compact phase support.

## Adversarial checks before relying on this package

Start with the passage from (15)–(17) to (14) in XX. In particular check the frozen frequency derivative, true volume at restarts and the integrated inverse radius. Next try to break (20) and the two uses of Hilbert-space compactness after (21). In the spherical argument try a large transverse mean, rough time dependence, and a torque concentrated in a narrow angular cap. For XVII Theorem 8 try an incoming point close to a singular orbit and test the immersion argument on a fixed singular leaf. For XVI use an outer turning point beyond the surface while the other turn approaches zero.

The packet includes a pending local milestone receipt only. Keep the original baselines distinct from these proposals and retain the no-routing instruction unless the user explicitly changes it.
