# Nonradial embedded frequencies in two compact polytropes

17 December 2026 · Local research draft · Independent review pending

**Partial exclusion.** The complete dipole and quadrupole problems remain open. The first moment condition and the full field equation together exclude modes across a genuine failure of the centered compression criterion.

The normalization is $y(0)=1$, $\rho=4\pi\int G\,dv=y^{k+3/2}$ inside the star. The force is attractive and there is no central mass. Frequencies below are positive.

| Degree | $k$ | Excluded by this package | Remaining |
|---|---|---|---|
| 1 | 3/2 | $(0,123/1024]$ and $[24,\infty)$ | $(123/1024,24)$ |
| 1 | 2 | $(0,177/2048]$ and $[24,\infty)$ | $(177/2048,24)$ |
| 2 | both | $(0,1/256]$ and $[64,\infty)$ | $(1/256,64)$ |
| $\ell\ge3$ | both | $[54\ell,\infty)$ | No effective degree cutoff here |

All thresholds within an excluded interval are included. For the two dipole stars the low endpoints are 0.1201171875 and 0.08642578125, compared with onsets near 0.0384616 and 0.0109532. The scalar test has upper bounds 0.988 and 0.979. Later tested bins give 1.50218 and 1.32264, so this test fails there. Those last numbers are upper estimates.

## What the diagnostics found

At $\omega_c=\sqrt{A(R)}$ the field $(A-\omega_c^2)r$ belongs to the centered slice and cancels all resonant traces. Its full Poisson residual is $-\omega_c^2 r$. It is an exact spurious compressed root. The centered Rayleigh supremum is strictly above one on an open interval just to the right. The proof uses a field supported near the stellar surface to restore the first moment.

The finer sampled centered maxima were 1.012993 and 1.007463. The translation-orthogonal maxima in the initial scan were 0.38560 and 0.39012. The centered and translation-orthogonal compressions have different meanings. No genuine stellar eigenmode was detected. Truncated Galerkin scans cannot exclude a missed mode.

## Evidence and limitations

- [Paper](paper/main.pdf) and [source](paper/main.tex) give the arguments and constants. Proposition 3.1 gives the obstruction. Theorem 1.1 and Corollary 6.1 give the exclusion ranges.
- [Audit](verify/AUDIT.md) describes each numerical assumption, rejection control, and the two arithmetic passes. [Replay](verify/reproduce.sh) uses installed tools only.
- [Handoff](HANDOFF.md) lists the missing estimates for the finite windows and for a degree cutoff. The all-time mean-square conclusion for general nonspherical perturbations is still conditional.
- Prior work stayed read-only. The package does not update the research registry or request external review. The milestone receipt is local and pending.

