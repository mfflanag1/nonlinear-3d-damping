# What the proofs use

[Paper](paper/main.pdf) · [Status](STATUS.md) · [Proof guide](HANDOFF.md) · [Checks](verify/AUDIT.md)

The new manuscript is a local research draft. The two earlier manuscripts are included for comparison, not as independent verification of the present proofs. The chart, summed endpoint comparison, shell argument, impulse estimates, pulse construction and repeated-index bound are proved within the new manuscript. No spectral exclusion, quantitative apsidal-angle assumption, certificate or estimated numerical margin is required.

| Claim | Inputs |
|---|---|
| Theorems 1–2 | Lemmas 3–4, Proposition 5 and Lemma 6. The proof of the comparison refines [Five separated observations](inputs/observations.tex), Appendix A. It sums both ends of the angular series before summing time scales. The shell calculation adapts [What a stellar energy record requires](inputs/balance.tex), Lemma 2 and Theorem 10, to the signed difference with a material source and possibly jumps. Both arguments are given here. Equation (23) changes the spatial scale without changing the time divisor. |
| Theorem 7 | Exact evolution from compact initial data on a short fixed interval, proved by the local iteration in §6. Lemmas 8–10, the rational phase count, the invariant form, the Jensen lower bound and Appendix A. Theorem 1 only enters the exclusion of another uninterrupted source in part 2. The section uses the observable of the earlier manuscript. Its construction does not need the earlier implication from a crossing. |
| End of §7, earlier crossing variant | The paragraph headed “Constants for the earlier crossing criterion” is conditional on (54) of [Five separated observations](inputs/observations.pdf) at the last dyadic scale. The earlier (54) depends on its own hypotheses and inputs. This paragraph is independent of the rest of the new proofs. |
| Theorem 11 | The upper estimates in Lemma 9 on a longer fixed interval, justified by the annulus argument in §8. The signed velocity weight has a different Fourier multiplier from Lemma 8. Theorem 11 uses no long-time small perturbation theorem. Transfer to positive tracer mass is by continuous dependence on a finite schedule with no uniform threshold. |
| Corollary 12 | Minimum of finitely many traces pulled back by the common flow, smooth approximation from below, and the sum of (40). |

The input sources and PDFs are unchanged. The numerical modules `verify/star.py` and `verify/orbits.py` are unchanged copies from the observations packet.

## Earlier audits read at close

Both reports are dated 15 December 2026 locally and signed by Claude Opus 5.5 (Claude Code). The paths below are relative to the surrounding recurrence directory in the original workspace. The reports are outside this packet. The review hashes, their recorded start and end checks, and the original archive hashes were checked locally.

* `independent_audit_passage_balance_20261215/REVIEW.md`, SHA-256 `9247574d45dc67b93a4d690eb97c3fe7032a69cfce84e907a2ec6f8fd8535dcb`, covered `passage_balance/passage-balance-review.zip`, SHA-256 `fee876e6bc59b9b2e28dcd147a9c6191487bed77a363c39c83161bc18ab0c926`. The reviewer sustained the finite-interval bound, the actual short-block examples and the shorter separation test. The maximal-path input for the longer separation and the common-phase input were left conditional.
* `independent_audit_return_correlation_20261215/REVIEW.md`, SHA-256 `89975897a1c08e893c94d51473827b8df1ee9c24f255df6bd0fa6d04301c5437`, covered `return_correlation/return-correlation-review.zip`, SHA-256 `c2881f1bd409fc1d9fc649248800402d24d37efa446c364e3f3e4d9b7375fd83`. The reviewer found no repairable or major gap or false assertion in the direct chain to (53) or Theorems 9–10. The crossing implication remains conditional on the earlier signed readings and chart. Several steps were checked at sketch level, and parts outside that chain were unchecked. The numerical size of the original separation prompted the explicit recalculation in §7. No original paper or audit was revised here.

## Reproduction

From this package directory run `sh verify/reproduce.sh`. It uses a disposable directory under the adjacent `work/signed_cycles`, reads both manifests before and after, compares all eight numerical logs exactly and checks the text of three isolated PDF builds. It rejects TeX warnings, box diagnostics and missing characters. It uses the configured Miniforge Python 3.10.14, NumPy 2.2.6 and SciPy 1.15.3. The interpreter can be specified via `SIGNED_CYCLES_PYTHON`. Last digits, quadrature decisions and PDF text layout can depend on installed versions.

The script uses reduced priority, one worker and single-threaded numerical libraries. It also requires a POSIX shell, shasum, cmp, grep, mktemp, pdflatex with the packages listed in each source, and pdftotext. It has no publication, registry, network or repository operation.
