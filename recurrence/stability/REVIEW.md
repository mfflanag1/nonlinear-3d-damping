# Forward recurrence campaign · 14 December 2026

[Sealed review ZIP](rung-7-complete.zip) · [Checksum](rung-7-complete.sha256) · [Replay](verify/full.log) · [Initial referee instructions](../field_review/AUDIT_PROMPT.md)

Archive SHA-256 `5b5623cc8ec2bef5c6d2a55cfa57cdfa7c92c92115ecbb313f40bee7969dcccd`

## Where to start

Read [Periodic gravitational fields](../periodic/paper/main.pdf), 13 pages, before any other result. Its argument for a fixed positive force gap along one orbit is self-contained. The particle distribution and force are smooth. No central point mass or external field is used. The common support bound along each orbit can depend on the datum. For each tolerance the same solution supplies infinitely many pairs of separated late shapes. Each of two nearby phases need not have a uniformly large separation. The proof quantifies the dependence on phase and the initial tolerance.

The [14-page constraints paper](../casimirs/paper/main.pdf) and [five-page orbital stability addendum](paper/main.pdf) address a different question. If the mass, energy, phase superlevel volumes above a given threshold and a finite list of power integrals are fixed, how much can the field move away from the reference star? The second paper gives an optimal all-time upper bound in terms of the threshold. The field endpoint uses a sequence of different initial data for separately specified times. The mass endpoint uses the periodic solutions. The constrained upper bounds can be assessed even if the periodic proof fails.

The [companion volume](../field_review/paper/companions.pdf) has seven other manuscripts. Read the first for a separate example with one common phase ball across all the data. This gains spatial localization at the expense of large phase values on a small region. Papers 2 and 4 give examples with no rotational symmetry of the density at any actual time and multiple independent frequencies.

**Unresolved stronger question.** None of the arguments gives one orbit with an absolute recurrent force gap for each tolerance while imposing both phase C¹ proximity and one compact phase bound across all tolerances and all future times. Generic damping, identification of positive classes and their rates remain separate questions. An upper bound uniform in time as a data parameter varies is not temporal decay.

## Reproduction record

The archive has 193 entries and was extracted into fresh scratch space. The entry point `sh review.sh` checked every input before and after replaying all ten papers, 38 diagnostic entries and the linked volume. All logs compared byte for byte. Every final LaTeX pass was warning-free and all extracted text matched. The 53-page volume includes a one-page introduction. All page streams, 332 internal links and eight outgoing link targets were checked. Some numerical programs share code. The replay establishes reproducibility on the author environment only.

**Separate supplement.** [Which leading force errors are possible?](LIMIT_SET.md) extends the stability estimate to the full set of possible normalized field limits. This proof was written after sealing the ten manuscripts. It is pinned beside this document, outside the ZIP. Review the signal from each positive eigenmode, the kernel tail and the construction along finite-dimensional truncations. It depends on the proofs in the two constraints papers and has not been independently audited.

## Independent review boundary

The user-directed right-hand session reviewed the earlier [central-force papers](../center_test/STATUS.md), archive SHA-256 `503b01641ca7394a70d880aeaa31156e68d64ccb8ca144dfcaced9e0af4980fe`. Its [report](../independent_audit_center_20261213/REVIEW.md) found no false named result or major gap in those papers, with limitations including the unchecked external Antonov statement. The [response and patches](../center_response/RECONCILIATION.md) supply the uniform escape lemma, corrected scope and source comparisons on separate copies. No prior review covers the current ten manuscripts, supplemental note or response patches.

The review archive is local. There was no release, remote push, submission, handoff-registry change or automatic follow-up review.
