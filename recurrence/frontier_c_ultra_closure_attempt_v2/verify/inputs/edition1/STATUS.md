# Screened dipoles outside a compact star

20 December 2026 · Analytic research draft · **Frontier C and Rung 7 remain OPEN**

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Triage and proof guide](HANDOFF.md) · [Internal review](verify/AUDIT.md) · [Replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256)

## Decision

Kepler averaging permits exact cancellation of the interior field of a nonspherical cloud. A changing dipole in the first two angular degrees of the **phase law** cannot persist on the slow clock in the class below. Higher angular degrees can be generated even though the first derivative of a measured interior tide is zero. Neither a general exclusion of nonrigid shells nor force relaxation on an open set follows.

## Contract.md line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## What was proved in the draft

* **Theorem 1** starts with isolated solutions or profiles in a fixed box on \(0\le t\le S/\delta\) with \(\sup_t\|f_\delta-f_*\|_{L^2_{x,v}}\le L\delta\). Profiles must have physical transport error \(o(\delta^2)\) in integrated absolute value using slow time \(\tau=\delta t\). If the weak scaled variation in the original phase vacuum has only degrees zero and one under joint rotations, its force converges strongly in slow-time and spatial \(L^2\) to a stationary radial field. This is the force of matter selected by \(E_*>e_c\), divided by \(\delta\). The stellar force may still vary. The theorem permits a first-order crossing population. The alternative hypothesis on the non-Kepler vacuum only requires spherical spatial density in its limit.
* **Corollary 2** detects a necessary contribution from higher angular degrees by finitely many weak phase tests at any fixed positive distance from the stationary radial fields in that norm. The proof gives no effective count.
* **Theorem 3** builds two separately screened pairs of clouds with their exact Poisson fields, a positive bridge, and repeated fitted gaps of order \(\delta\). Their integrated transport error is of exact order \(\delta^2\) over one slow period. No family in the stated box and size bound with the same weak vacuum variation can reduce that error to little-oh of \(\delta^2\).
* For the **true flow from those launches**, if the same size and box bounds hold through \(S/\delta\), the shell quadrupole measured with a truncated \(r^{-2}\) weight has a nonzero first derivative in the slow limit. With \(r^{-3}\) the first derivative vanishes. Formula (1.4) takes the small-amplitude limit at each fixed window before shrinking the window. It implies one fitted gap at least \(cs\delta\) between launch and a time in \([s/\delta,2s/\delta]\) for each sufficiently small fixed \(s\) and then sufficiently small \(\delta\) along that sequence.

## Seven clauses on the same data

| Clause | Periodic profiles (5.2) | True solutions launched from (5.2) |
|---|---|---|
| 1. Classical isolated gravity | Fail transport despite exact Poisson fields | Classical Vlasov–Poisson, no imposed source |
| 2. Fixed pure isotropic star | Any fixed \(1<k<7/2\) | Same star |
| 3. Mass, center and momentum | Matched mass, zero center, momentum and spin | Same by conservation |
| 4. Phase \(C^1\) launch smallness | Yes, including the moving cutoff | Same launch |
| 5. Connected positivity | Yes, exactly \(E_*<E_b\) | Yes at launch and preserved by transport |
| 6. One compact phase box for every future time and amplitude | Yes for the profiles | **Open**. Even the conditional finite-time signal uses a box assumption |
| 7. Two infinite late sequences on each orbit with positive absolute spatial \(L^2\) force gap after independent rigid fits | Repeated separated windows, but the profiles are not orbits | **Open**. The conditional signal uses a bounded interval at each fixed amplitude |

There is no C-POS open-set conclusion. In particular strong convergence **as the amplitude decreases** on fixed slow intervals does not prove convergence as time tends to infinity at any fixed amplitude.

## Verification

Run `sh verify/reproduce.sh --with-inputs` inside this directory. The input snapshots travel with the package. The replay checks the closed inventory, both diagnostics and their altered controls, and two fresh three-pass builds against each other and the archived PDF. The mathematics uses no numerical input. The [receipt](milestone.json) remains local, pending and unfiled.
