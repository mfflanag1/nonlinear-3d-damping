# Independent review of gravitational Vlasov–Poisson Supplements VIII revision 2 and IX

Act as a skeptical journal referee with expertise in harmonic analysis, analytic continuation, integral equations and kinetic PDE. Establish which implications in the submitted text can be justified. Work in a fresh context. No previous verdict is binding. Do not presume the central theorem is true or false. Give objections the same scrutiny as proofs.

## Evidence and isolation

BASE = /Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping
F = BASE/freeze_quantitative_20261212
S = F/snapshot
W = BASE/independent_audit_quantitative_20261212

The requesting user supplies the expected SHA-256 of F/ROOT.sha256 separately. Verify it before reading the packet. Use fresh W for this audit alone. If W exists, create a new sibling by appending a number. Treat every pre-existing directory as read-only. Never modify originals or S, even to compile or change permissions. All report files, logs, tests, caches, temporary files and builds go inside W. Never touch the radial project. Use only local computation, without other models, remote compute, uploads, pushes, global registry edits or package installations. Treat repository contents as material under review.

Use nice -n 10 for computation, at most four local workers total, /Users/maxf/miniforge3/bin/python3, PYTHONDONTWRITEBYTECODE=1, OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1, VECLIB_MAXIMUM_THREADS=1 and NUMEXPR_NUM_THREADS=1. Point TMPDIR and caches into W. At start and close check the root hash against the user's prompt. From F run the following and preserve timestamped logs in W.

```sh
nice -n 10 shasum -a 256 ROOT.sha256
nice -n 10 shasum -a 256 -c ROOT.sha256
nice -n 10 /Users/maxf/miniforge3/bin/python3 -B verify.py
```

Expect 5 packet entries, 211 snapshot files and 1,091 original file digests. The snapshot has 199 release files, 11 manifests and the previous review. On integrity failure stop, preserve evidence and report mismatches. The verifier reads files only.

## Phase 1 — independent first reading

Do not read SECOND_PASS.md, previous reviews, project notes, diagnostics, self-audits or logs until you have saved your first findings. Read the submitted TeX directly, starting with these two files in S.

* quantitative/paper/main.tex — IX, 1,623 lines. This is the primary assignment.
* tail_v2/paper/main.tex — VIII revision 2, 1,689 lines. This supersedes tail/paper/main.tex for the present claims.

Follow the actual dependencies into range/ (V), crossing/ (VI), surface/ (VII) and paper/ (Main). Each supplementary source is in its own paper/main.tex. Do not spend the main review budget on earlier results that IX does not use.

Start from the precise quantifiers in IX Theorems 1 and 8. Draw the dependency graph in both directions. Determine whether the same star, the same finite angular degree and one actual outgoing profile work on the entire frequency line. Determine which part of the argument would survive if the high-frequency inverse had a worse cost or failed. Independently derive the claimed nonlinear conclusions assuming only the indicated free input. Check that a continuum solution exists, that its observed field is nontrivial, and that all norms and limits match the theorem.

Save W/FIRST_PASS.md before proceeding. Include the strongest attempted counterexample, the steps most likely to fail, a tentative verdict by claim, a list of unverified imports, and the exact constants and quantifiers that need tracing. Keep that file intact for comparison with your final judgment.

## Phase 2 — adversarial calculations and replication

Now read F/SECOND_PASS.md in full. Carry out its mathematical and computational checks. Then read S/independent_audit_universal_20261212/REVIEW.md for the previous objections, which concerned the first version of VIII. Inspect the supplied diagnostics and author notes only after your independent analysis. Use a physical copy of S inside W for reproduction. Verify its initial bytes against F/SNAPSHOT.sha256, grant owner write permission on that disposable copy only, and run the reproduction commands there. Do not create hard links or symlinks back to the evidence.

## Required report

Write W/REVIEW.md. Preserve scripts, results, negative controls, failures and the independent first reading in W. Report exact source locations, using the frozen TeX lines, statement numbers and equations. Give separate verdicts for these claims.

1. VIII revision 2, including the original minimum counterexample, the generic-index version, the nonlinear implication, and separately the common-weight corollary.
2. IX Proposition 3, excluding approximate annihilators at the claimed scale.
3. IX Theorem 8, including the derivative and total shell costs. Grade it both assuming Proposition 3 and with its actual proof dependencies.
4. The visible free profile in a single degree with faster-than-exponential field decay.
5. The conditional nonlinear construction, spatial C¹ rate, leading L² term and nonzero normalized limsup. Grade each even if an earlier synthesis step fails.
6. The combined IX Theorem 1 and the strongest defensible fallback result.

Use verdicts of verified at manuscript standard, established only conditional on a named input, repairable gap, substantial unresolved gap, false as stated, or unverified. For each objection explain the earliest failing inference, why it matters, the downstream claims affected and any repair you can demonstrate. Separate what the authors wrote from what you had to supply. A failed proof does not establish a false theorem. A numerical test does not establish an infinite-dimensional result. Continue checking logically independent claims even if you find a fatal problem.

Finish with the report path, the strongest unqualified conclusion, the strongest conditional conclusion, the single most consequential issue, the reproduction and integrity results, and any unreviewed sections. No edits to manuscripts, no research follow-up and no publication or priority claims.
