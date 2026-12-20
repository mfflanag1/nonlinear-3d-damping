# Paper 4B v3 · Frequency windows and all-time rigidity

**19 December 2026 · All seven v2 requests addressed · Independent review of v3 pending · Rung 7 OPEN**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256)

## Result and limits

[Theorem 1](paper/main.pdf#page=1) proves stationarity of a classical, spherical gravitational Vlasov–Poisson shell confined to a fixed compact phase-space box at positive distance outside a stationary star of positive mass. It assumes smallness throughout a half-line or the line, in the physical \(C^1\) norm plus the seminorm of the full gradient with modulus \(\varpi(h)=[\log(\mathrm e+1/h)]^{-100000}\), including zero extension. This covers each \(0<\beta\le1\) with a sufficiently small uniform \(C^{1,\beta}\) bound. The threshold depends on the exponent and is qualitative. [Corollary 12](paper/main.pdf#page=28) gives an amplitude-dependent lower bound on the limiting superior of the norm.

**General Dini gradients, bare \(C^1\), rigidity in a connected stellar interior and Rung 7 remain OPEN.** No damping conclusion for general initial data follows here.

## Changes from v2 to v3

The [second independent report](../independent_audit_sub_beta3_v2_20261219/REVIEW_SUB_BETA3_V2.md) rated all 12 results in [v2](../alltime_rigidity_sub_beta3_v2/paper/main.tex) sound, with 0 F, 0 SG, 5 LRG, 0 FS and 2 ES. This table records the author's responses. An independent 0/0/0/0/0 verdict for v3 has yet to be established.

| Finding | Change in v3 | Location |
|---|---|---|
| LRG-1 | The backward inequality fixes the history and threshold cube, passes the frequency supremum inside its probability average and bounds each suffix by a positive matrix power before the square sum. | [Lemma 7, pp. 18–19](paper/main.pdf#page=18) |
| LRG-2 | Three separate increments bound the change of measure and prefactors, both phases, and the physical coefficient with the continuous input held fixed. | [Lemma 4, p. 7](paper/main.pdf#page=7) |
| LRG-3 | The unit-band Sobolev inequality and Plancherel give the \(\sqrt T\) factor in the far tail of (4.13). | [§4.3, p. 11](paper/main.pdf#page=11) |
| LRG-4 | Both half-circle directions, the enclosed pole and an explicit integrable majorant prove that both arc integrals vanish for each fixed width. | [§9.2, pp. 27–28](paper/main.pdf#page=27) |
| LRG-5 | Arzelà–Ascoli gives relative compactness. Lower semicontinuity of the full norm gives closedness for Schauder. | [Lemma 2, p. 4](paper/main.pdf#page=4) |
| ES-1 | Separate symbols identify the operators, measures, time indices, shifts, widths, derivative order and smoothing lengths. The marked index is \(\ell_*\). | [Notation guide](HANDOFF.md) |
| ES-2 | The inverse on continuous fields has norm at most two on each of \(\Re z>0\) and \(\Re z<0\). | [Lemma 4, p. 7](paper/main.pdf#page=7) |

## Reproduction

Run `sh verify/reproduce.sh --with-inputs` here. It checks 21 package hashes, 85 read-only inputs and all five diagnostic logs, then rebuilds the 29-page PDF byte for byte. The [build record](verify/build.log) gives the complete sequence of 12 result and 61 equation numbers. Replay compares it directly with v2 and checks Theorem 1 and Corollary 12 verbatim. Plain replay uses only this directory and the installed toolchain. No computation enters the proof. The [receipt](milestone.json) is local, pending and unfiled.
