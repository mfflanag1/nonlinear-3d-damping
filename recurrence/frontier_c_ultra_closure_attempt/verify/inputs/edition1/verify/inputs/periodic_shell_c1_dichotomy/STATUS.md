# Periodic exterior shells at C¹

18 December 2026 · Research draft · **The full dichotomy is open** · Independent proof review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Reentry guide](HANDOFF.md) · [Author audit](verify/AUDIT.md) · [Reproduction](verify/reproduce.sh) · [Checksums](PACKAGE.sha256)

## Decision and scope

I did not obtain an exact nonlinear nonstationary periodic \(C^1\) shell, a proof of general \(C^1\) rigidity or a sharp modulus threshold for the exact nonlinear problem. The paper separates several rigorous partial results. They concern spherical shells with a uniform support gap outside a stationary star of positive mass, in one compact position and velocity box. Period-dependent constants refer to a fixed \(T\). No assertion is made for connected whole stars or dilution limits.

The earlier inequality controls a Dini **size**. It does not exclude each sequence of smooth shells converging to zero only in \(C^1\). The higher norms could grow. The distinction also matters between a fixed bound \(C/\log(e/s)\) and the smaller bound \(C\varepsilon/\log(e/s)\).

## Results for exact solutions

| Statement | Content |
|---|---|
| Theorem 1 and Corollary 3 | The oscillatory field satisfies a compact self-adjoint approximate eigenvalue equation with relative error \(O_T(\varepsilon)\). Its only potentially large term is a signed transform of the energy derivative of the double average in time and radial angle. The one-sided criterion covers some genuinely non-Dini gradients and places no modulus assumption on the moving remainder. |
| Theorem 9 | Even without periodicity, symmetry of each radial momentum profile about its own possibly moving mean implies stationarity. This excludes a single moving quadratic energy well at each radius and angular momentum. Time reversibility alone does not imply that symmetry. |
| Theorem 11 | For nonstationary periodic shells, the temporal variation of the distribution measured at even the quietest phase of each mean orbit must be at least \(e^{c_T/\varepsilon}\) times the time-space field norm in the specified weighted norms. A fixed critical point at \(p=0\) rules out such motion. |
| Proposition 12 | If a sequence attained \(a_F\ge e^{-B_0/\varepsilon}\), normalized fields would have a nonzero finite-harmonic limit along a subsequence. A fixed rational resonance must have positive signed slope differences of order \(\varepsilon\) on a set of logarithmic measure at least \(c/\varepsilon\). The harmonic restriction concerns the limit. |
| Proposition 13 | A nonzero \(C^1\) radial phase gradient forces open regions of the return map with a periodic iterate or families of regular invariant circles. Changing weights while keeping the dense plateaux of the Lipschitz construction cannot work. |

## What exists on the other side

**Theorem 2(a)** constructs genuine equilibria with an exact linear oscillation. In the cusp version its linearized distribution is continuous with a continuous derivative along static characteristics. There is also a smooth version.

**Theorem 2(b)** constructs nonnegative periodic profiles using their own exact Poisson fields. For every prescribed integer \(k\ge2\) the Vlasov residual is \(O_k(a_F^k)\). The profiles have \(C^1\) size \(\varepsilon\to0\), a genuinely non-Dini velocity derivative with a common inverse logarithmic modulus, and
\[
 e^{-C/\varepsilon}\le a_F\le e^{-c/\varepsilon}.
\]
The two-sided law belongs to these approximate profiles. There is no lower bound here for an exact periodic nonlinear branch. The smooth variant also has these amplitude bounds.

**Theorem 2(c)** gives actual classical solutions returning close to these profiles on intervals \(|t|\le b\log(1/a_F)\) for any fixed \(b\), with force and distribution errors \(O_{b,k}(a_F^k)\) and small shell \(C^1\) norm. The launch can change with \(b,k\) and the amplitude. Periodicity of a single exact solution does not follow.

**Theorem 2(d)** allows small \(C^{1,\mu}\) size for any given continuous concave non-Dini modulus. In the fixed-order variant, the normalized inverse logarithmic modulus \(C_k\varepsilon/\log(e/s)\) gives \(\log\log(1/a_F)\asymp_k1/\varepsilon\) for the approximate profiles.

## Why this stops

Each finite inversion avoids all additional resonances through the chosen temporal degree by narrowing an active energy interval. At any fixed positive width it contains rational frequency ratios of arbitrarily high order. The actual higher-order sources would have to obey an infinite set of compatibility conditions. The profile construction proves no such cancellation. Failure on an arbitrary forcing does not prove failure on the self-consistent forcing.

All mathematics is analytic. No numerical proof inputs, external review, network access or registry actions were used. The local milestone is an unfiled proposal. The replay checks nine serial diagnostics, 23 negative controls and a byte-identical 21-page PDF with zero final warnings. Those checks do not verify the proofs.
