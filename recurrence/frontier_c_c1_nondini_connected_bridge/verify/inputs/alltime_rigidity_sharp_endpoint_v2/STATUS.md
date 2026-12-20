# Release #31 v2 · Transport, shear and half-line rigidity

18 December 2026 · Analytic research draft · Independent review of v2 pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Changes by line](DIFF_V1_TO_V2.md) · [Handoff](HANDOFF.md) · [Audit notes](verify/AUDIT.md) · [Replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256)

## Review status

| Assessment | Fatal | Substantial gap | Locally repairable gap | Formula or sign slip | Exposition or scope |
|---|---:|---:|---:|---:|---:|
| Independent v1 report | 0 | 0 | 1 | 0 | 5 |
| V2 local assessment of remaining findings | 0 | 0 | 0 | 0 | 0 |

The independent report applies to v1. All six reported items have local revisions. The [milestone](milestone.json) remains an unfiled local proposal. There is no independent v2 verdict or submission approval.

## Exterior shells

All rigidity results assume classical spherical solutions confined to a common compact phase box for the entire interval. They apply on the whole line and on either half-line without a recurrence assumption.

- **Theorem 1** gives stationarity of a sufficiently small exterior shell in \(C^{1,\beta}\) for \((\sqrt3-1)/2<\beta\le1\). Lemma 2 now proves joint \(C^{2,\beta}\) regularity of the signed coordinate and inverse at circular orbits. The period is \(C^{1,\beta}\) and even in signed radius.
- **Corollaries 7–8** give a quantitative lower bound on the stronger norm along a tail and allow equality at \(\beta_{\rm c}\) with the additional uniform velocity-gradient modulus \(C_0 h^{\beta_{\rm c}}\log(e/h)^{-100}\).
- **Proposition 9** treats the first driven response of a freely transported mean-zero profile with arbitrary radial \(L^2\) input. The retarded mass estimate tends to zero for a Dini gradient modulus. The terminal current estimate needs only a common continuous modulus.
- The nonlinear problem at the plain critical Hölder exponent, below it and in general Dini or bare \(C^1\) classes remains unresolved here. The chirp on page 23 tests the loss in an interpolation step.

## Connected stars

Fix \(f_0=c_0(E_c-E_0)_+^k\), \(1<k<7/2\). Theorem 10 identifies physical \(L^p\) radial modes and occupied \(L^2(dx\,dv/F_0)\) modes at \(k=3/2,2\), including band edges. The occupied-to-physical direction holds throughout this range.

For $k>2$ in our range, every physical radial mode of nonzero frequency is an occupied mode at the same frequency.

The converse at these higher indices follows from the integrability of \(x^{k-3}\). For \(1<k<2\) other than \(3/2\) the paper claims only the occupied-to-physical implication.

| Theorem 11 setting | Additional assumptions for stationarity |
|---|---|
| Small fixed difference in \(C^{1,\beta}\), \(\beta>1/2\), \(k-1\le\beta\) | None. The fixed energy surface is pinned. This includes both benchmark indices in \(C^{1,1}\). |
| Same norm, \(k-1>\beta\) | Empty nonzero radial mode set \(\Lambda\) and instantaneous center control \(\lvert\partial_r\rho_S\rvert\lesssim\varepsilon r\). The center bound follows from the norm for \(\beta=1\). |
| Small \(C^{1,1}\) energy deformation \(f=\varphi(E_0+\chi)\) with a genuinely movable cutoff | Empty \(\Lambda\). The density estimate follows from velocity convexity. |

**Proposition 12** uses the oscillatory and center estimates of the cross-model audited Release #30, with new multiplication estimates at the moving edge. **Lemma 13** gives a uniform causal inverse and its reflected counterpart under mode absence. **Corollary 14** gives escape on every tail, including the \(A^{-\theta/2}\) lower bound with a tail amplitude. **Proposition 15** records the center cusp obstruction and nonstationary harmonic-core examples with static force in the stated sub-Lipschitz classes.

The separate occupied-mode exclusion at \(k=3/2,2\) in [RE, Theorem 1.1] is computer-assisted. Theorem 10 identifies precisely the premise it would supply. This package uses no computed exclusion. Its moving-cutoff conclusion remains conditional at those indices.

## Local verification

The 23-page PDF rebuilds byte for byte with zero final-pass warnings or bad boxes on the recorded toolchain. All 15 numbered statements remain unchanged, as do all 33 equation numbers. Only (7.3) changes among the numbered formulas. The [123 exact checks](verify/analytic.log) run serially. The four historical numerical diagnostics remain in v1 and were not run for v2.
