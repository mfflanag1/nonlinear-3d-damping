# Frontier C 13B · Longer beats and the field of a radial plateau

Analytic research draft, 19 December 2026. **Rung 7 remains OPEN.** Independent mathematical review is pending.

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Reentry](HANDOFF.md) · [Checks](verify/AUDIT.md)

## How long the same star beats

**Theorem 1** extends the exponent \(5\) of 11A to every fixed real \(5<m<7\) for \(1<k<7/2\). Fix \(m\), then a sufficiently small \(b>0\), and take \(\delta\downarrow0\). With dipole scale \(\delta\) and \(\varepsilon=\delta^b\), the train lasts

\[
 T_\delta=c_b\delta^{-1-mb}\log(1/\delta).
\]

One compact phase box works for the entire family through these times. The absolute spatial force gap after independent translations and rotations is at least \(c\delta^{1+b}\) between every peak and every trough. There are order \(\delta^{-mb}\log(1/\delta)\) cycles. Both limiting angular speeds are positive and distinct. For example \(m=6\) gains a factor of order \(\delta^{-b}\) at the same physical dipole scale.

The construction chooses a convergent family of active rectangles. Each launch uses one fixed pair for the whole motion. Proposition 2 places the linear speed ratio at \(R+\varepsilon^{(m-3)/2}\) with a fixed rational \(R\). Theorem 3 and Proposition 6 control the opposite longitude signs using angular smoothing on both sides of a graph equation. The lift keeps the whole polynomial profile when estimating work on individual particles. The estimates lose their gain at \(m=7\). No bound uniform as \(m\uparrow7\) or infinite-time consequence is claimed.

## What happens at the resonances of 11A

**Theorem 7 and Corollary 8** separately test the actual stellar coupling on suitable fixed regular rectangles of the original quadratic-irrational construction. A bounded operator solves the axial homological equation for the blocks of 11A Proposition 6 at \(|p|\asymp\varepsilon^{-1}\). The high phase part on longitude magnitudes above two admits an arbitrarily accurate algebraic approximation in operator norm. The proof integrates an oscillatory form using the distribution of shear speeds and the Gram representation of the stellar response. It requires no pointwise division on the resonant set.

This resolves a range question for the given right side. The inverse on arbitrary operators still fails. Pointwise cancellation, the equation including the full commutator on those fixed rectangles and stability for arbitrary \(m\) remain unresolved.

## What Poisson matching forces

* **Theorem 9.** The outer trace agrees with \(-\alpha n\cdot A n/4\). For suitable small patches, the directional density has a nonzero central quadrupole at some phases. The outer potential has an \(r^2\log r\) term. A return requiring local \(C^3_x\) convergence of the normalized field through the center to this beat fails.
* **Lemma 10 and Theorem 11.** Subtracting the shared trace leaves an \(R^{-2}\) term, \(R=J/h\), with zero monopole after averaging and a new axisymmetric degree-two sector. For the specified overlap, the physical potential has a correction of order \(h^4\log(1/h)\) in field energy norm at quadrupole scale \(h^2\). We compute both \(r=h|X|\) and fixed-radius limits, with the direct and statically polarized Poisson maps. A regular density bounded in \(L^2\) at the correction scale cannot cancel the singular sector. Bounded-\(R\) convergence alone does not determine it.
* **Theorem 12 and Corollary 13.** The weaker energy matching is realized by classical phase data with exact Newton fields, mass, moments, positivity and fitted contrast. Each phase is prepared separately. A nonlinear trajectory connecting them remains open.

The local inputs 10B, 11A and the analytic geometry draft are provisional. No numerical or computer-assisted estimate enters any proof.

## Campaign contract

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Check | Outcome on the beat train |
| --- | --- |
| 1. Classical attractive 3D dynamics without point mass | Yes |
| 2. Fixed pure compact star | Yes for the full interval \(1<k<7/2\) |
| 3. Mass, center, momentum | Matched by angular means and inversion |
| 4. Phase \(C^1\) smallness | Yes at launch |
| 5. Connected positivity | Exact stellar positive set at launch and transported thereafter |
| 6. One box for the entire future | A common box only through \(T_\delta\) |
| 7. Two fitted late sequences on the same orbit | Absolute gap for finitely many cycles per launch |

No open set with convergence to an identified equilibrium is proved.

## Replay

Run `sh verify/reproduce.sh --with-inputs` in this directory. The replay checks the closed inventory, 14 read-only inputs, all diagnostic logs, the byte-identical PDF and the [unfiled local receipt](milestone.json). It performs no registry or publication action.
