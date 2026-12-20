# Frontier C 13A · Radiation loss and trapping

Analytic research draft, 19 December 2026. **The autonomous damping versus saturation question and Rung 7 remain OPEN.** Independent mathematical review is pending.

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Reentry](HANDOFF.md) · [Checks](verify/AUDIT.md)

## What changes on the actual orbit

The reference, canonical launch, normalization and small mode coordinate are those of 11B. Fix \(1<k\le 1+10^{-4}\). The analytic inputs of Releases 45 and 50 and 11B are provisional. The sign hypothesis is solvability of the outgoing equation with nonzero trace. With \(N=2\lambda^2\), \(\Gamma=\lambda G(h)/N\). No computer-assisted bound, numerical trace or simulated dynamics enters the proofs.

* **Theorem 1** extends the signed loss \(\Delta |z|^2=-2\Gamma\varepsilon^4 T+o(\varepsilon^4T)\) to every diverging \(T=o(\varepsilon^{-4/5})\), from 11B's \(o(\varepsilon^{-2/7})\). The corrected squared amplitude \(I\) has the same leading change. The comparison uses the Newton field of a dressed pole and relative energy on the exact rearrangement class.
* **Through \(T_*=c_*\varepsilon^{-1}\log(1/\varepsilon)\)**, the same theorem confines every particle, gives \(z=\varepsilon e^{-i\omega t}+O(\varepsilon^{5/4})\), \(I=\varepsilon^2+O(\varepsilon^{5/2})\) and a spatial force gap at least \(c\varepsilon\) between every peak and quarter period after independent rigid fits. This crosses the bounce time. The integrated square is still asymptotic to \(\varepsilon^2 t\). The longer estimate allows both continued FGR loss and saturation.
* **Propositions 7 and 8** give two-sided loss bounds and phase separation from the whole launch circle up to a small fixed multiple of \(\varepsilon^{-4/5}\) after a fixed threshold. They exclude a full-distribution period this short and any exact return with two nondegenerate fixed points in the same positive reduced section. Fine-grained flattening is impossible on this canonical orbit. Weak flattening remains possible.

## What the layer decides

Propositions 9 and 10 give the scaled transport for a specified field and a positive cumulative deficit with exact integral. Theorem 11 proves sublinear work over the whole resonant arc for bounded forcing with bounded total variation. A constant single carrier gives a weak trapped plateau and a finite limiting cost at each regular twisted label. These statements describe the imposed problem.

Lemma 12 and Theorem 13 calculate the first feedback and solve a local fundamental matching equation. Proposition 14 shows that keeping just that carrier misses a nonzero field at twice the carrier frequency. The nonlinear strip changes the integrated fundamental at order \(s^4\) and the second harmonic at order \(s^6\) in bounce time \(s=\varepsilon t\). The sign of the redressed work correction depends on the trace phase.

Theorem 16 and Corollary 17 concern the **actual** solution with an additional hypothesis on its moving Hamiltonian. A controlled finite sum or a smooth Diophantine train of temporal harmonics with the stated integrated remainder would prevent fixed fractional loss even through the damping interval. The normalized reciprocal error at \(t=c\varepsilon^{-2}\) would tend to \(2\Gamma c/(1+2\Gamma c)>0\). Neither temporal representation has been established from the sign. This leaves the self-consistent field and the signed work on the full damping scale unresolved.

## Campaign contract

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Check | Outcome on the canonical orbit |
| --- | --- |
| 1. Classical attractive 3D dynamics without point mass | Yes |
| 2. Fixed pure compact star | Yes in the stated index range |
| 3. Mass, center, momentum | Matched by canonical transport and symmetry |
| 4. Phase \(C^1\) smallness | Yes at launch |
| 5. Connected positivity | Preserved |
| 6. Common box for the entire future | Proved through \(T_*\) only under the sign hypothesis |
| 7. Two fitted late sequences on one orbit | Absolute gap for a finite train only |

No convergence to an identified equilibrium on an open set is proved.

## Replay

Run `sh verify/reproduce.sh --with-inputs` here. The offline replay checks 13 read-only input hashes, the closed package, diagnostic logs, all pages of the byte-identical PDF and the [unfiled local receipt](milestone.json). No registry or submission action is part of this package.
