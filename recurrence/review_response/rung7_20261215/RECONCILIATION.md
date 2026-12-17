# Virial paper after the requested Rung 7 audit

15 December 2026 · [Revised manuscript](paper/main.pdf) · [LaTeX](paper/main.tex) · [Three-hunk patch](virial.diff) · [Independent report](../../independent_audit_rung7_20261215/REVIEW.md) · [Reproduction](rebuild.log)

The report concerns the earlier virial, angle_time and return_map packet. The reviewer found no false theorem or major gap in the material examined. Depth varies substantially. The three changes here address the specific virial comments without changing any hypotheses or conclusions. The reviewer did not examine this revision or the new slow_band manuscript.

## Intake

The audited [archive](../../virial/RUNG7-review.zip) hashes to `59d6245132248c05c5604879e2f1ae8af299a53276dc1f79bdb4915742d4fb7b` at both audit pins and on local intake. Its 101 members compared byte for byte with the audit extraction. The report SHA-256 is `f4d4647cf97c5dcbadae5fbef5355268ba225b028b82e0d21cf4304eb36ddcd5`. The starting virial source SHA-256 is `4c62293082a18e4ce6f0cc6e0a83b56437899d59820d1ec392bb01e14d754fc4`. This directory is a separate response to the December 15 report. The original and previous review packets are unchanged.

| Item | Check and action |
|---|---|
| V-1, Theorem 15 | Poisson integration by parts has the positive factor 4π for the full vector inner product. For radial nonnegative sources their convolution is radial and nonnegative, so its Newton potential with positive kernel decreases with distance. Centering is exactly optimal. Used this proof in place of the expansion in small translations. The pair-to-template argument remains. |
| V-2, Corollary 14 | On each positive angular momentum slice the central Hamiltonian flow preserves the radial symplectic form. Finite trajectories avoid zero by the centrifugal barrier. The initial interior map and subsequent evolution are diffeomorphisms on that half plane, hence preserve simple connectivity of the level disks. Added the missing justification. |
| V-3, Theorem 15 | The bounds on the transported variable and phase error keep the normalized density integrals bounded on a fixed window. The coefficient tending to infinity in the failed estimate forces the squared current integral to vanish. Separated those two steps. |
| V-4, V-5 | Constants depend on the fixed stellar index. A force alternative with a shrinking tolerance across launches does not prove recurrence. No change to the statements. |

The patch applied on a disposable copy and the resulting source matched the revised one byte for byte. All ten virial checks reproduced their original logs. Two independent three-pass builds of the revised source had matching extracted PDF text. The revised paper is 24 pages and the strict build passed. Original package hashes and the campaign archive were rechecked. The patch can be applied with `patch -p1` from the virial directory of an isolated copy. The original PDF and old package manifest then describe the previous version, so use the manifest here for comparison.

## Limits

The virial force alternative relies on the static inverse. Its applications to the stated launches also use stability. The amplification theorem has a separate spectral hypothesis. Neither requires accepting the unchecked high-frequency claims from return_map. The report marks substantial parts of virial Proposition 10, angle_time Lemmas 13–14, return_map Theorem 10 and several other arguments as partial or unchecked. External spectral certificates were not rerun. No conclusion about convergence of a full initial neighborhood or an absolute late gap on one orbit follows. For the next research stage see [slow_band](../../slow_band/STATUS.md).
