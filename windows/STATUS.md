# Forward XII · Nonlinear force estimates on growing intervals

13 December 2026 · Proposed proofs · Author checks only · Independent mathematical review pending

[30-page paper](paper/main.pdf) · [TeX](paper/main.tex) · [Checks and limitations](verify/AUDIT.md) · [Review map](HANDOFF.md) · [Manifest](verify/SHA256SUMS)

**Rung 7 remains open for a fixed small perturbation of a single confined star.** This work treats the forward initial-value problem with no point mass. It gives estimates at small amplitude, criteria for the leading force to damp in time average, and a lower bound on the lifetime of oscillations. All time and amplitude limits matter.

## Full three-dimensional force

For the pure star take \(1<k<7/2\). Let \(\varepsilon^2\) bound the initial relative convex energy, with a fixed constant allowed, and let \(\Lambda=\log(2/\varepsilon)\). The data are nonnegative compact classical distributions with a common supremum bound. Use zero momentum and the local center from Lemma 4. Forces are compared in global spatial \(L^2\).

| Result | What it gives | Scope |
|---|---|---|
| Theorem 18, p. 22 | At any starting time the force is approximated by a centered linear evolution with error at most \(C(\varepsilon^{1+2/7}T+\varepsilon^{5/3}T^3)\) over the next \(T\ge1\) units of time. | All angular sectors. No assumed future phase bounds or spectral condition. At positive starting times the input is computed from the distribution at that time. |
| Theorem 20, p. 24 | On \(T\to\infty,\ T=o(\varepsilon^{-2/9})\), the normalized root mean square error tends to zero after removing the stationary linear response and the actual linear eigenmode signal. | Uniform in start time and admissible data. The mode signal can be approximated to any fixed relative accuracy by a finite set of eigenvectors. No assertion that there are finitely many modes. |
| Theorem 20, pure stars | On \(T\to\infty,\ \varepsilon T\to0\), uniform first-order mean-square relaxation to the frozen linear response is equivalent to absence of eigenvectors of the full centered generator on the space with invariant average removed. | The same criterion arises even allowing the best single template, translated and rotated separately at every time. Full spectral absence has **not** been verified at any star here. With a response re-evaluated at each observation time, the positive estimate allows any \(T\to\infty\). |
| Theorem 22, p. 27 | For \(f_{\rm in}=f_*+\varepsilon d\) on a fixed smooth interior direction with zero first position and velocity moments, the original-frame full force tracks its ordinary linearization with uniform error \(o(\varepsilon)\) through \(\varepsilon^{-\gamma_k}\Lambda^{-1/3}\), where \(\gamma_k=\min(3/7,(k+1)/(k+4))>2/5\). | No spectral assumption. This is a tracking estimate. The linear solution can itself oscillate. Conditional on the earlier [signed linear test](../paper/main.tex), the corresponding nonlinear test extends to \(2T\le\varepsilon^{-9/40}\). |
| Corollary 23, p. 29 | Every occupied trajectory changes its stellar energy by at most \(C\varepsilon T\Lambda^{3/4}\) through \(T\le c/(\varepsilon\Lambda^{3/4})\). All occupied particles remain in a common negative sublevel there. | Requires an initial fixed negative energy margin, no symmetry or spectral condition. This conclusion ends at an amplitude-dependent time. |

The 3D estimates use one-return differentiation for arbitrary data and two returns for the adjoint on smooth directions. After two radial periods the rotation has a bounded derivative even near a diameter. An independent estimate controls the force accumulated on a particle by measuring phase volume near that trajectory at two times. The analysis uses no apsidal twist sign or computer-assisted input for these results.

## Damping and oscillation

* **Theorem 15, p. 16.** Under the radial response condition (R), spherical initial data select a single nonnegative compact stationary classical comparison of the same mass. On every interval, including intervals beginning arbitrarily late, the root mean square force error is at most
\[
 C\varepsilon(T^{-1/2}+\varepsilon^{21/80}).
\]
The construction modifies the low angular momentum and exterior parts of the input before averaging. It need not preserve the full histogram of phase values. The weaker Theorem 2 also controls the monopole of general 3D data with a changing comparison.
* **Theorem 17, p. 20.** For spherical data the qualitative joint limit, uniform in starting time, is equivalent to absence of nonzero radial point spectrum after removing the stationary part. This equivalence requires no response hypothesis and no edge transversality test. It does not identify all indices satisfying the condition.
* **Theorem 16, p. 18.** With a radial gap mode, a relatively open dense set of smooth interior directions, including nonspherical directions, has root mean square force discrepancy at least \(c_1\varepsilon\) on **every** interval of length at least a fixed \(L\) in \([0,c/\varepsilon]\). The comparison may be any fixed field and it can undergo arbitrary rotations and translations. The interval ends at finite time for each datum.

For pure indices \(1<k\le11/10\) the gap application relies on the earlier computer-assisted polynomial trial theorem. At \(k=3/2\) the positive radial application uses a different earlier computer-assisted result and an energy-edge period test. Openness gives an unspecified surrounding index interval. For a class with a dilute weakly bound outer population the proposed [Forward XI](../rigidity/STATUS.md) supplies an analytic radial input without a spectral certificate. These upstream proofs remain separate dependencies.

## What remains

The normalized spherical bound has a remainder of order \(\varepsilon^{21/80}\) for fixed amplitude. Repeated restarts do not decrease it. A sparse sequence of returns can also escape a time-averaged bound. The full 3D comparison can change on inverse-amplitude time scales, as in [Forward II](../slow/STATUS.md). The earlier [delayed pulse examples](../pulses/STATUS.md) concern failure of specific rates even when the force converges. No proof here gives or disproves qualitative asymptotic force convergence at fixed small amplitude in the localized single-star problem.

