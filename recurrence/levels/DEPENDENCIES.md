# Proof inputs and provenance

The [paper](paper/main.tex) starts from the equations and fixed isotropic compact polytrope. Standard tools used include ordinary differential equations, the spectral theorem, Fredholm theory for compact operators, Plancherel, the one-dimensional Hardy inequality, weak compactness, Sobolev estimates, the Riemann–Lebesgue lemma and elementary facts on analytic functions. All specialized stellar estimates used as premises are developed in the paper. The primary literature linked in its bibliography supplies context. No result here requires a computer-assisted sign test, a global nondegenerate frequency map, a numerical degree threshold or a prior assertion of damping.

The following immutable local sources were consulted. The turn estimates and high-frequency argument in §3 adapt the high-frequency portion of the first draft below. This packet includes proofs so a review can proceed without those sources.

| Companion source relative to project root | SHA-256 |
|---|---|
| recurrence/traces/paper/main.tex | a12e0769298a5263e704a204d4a2491aa9ad63bb6511b6100d199a235647e31f |
| recurrence/winding/paper/main.tex | c1bf27e9c36eee95fa4b0fb7d5a66f2206360ca048bcafd43aee8c092ce0079a |
| windows/paper/main.tex | 829d5ef96b7a43edd58a26d24498ea52083b9f7783e028790103257a3a969742 |

Local copies of six Python files from recurrence/traces/verify are included unchanged for reproducibility. They are stars.py, actions.py, slope.py, logform.py, hist.py and curvature.py. The first two are numerical helpers. The other four are previous diagnostics rerun in this packet. The new diagnostics use no sibling import. The [internal manifest](verify/SHA256SUMS) binds all of these copies, the nine new diagnostics, the logs and the reproduction script. No external service, model or data download is used by the runner.

The root manifest binds the manuscript, status, handoff and routes as well as the verification manifest. The archive has a separate digest. The milestone receipt is local and excluded from the archive to avoid personal paths and self-referential hashes.
