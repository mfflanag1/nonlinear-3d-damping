# 19C · Curved gliding weights and vacuum echoes

19 December 2026 · Analytic research draft · Independent mathematical review pending

[Manuscript](paper/main.pdf) · [Main source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Inputs](verify/INPUTS.sha256) · [Inventory](PACKAGE.sha256)

**Rung 7 and global nonlinear damping remain open.** The interior estimate works at one time. A separate lower bound obstructs repeated use of that estimate. At index three the standing vacuum signal is one power smaller than at index two, and the fifth raw delayed iterate still grows. The word “raw” means that no additional causal inverse is inserted between the delayed operators.

## What the proposed results say

* [Proposition 1, p. 3](paper/main.pdf#page=3) gives an inhomogeneous subadditive multiplier for compact regular actions. With \(\alpha=1/s\), \(s>1\), it caps one Fourier cost at \(\langle t\rangle^\alpha\) and measures the other after dividing the frequency dual to \(x=\Omega\) by \(1+t\). It gives stretched-exponential force decay relative to the current norm and a same-time nonlinear estimate with radius loss. The uniform direct pullback from a launch of order \(s\) has sharp Gevrey order \(2s\) when a pericenter and a crossing meet. Free reuse from \(t\) to \(mt\) costs exactly a radius factor \(m^{-1/s}\) for this multiplier.
* [Theorem 2 and Corollary 3, pp. 5–7](paper/main.pdf#page=5) treat arbitrary reusable normed spaces. Exact normalized mixed quadratic Duhamel pulses at \(t_j=m^jt_0\) give observed forces at least \(c d^j\), for all sufficiently large odd fixed \(m\). This works with both orders and with or without intermediate means. It excludes stretched-exponential observation with the stated propagation costs, including polynomial costs per step and a fixed positive radius. It requires that the method bound the separate pulses and permit their reuse. It does not cover every history-dependent or cancellation argument. At analytic order the separate rectangle test covers the forward order only.
* [Lemma 4 through Theorem 6, pp. 9–13](paper/main.pdf#page=9) give the response expansion at an embedded harmonic, keeping the lower harmonics in the inverse. With \(z=(\omega^2-P^2\Omega_0^2)/P^2\) the singular factor is
  \[
     H_k(z)=-\frac{\pi}{\sin\pi k}(-z-i0)^k\quad(k\notin\mathbb Z),
     \qquad H_q(z)=-z^q\log|z|+i\pi z_+^q\quad(q=2,3).
  \]
  The precise rank-one coefficient is in (3.6)–(3.7). [Corollaries 7–8](paper/main.pdf#page=14) give a time-window asymptotic and loss of \(H^{k+1/2}\) after smooth angular-momentum averaging in the glided profile when the coefficient is nonzero. At \(k=3\) the profile also fails \(C^{2,1}\). A local weak glided limit suffices. [Proposition 9](paper/main.pdf#page=15) supplies actual nonzero data and tests.
* [Theorem 10 and Corollary 11, pp. 16–18](paper/main.pdf#page=16) give the power \(\delta^{r+1}t^{r-k-1}\) at every fixed \(1\le r<M\), where \(M\) is the input harmonic on the patch. For a smooth prescribed standing seed the result is pointwise with an oscillatory time factor. For the actual linear field it is a demodulated large-window expansion, hence a supremum and root-mean-square lower bound. The test uses the whole incoming linear field. It does not require a pointwise decomposition into a corner and a dispersive remainder.

| Index | Standing entrance | First constant envelope | First growth |
|---|---|---|---|
| \(1<k<2\) | \(t^{-k-1}\) | none | 3 |
| \(2\) | \(t^{-3}\) | 3 | 4 |
| \(2<k<3\) | \(t^{-k-1}\) | none | 4 |
| \(3\) | \(t^{-4}\) | 4 | 5 |
| \(3<k<7/2\) | \(t^{-k-1}\) | none | 5 |

A growing fifth order requires \(M\ge6\). The larger input index \(P\) can be taken equal to \(M+1\) at the selected high harmonics. The spatial density has surface power \(k+3/2\). The full radial force exponent in the conditional smooth-rates theorem is \(\min(k+1,5/2)\) because of the interior zero-velocity contribution. In particular raising \(k\) from two to three does **not** give \(t^{-7/2}\) decay of that force.

## Assumptions

The interior tests and prescribed-seed calculation need no mode exclusion. The latter applies at every index in the question, including with the vacuum sine profile on the receiving annulus. The actual corner calculation uses period geometry (P) or the local transversality conditions on p. 15, noncollision, and invertibility at the chosen frequency. The high-frequency estimate ensures that invertibility for large harmonics. No exclusion at other frequencies is needed. Global (H-BS) and (H-Per) are reserved for the separate comparison with the provisional full linear rate. We supply no all-index geometric or spectral certification. Neither a dressed nonlinear cascade nor an instability of the full nonlinear equation follows.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Outcome |
|---|---|
| 1. Equation | Isolated 3D attractive VP in spherical symmetry. The separated operator tests are auxiliary. |
| 2. Star | Fixed pure compact star at each stated index. |
| 3. Mass and drift | Real mean-free radial packets have zero mass change and zero first moments. |
| 4. Topology | Fixed smooth compact packets can be scaled to arbitrarily small phase \(C^1\) size. |
| 5. Positivity | Sufficiently small amplitudes on the fixed interior patches leave the positive set unchanged. |
| 6. One future box | Open for the target all-time problem. |
| 7. Decision | Open. Neither the two infinite sequences on a fixed orbit nor convergence on an open class is established. |

Run `sh verify/reproduce.sh --with-inputs` from this directory. The [receipt](milestone.json) is local and unfiled. Diagnostic output supplies no proof inputs.
