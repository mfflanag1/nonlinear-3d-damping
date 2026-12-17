# Release record and audit intake · 13 December 2026

[Public prerelease](https://github.com/mfflanag1/nonlinear-3d-damping/releases/tag/stellar-twist-v0.1.0-rc.1) · [Local review tree](../stellar_twist/README.md) · [Prior audit](../../../independent_audit_catchup_20261213/REVIEW.md)

Only the standalone manuscript, reader guide, diagnostics and reproduction files were authorized for this tag. The release is public. The reviewer record, old drafts, nonlinear chain and this local ledger are outside the release tree. The research handoff prohibits registry writes. No manuscript submission is inferred.

## Integrity

* Tag stellar-twist-v0.1.0-rc.1 points to root commit 5b17d7e5c88d4e500bc160ea09ca4b2230b21686. Its tree is independent of the prior release. The main branch remained at 18a647b2c50bbf9ddc3ddb93542363c7817189ea. The XVII audit tag still resolves locally to 8a08350edbb137d532c1f3ef08351d71f1d4c939.
* The 15-page standalone PDF, TeX, ZIP and attached checksum manifest were downloaded from public URLs and compared byte for byte with the release inputs. The GitHub-generated source ZIP contained the same internal manifest and 28 files. The custom ZIP was independently unpacked and all 27 checksums, ten test logs and rebuilt PDF text passed. The clean build used three passes with shell execution disabled. See [build output](reproduction.log) and [download hashes](ASSETS.sha256).
* The supplied audit hash 5c1f3b96963d154d6800e52118b8f76d63550f589c18ed14d99940b98ed60410 matches. The audit file list verified, and comparison of the pre/post pin logs found only timestamp differences. A fresh check against the ten original digests passed. The independent review covers the previous draft only.

## Disposition

- O1. Standalone Section 8 gives an explicit density exponent, cutoff powers, boundary comparison and closed-half-plane Cauchy estimate. The new quantitative modulus needs specialist review. The streaming correction is outside the paper and still needs the fixed-degree interior estimate written out before using a downstream nonlinear claim.
- O2. Unresolved for the nonlinear manuscripts. XXII lines 463–479 apply XIX and XX with exact action transmission on strips and local future visits. Do not transfer XX's two-end assumptions implicitly. Restate and check XX Theorems 1 and 3 with the transmission hypothesis, including the shell estimate and its uniformity for shrinking positive momenta. This condition is absent from the standalone paper. No new claim under (V) is made.
- O3 and O4. The upstream amplitude comparison found no contradiction, but the complete proofs were not audited. The new paper states per-star constants explicitly.
- O5. The clarified IX diff lines 102–105 and clarified main.tex line 1394 tighten the auxiliary exponent condition from \(2m\ge2\) to \(2m\ge4\), still strictly above the cost exponent. Record this change on any reissue. The cited IX costs themselves remain outside this check.
- O6 and O7. Revised XVII lines 2100–2131 and the XXII differentiated coefficient estimate remain outside this package. In the latter, the logarithmic factor is consistent with the phase integral of \(j^{-2}\) against \(j\,dj\) on \(j\ge y\). This observation does not verify the remaining bounds in that lemma.

## Next gate

Seek a human specialist read of the four results, particularly Section 8 equations (29)–(31). Preserve the tag. Corrections should be versioned separately. For a subsequent XVI–XVII paper, finish the unchecked tail of the two-visits theorem first. The single-star forward problem remains open.

