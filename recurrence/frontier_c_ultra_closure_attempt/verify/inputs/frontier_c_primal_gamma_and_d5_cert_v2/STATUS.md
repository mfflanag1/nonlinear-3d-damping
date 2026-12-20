# Frontier C · The outgoing field and two signs · Revision 2

[Theorem 1](paper/main.pdf) · [TeX](paper/main.tex) · [Reentry](HANDOFF.md) · [Checks and repair index](verify/AUDIT.md) · [Rational caps](verify/caps.log)

**Research draft · 19 December 2026 · Independent review of v2 pending**

For every pure compact star of Release 42 in central units with \(1<k\le1+10^{-14}\), the calculation proves the unit-source field estimate required by 16B. The physical signs are unconditional relative to the stated stellar, mode, spectral and arc premises. The calculation uses neither an assumed field error nor the two unfinished dual tests of the earlier response manuscript.

| Quantity | Certified bound |
|---|---:|
| Real part of the outgoing form on the full unit sphere of complex \(X\) | at least 0.22 |
| Primal residual at the auxiliary rational field | below 0.05024, hence below 0.060 |
| Full energy distance from the auxiliary field to the 16B center | below 0.020 |
| Full energy distance from the true outgoing field to the 16B center | below 0.300 |
| Margin inside the local 0.350 disk | greater than 0.050 |
| Physical \(G\) | [0.1085302, 0.3378723] |
| Physical \(D_5\) | [−0.0008846904, −0.0000099602] |

Thus \(\Gamma(h)=\lambda G/N>0\) with \(N=2\lambda^2\), and \(D_5<0\). Retain all ten decimal places of the upper endpoint for \(D_5\). Rounding it to −0.000010 would move the bound inward.

The [Gemini report](../independent_audit_primal_gamma_d5_gemini_20261219/REVIEW_PRIMAL_GAMMA_D5.md) found zero fatal flaws and zero serious gaps in the **first primal certificate**. This revision addresses its eight local gaps, ten formal slips and seventeen editorial items. The repair index records the author checks. The report predates v2 and supplies no independent severity count for this revision.

[Focused internal review](verify/AUDIT.md#focused-review-of-the-revision) found **0 F / 0 SG / 0 LRG / 0 FS** in the revised proof and implementation. The full offline [replay](verify/AUDIT.md#author-replay-record) passed at 128 and 192 bits (609.1 and 939.0 seconds). The cap outputs matched byte for byte. All 19 mutants were rejected. Each of the two fresh three-pass builds matched the archived PDF with zero final warnings.

## Scope

**Rung 7 remains OPEN.** Under the dynamical hypotheses of 16B, the negative fifth-order correction increases initial loss in its ordered limit. Nonlinear radiation decay, the sign of the ninth-order term, late turnover and the asymptotic alternative below remain open.

The following paragraph is line 3 of the [campaign contract](../angle_time/notes/CONTRACT.md).

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## Reproduction

Run the following command from this directory.

```sh
sh verify/reproduce.sh --higher --with-inputs
```

The serial offline replay checks the [input inventory](verify/INPUTS.sha256), all support cells, the corrected transfer arithmetic, 19 negative controls, both native precisions, both three-pass PDF builds and [package integrity](PACKAGE.sha256). The [local receipt](milestone.json) is unfiled. No submission or registry action is authorized by this draft.
