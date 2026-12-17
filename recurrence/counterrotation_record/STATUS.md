# Release record · 13 December 2026

[Public prerelease](https://github.com/mfflanag1/nonlinear-3d-damping/releases/tag/counterrotation-v0.1.0-rc.1) · [Local review files](../counterrotation/README.md) · [Specialist guide](../counterrotation/REVIEW.md)

The annotated tag `counterrotation-v0.1.0-rc.1` has object ID `f59531ff8244383c7ec2066c79185a9f85377be6` and peels to the standalone root commit `3f63723b6415eac0290f04aecc8e4cfa6a3b17f2`. The branch main stayed at `18a647b2c50bbf9ddc3ddb93542363c7817189ea`. The earlier frequency-map release and audit tags are unchanged.

The review archive contains 46 files. The 45 checksums in its internal manifest passed after extraction. A clean run reproduced all 18 logs and the extracted text of both PDFs. Each edition compiled three times with shell escape disabled and a clean final log. The main and expanded editions have 30 and 43 pages. I checked the page layouts and inspected the opening, the passage statement and the revised work argument at larger scale. This is a packaging and proof-exposition pass. It does not certify all mathematical arguments.

The public downloads of both PDFs, the shared TeX, the review ZIP and the checksum attachment matched the release inputs byte for byte. The GitHub-generated ZIP also contained 46 files with the same 45 verified checksums. See [asset checksums](ASSETS.sha256) and [archive reproduction](reproduction.log).

## Evidence and limits

- Revised inputs are [XVI](../review_response/tumbling/paper/main.tex) at SHA-256 `83bbafd38b70baa38e74f9e143cc62b29023780e9cb1757d51fa579d38ea2b43` and [XVII](../review_response/passage/paper/main.tex) at `20d883711e83ef9dcf1e3263ef615d2fdaaa964bfa1febee7744c9fd6b06ce2d`. The baseline check passed for 29 historical manifests and both snapshots. No previous research files or audit logs are in the new public tag.
- The original [XVI–XVII review](../../independent_audit_forward_xvi_xvii_20261213/REVIEW.md) and [follow-up](../../independent_audit_catchup_20261213/REVIEW.md) match the supplied digests. The follow-up accepted the revised flow and cutoff estimates. Its coverage of the end of revised XVII was structural. The two reports concern earlier drafts.
- Correction to the follow-up report's count. The ten per-manifest totals in both its start and end logs sum to 204 entries, although the prose says 228. The fresh integrity check also gives 204, all passing. The manifest pins agree. This is a counting discrepancy. No source file or audit report was changed.
- In main Theorem 13 (expanded Theorem 20) I expanded the final reasoning about the time-parametrized auxiliary dynamics, Liouville periods on a common physical torus and the rank comparison across inactive components. It uses tangential convergence on fixed sets and invariant pullbacks. It does not assume an ambient derivative of the limiting homeomorphism. The new torus diagnostic initially exposed finite-mesh error in the chord integral. The shipped version verifies second-order convergence before extrapolating and rejects a symplectic translation with nonzero period change.
- The priority for independent review is the first-moment argument on pp. 27–29 and the constrained passage on pp. 15–22. The tests impose no numerical hypotheses. The later XXII transfer under local visits remains unchecked and is outside this paper. Neither edition proves recurrence with a fixed force gap on one trajectory or a general forward relaxation law.

This local receipt is outside the tagged review tree. No external model call, registry update or journal submission was made.
