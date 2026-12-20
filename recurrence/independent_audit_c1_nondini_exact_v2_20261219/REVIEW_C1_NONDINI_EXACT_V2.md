# Independent hostile re-audit (v2): `c1_nondini_exact_shell_construction_v2`

- **Target:** `recurrence/c1_nondini_exact_shell_construction_v2/`, "The first additional resonance of an exterior Vlasov shell", research draft v2. This is the repair of `c1_nondini_exact_shell_construction/` made after `../independent_audit_c1_nondini_exact_20261218/REVIEW_C1_NONDINI_EXACT.md` (v1 verdict: F 0, SG 0, LRG 1, FS 0, ES 5).
- **Auditor:** Claude Opus 5.5 in Claude Code, acting as a strict, blind, hostile, targeted re-auditor.
- **Date:** 2026-12-19. The audit ran 17:00:48Z–19:28:27Z (full timeline in §10 and `logs/TIMELINE_UTC.txt`).
- **Write discipline:** every output is inside this directory. The target and all sibling directories were kept read-only and verified unchanged (§11). I ran no git commands and wrote no registry, handoff or memory entries.

## 0. Verdict

**SOUND WITHIN ITS STATED SCOPE. LRG-1 is RESOLVED. All five v1 editorial items are resolved or addressed. The replay passes in full, the PDF is byte-identical, and I found no overclaiming.**

| Code | Meaning | v1 review | This v2 review |
|---|---|---|---|
| **F** | fatal error | 0 | **0** |
| **SG** | substantial gap | 0 | **0** |
| **LRG** | local, repairable gap | 1 (LRG-1, Lemma 3) | **0** (LRG-1 resolved) |
| **FS** | formula slip | 0 | **0** |
| **ES** | editorial or scope slip | 5 (ES-1 … ES-5) | **3 new**: ES-V2-a, ES-V2-b, ES-V2-c. All five v1 items are closed; the residue of ES-1 is folded into ES-V2-b. |

The three new ES items are wording and notation slips introduced by the v2 edits. None affects a statement or a proof step.

## 1. Protocol as executed

1. **START pins** (`hashes/START_*`). These cover the target's 18 files and 3 directories:
   - SHA-256;
   - size, mtime, mode and inode;
   - ctime;
   - file and directory lists;
   - a stat manifest of all of `recurrence/` (41,496 entries, this audit dir excluded).

   They were taken before any content was read.
2. **Phase A (blind).** I opened only three files: v2 `paper/main.tex`, v1 `paper/main.tex` (for the diff) and the v1 review.
   - I computed and verified the full v1→v2 diff.
   - I read every changed passage in full and checked each step by hand.
   - I wrote ten fresh blind verification scripts with negative controls. All ran single-threaded (OMP, OPENBLAS, VECLIB, MKL and NUMEXPR thread counts = 1) with `python3 -B` and TMPDIR inside the audit dir.
   - Verdicts went into `blind/BLIND_VERDICTS.md`.
   - A clean serial re-run reproduced every output (11/11 identical once timing fields are ignored).
   - **Freeze at 19:14:44Z:** `blind/` was made read-only, and its 81 files were hashed into `hashes/BLIND_FREEZE_SHA256.txt`, whose own SHA-256 is `9a667080…c09bc84c`. `BLIND_VERDICTS.md` has SHA-256 `65a24aec…7099368`.
   - The target was re-hashed at the freeze, mid-audit: identical.
3. **Phase B (unblinded).**
   - I read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, every `verify/*` file, `PACKAGE.sha256` and `INPUTS.sha256`.
   - I copied the target and its 19 read-only inputs into `replay/recurrence/…`, preserving relative paths, and made all copied files read-only.
   - I ran `sh verify/reproduce.sh --with-inputs`, and the standalone mode as well, in that copy.
   - I then ran independent checks: re-implemented manifest checks, my own control harness, my own date-pinned build with logs kept, reference checks and tamper controls.
4. **END pins** were taken in the same formats as START and compared (§11).

## 2. LRG-1: Lemma 3 uniform \(C^j\) bounds. **RESOLVED**

**What v1 lacked.** v1 lines 183–189 sketched the higher-derivative bounds. v2 lines 201–298 give a complete proof, which I checked step by step (details in `blind/BLIND_VERDICTS.md` §2).

**(a) Set-up.**
- One rectangle \(\mathcal D=[-p_*,p_*]\times\Lambda\) serves every radius and every \(Y\) in the \(C^{1,1}\) ball.
- This gives \(N_Y=\int_{\mathcal D}LB_w(s(r,p,L),L)\) and \(\Phi(Y)=8\pi^2\kappa r^{-2}\int_{r_-}^rN_Y\).

**(b) Contraction.**
- \(\|\Phi(Y)\|_{C^2}\le C\kappa\), and \(\Phi\) is \(C\kappa\)-Lipschitz in sup norm.
- The ball is compact in \(C^1\) and complete in the sup metric, so the fixed-point theorem applies.

**(c) Uniform radial induction.** For \(j\ge3\):
- \(s\in C^{j-1}\) uniformly, \(s_L\le-c\) on all of \(\mathcal D\), and \(\mathfrak a=s_r/s_L\in C^{j-2}\).
- Chain rule: \(\partial_r[W^{[l]}(s,L)]=\mathfrak a(\partial_L^{\rm tot}W^{[l]}-W^{[l+1]})\).
- Integration by parts in \(L\) gives \(C_{q+1,l}=\partial_rC_{q,l}-\partial_L(\mathfrak aC_{q,l})-\mathfrak aC_{q,l-1}\).
- There is no boundary term, because of the \(L\)-smooth zero extension.
- Only \(j-2\) transfers are needed, and \(W\) enters only through \(W^{[l]}\) with \(l\le j-2\).
- No derivative ever falls on the first slot of \(W\), so the bounds are uniform in \(w\).

**(d) Rigor paragraph.**
- Mollify in the first slot at fixed \(L\) and \(w\). The derivatives converge uniformly.
- The rectangle is fixed, so there is no moving boundary.

**(e) Closing.**
- One radial integration gives \(\|Y\|_{C^j}\le C_j\kappa\).
- Continuity holds in \(C^j\).
- The expansion \(y-1=s(3+O(\kappa+s))\) follows.

**Blind numerical confirmation.** All four scripts include negative controls:

| Script | What it tests | Result |
|---|---|---|
| v02 | Chain rule, recurrence and integration by parts, exact in sympy | 22/22 |
| v02e | \(N^{(1..5)}\), direct vs transferred, at 30 digits | relative difference 0 |
| v03 | Non-Lipschitz \(W\), against finite differences | relative error ≤ 1.6e−10 |
| v04 | Full fixed point with the paper's actual cusp law, \(K=3\), \(w=10^{-2}\) to \(10^{-6}\) | 51/51 |

v04 in more detail:
- The transferred \(N^{(2..4)}\) agree with Richardson finite differences to about 2e−13, 1e−12 and 9e−11.
- \(\|Y^{(j)}\|_\infty/\kappa\) for \(j=0..5\) varies by less than a factor 1.5 across \(w\). At \(w=10^{-6}\) it is 4.5, 32, 689, 3.8e4, 4.7e6 and 1.1e9.

Controls rejected:
- Weights not vanishing at \(\partial\Lambda\), or vanishing only to finite order, break the boundary-free formula.
- A sign-flipped recurrence is rejected.
- The naive \(\int|\partial_s^2b_w|\) blows up at the lower cutoff and at the cusp as \(w\) decreases.

**Unblinded comparison.** The package's own new diagnostic, `verify/transfer.py`, is an exact rational test of the same recurrence. It uses a polynomial model with a moving corner, \(W=z^8(1-z)^8(x-1/3)_+\) and \(\mathfrak a=-2(1-z)/u\), with four mutations: slot, product, sign and endpoint.
- I read it in full. It applies the recurrence correctly, and its direct and transferred computations are independent.
- It does not test the actual cusp law or uniformity in \(w\). The package says so: "Uniform estimates for the actual cusp are analytic." My v04 supplies that numerical evidence independently.

## 3. The v1 editorial items

| v1 item | Change in v2 | Verdict |
|---|---|---|
| ES-1 notation overloading | "Notation by argument" table, lines 79–97 (booktabs, page 2) | **Addressed.** One row is wrong for §10, and new overloads were introduced; see ES-V2-b. |
| ES-2 periodicity implicit | line 131 "\(T\)-periodic"; Prop. 2 "classical \(T\)-periodic shell, with \(T=2\pi\)" (line 138); Thm. 4(a), (b), (c) "\(2\pi\)-periodic" (lines 325–327) | **Resolved** |
| ES-3 Birkhoff cited only via [Ar, p. 2] | [He] Herman, Astérisque 103–104 (1983), Chapter I, with the Fathi appendix (line 1060). Cited at line 387 with the positive-twist inverse map named. Every cite has a bibitem and every bibitem is cited. | **Resolved** |
| ES-4 compressed proofs | 306 v2 lines in 17 hunks: §3.3, Lemma 5, Lemma 7, §5.1 (rem), Lemma 9, Prop. 10 | **Resolved.** Every expansion is mathematically correct (§4). |
| ES-5 `milestone.json` drops qualifiers | `summary` and `patch.work_done` now state: each fixed \(K\ge2\), sufficiently small \(w\), (7.8), (3.7), \(2\pi\)-periodic, (3.6), \(a_F\le w^{12}\). `scope_limits` keeps the box, period, \(K\)-dependent aperture and assumptions, and says the approximate profiles are not exact solutions. | **Resolved.** Verified in Phase B. The cited numbers resolve to `test`, `tuning` and `neighborhood`. |

## 4. ES-4 expansions: blind verdicts

All passages are correct. Each was checked by hand and cross-checked numerically with negative controls.

- **§3.3** (lines 334–421). Checked by v05 Parts A–D: Kepler chart identities, \(O(\kappa)\) flow derivative, Lipschitz graphs, area labelling, \(cH^2\le J_2-J_1\). The spike control was rejected.
  - Content: exit argument; \(H_0\) cylinder extension; flow derivative \(\mathcal D(\tau)\); Birkhoff for the positive-twist inverse; Lipschitz graphs; \(\operatorname{av}U=J\).
- **Lemma 5** (lines 422–469). \(\|u\|\lesssim\sqrt{a_F}\) with \(q=\lceil a_F^{-1/2}\rceil\).
  - v05 Part E: in the pendulum \(\mathrm{osc}/\sqrt a=2.0000\); in the non-integrable model it is \(\le1.714\).
  - The linear-bound and wrong-\(q\) controls were rejected.
- **Lemma 7** (lines 538–605). Pushforward \(P^{\rm den}\); \((y-1)/s=\int_0^1y_s(\sigma s,L)\,d\sigma\); graph products. Checked by v06 and v04.
- **§5.1 (rem)** (lines 609–684). \(\eta=a/w^2\), \(P\eta/(1-\eta)\), \(Paw^{K-3}\), \(Paw^{K-2}\), and the mass remainder \(C_K\kappa w^{K-1}P\). Checked by v06, exact in sympy; the mutated exponents were rejected.
- **Lemma 9** (lines 752–834). Checked by v07, which rejected the no-taper, non-monotone and unshifted-trace controls.
  - Content: \(\sigma=Cw^6\); \(\|d_JE\|\lesssim w^5D\); strip estimate; \(W/d_J\lesssim1/w\); \(\kappa\sqrt\sigma/w=\kappa w^2\); cube trace; rate \(w^3+w^2\ell_w\).
- **Proposition 10** (lines 844–898). Deletion width \(h=w^3\) inside \(w^4\ll h\ll w^2\). Checked by v07; the \(h=w^2\) and \(h=w^4\) controls were rejected.
  - The window needs \(a_F\le w^{8+}\). This is v1 OBS-1, still covered by the hypothesis \(a_F\le w^{12}\) that §11(2) states openly.

## 5. New findings (all editorial)

**ES-V2-a** (lines 255–256, Lemma 3). The text says "temporarily smooth \(W\) in its first variable, holding \(s\) fixed".
- Read literally, this contradicts itself, since \(s\) names the first argument elsewhere: line 573 has "at fixed \(s\)", and HANDOFF has "derivative at fixed \(s\)".
- The intended meaning is clear from `HANDOFF.md` ("Freeze the field while regularizing the first argument of \(W\)") and `verify/AUDIT.md` ("with the chart held fixed"): hold the map \(s(r,p,L)\) fixed, that is, freeze \(Y\).
- The rigor paragraph (lines 279–281) is correct.
- Suggested wording: "holding the field, hence the map \(s(r,p,L)\), fixed".

**ES-V2-b** (notation). The ES-1 table is incomplete or inaccurate:
- (i) The row "Sections 8–10: \(A,B\) denote inner turns, \(h=B-A\)" is wrong for §10. There \(B\lesssim\kappa r_wP\) is the field error of §§5–6 (line 1037), and \(h=w^3\) is Proposition 10's deletion width (line 1029).
- (ii) \(\mathcal D\) denotes both the Lemma 3 rectangle (lines 209–250) and the §3.3 flow-derivative matrix (lines 369–374). Both uses are new in v2 and neither is in the table.
- (iii) \(H=\|f\|_\infty\) (line 408) sits next to \(H_0\), \(H_j\) and \(H_K\).

**ES-V2-c** (line 1052, §11). The sentence "The separate fixed-launch question in Rung~7 remains open." is undefined project-internal jargon in the paper. The term is fine in STATUS, HANDOFF and the milestone, but in the paper it should be defined or removed.

## 6. Phase B: replay and independent verification

**Toolchain.** v2 has **no `verify/build.log`**, which the protocol mentions. `verify/AUDIT.md` records the reference toolchain as Python 3.15.0 and pdfTeX 1.40.29 (TeX Live 2026), and I matched it exactly:
- `/opt/homebrew/bin/python3.15` (3.15.0, arm64), through a one-file PATH shim in `phaseB/bin/`;
- `/Library/TeX/texbin/pdflatex`, pdfTeX 3.141592653-2.6-1.40.29.

Each step ran serially.

**Package replay, run 1: `sh verify/reproduce.sh --with-inputs`** (isolated copy, `phaseB/replay_with_inputs.log`; exit 0 in 3.9 s). It reported, in order:
- `PASS local hashes, complete inventory and evidence binding`
- `PASS 19 read-only context hashes`
- `Python 3.15.0`
- the 8 diagnostics: motion, levels, area, cascade, powers, orbits, modulus, transfer
- `PASS rejected` for each of the **39 controls**, each with its exact recorded reason
- three pdfTeX passes with a clean grep of `main.log`, `pass2.log` and `pass3.log`, and `cmp` of the PDF
- `PASS 24 pages, exact v1 numbering for 13 results and 42 equations`
- `PDF SHA256 4ac1899e…22873`
- `PASS byte-identical PDF, clean final log, eight diagnostics and 39 rejected controls`

**Run 2: standalone `sh verify/reproduce.sh`.** Also passes (exit 0, 39 controls rejected).

**Leftovers.** After each run, and again at the END pins:
- No `.replay.*` or `.work` directory remains.
- The 37-file replay tree is byte-identical to its pre-replay snapshot. The only stat change is the package root's mtime, from creating and removing the scratch directory.
- The script creates its scratch directory inside the package directory by design, which is why it was run only on a copy.

**Independent checks** (`phaseB/p03_independent_checks.txt`): **44/44 passed, including 8 negative controls.**

*A. Manifests and receipt (re-implemented).*
- PACKAGE lists 17 entries, sorted and complete: every file except itself. Each digest equals both the START pin of the real target and the copy.
- All 19 INPUTS digests equal the real sibling files, read-only, and the copies.
- INPUTS pins the v1 source `c8344692…` and the v1 PDF `51d179cf…ac34a` that the v1 review certified, plus the v1 review itself (`0679c3ac…`).
- Seven v1 diagnostics are byte-identical in v2 (area, cascade, levels, modulus, motion, orbits, powers). `integrity.py` changed and `transfer.py` is new.
- The `milestone.json` evidence (16 entries) equals PACKAGE minus the receipt itself. Review is pending, the receipt is unfiled, and all sources are bound.

*B. My own harness.*
- It parses all 8 diagnostics and the 39 `reject` lines from `reproduce.sh`.
- All pass, and every control fails with exactly the recorded `ValueError`, under **both Python 3.15.0 and Python 3.10.14**.
- Harness controls: a wrong expected reason, an unknown switch, and an accepted run are each correctly not counted.

*C. My own date-pinned 3-pass build* (`phaseB/build/`, logs kept, because the package's scratch logs are deleted by design).
- 0 final diagnostics under the `reproduce.sh` pattern, in `main.log`, `pass2` and `pass3`.
- 0 under my stricter blind v10 pattern. The same pattern does fire 195 times on the pass-1 log, which shows it is live.
- 24 pages. The PDF is **byte-identical** to the shipped `paper/main.pdf` (`4ac1899e…`).
- My blind *unpinned* builds from before the freeze are also byte-identical to the shipped v2 PDF and to v1's PDF `51d179cf…`. This holds because `main.tex` sets `\pdfinfoomitdate=1` and `\pdftrailerid{}`.
- The 13 results and 42 equations have the same names and numbers as my v1 build, and `integrity.py`'s frozen lists equal the true v1 numbering.

*D. References quoted by the package documents.*
- (3.3)=moments, (3.6)=neighborhood, (3.7)=tuning, (7.8)=test, (4.3)=mass, (6.5)=skew, (6.6)=coercive, (7.9)=finiteproblem, (10.2)=offdiag.
- Page claims, checked by text extraction of my build:

  | Item | Page |
  |---|---|
  | notation table | 2 |
  | Lemma 3 statement | 5 |
  | induction, "no boundary term", "no moving-boundary term" | 6 |
  | §3.3 | 8 |
  | Lemma 5 | 9 |
  | Lemma 7 | 12 |
  | §5.1 | 13 |
  | Lemma 9 | 16 |
  | Prop. 10 | 17 |
  | scope section and [He] | 24 |

  These match "Page 2", "Pages 5–6", "page 6", "§3.3 page 8", "Pages 8–9", "Pages 12–14" and "Pages 16–18".

*E. ES-5.* The qualifiers listed in §3 are present.

*F. Tamper controls* (throwaway copies inside the audit dir, removed afterwards; no leftovers). In each case the package replay fails for the right reason:

| Control | Tampering | Expected failure | Result |
|---|---|---|---|
| T1 | one PDF byte flipped | `digest mismatch paper/main.pdf` | ✓ |
| T2 | extra file added | `unexpected inventory … verify/extra.txt` | ✓ |
| T3 | one byte appended to an input | `digest mismatch ../c1_nondini_exact_shell_construction/STATUS.md` under `--with-inputs` | ✓ |
| T3b | same as T3, standalone mode | (none expected) | ✓ the standalone mode correctly ignores inputs |
| T4 | PDF byte flipped, with PACKAGE and receipt re-hashed to match | the manifests pass, but the final `cmp` fails (`differ: char 1001`) | ✓ |

**Overclaiming review: none found.** I checked every new v2 claim in STATUS, HANDOFF, AUDIT and the milestone against the paper and the replay:
- "addresses all six findings"
- "checks all 13 result labels and 42 equation labels"
- the page references
- "eight diagnostics, 39 deliberately altered cases and a byte-identical 24-page PDF with clean final TeX logs"
- "Lemma 3 closes the radial induction on a fixed \(p,L\) rectangle"
- "\(j-1\) derivatives of \(N_Y\) and just \(j-2\) transfers"
- the scope of `transfer.py` ("illustrate", "Uniform estimates for the actual cusp are analytic")
- "Agreement in the replay tests implementation details. It provides no certification of a mathematical theorem."
- "The independent input review concerns only v1"
- review "pending"
- "The unrestricted bare \(C^1\) question and Rung 7 remain open."

All are accurate and suitably qualified. The paper still says "No numerical estimates enter a proof.", and §11 keeps every v1 limitation, including that \(a_F\le w^{12}\) is assumed.

## 7. Blind versus unblinded

| Item | Blind verdict (frozen 19:14:44Z) | After unblinding | Change |
|---|---|---|---|
| LRG-1 | resolved | resolved; the package's account (STATUS, HANDOFF, AUDIT) matches mine | none |
| ES-1 | addressed, residue in ES-V2-b | same; STATUS claims only that the table "lists the local meanings" | none |
| ES-2, ES-3, ES-4 | resolved | resolved | none |
| ES-5 | deferred (not visible blind) | **resolved** | filled in |
| ES-V2-a | "self-contradictory; intended *at fixed \(L\)* … then compose with the unchanged \(s(r,p,L)\)" | HANDOFF and AUDIT show the intended reading, "freeze the field / chart held fixed" | **refined**: a literal-reading ambiguity, still ES, with the suggested wording updated |
| ES-V2-b, ES-V2-c | present | present; not mentioned in the package documents | none; these are blind-only findings |
| E1: a byte-identical PDF needs a pinned date | expected | **refuted, in the package's favour**: my unpinned blind builds were already byte-identical (v2 and v1) | corrected |
| E2: package numerics illustrate but do not prove | expected | confirmed (AUDIT and HANDOFF wording) | none |
| E3: ES-V2 items absent from package documents | expected | confirmed | none |
| E4: no `build.log`, so toolchain from AUDIT.md | expected | confirmed; matched exactly | none |
| Counts | F 0, SG 0, LRG 0, FS 0, ES 3 | F 0, SG 0, LRG 0, FS 0, ES 3 | none |

## 8. Observations (not findings)

- **OBS-1.** By design, `reproduce.sh` creates `.replay.*` inside the package directory (`integrity.py` requires it) and removes it on exit. Running it in place therefore briefly writes into the package. STATUS could say so. I ran it only on copies, as the v1 audit did.
- **OBS-2.** `transfer.py` is a fixture for the recurrence alone. It uses a Lipschitz corner, not the logarithmic cusp, and its \(w\)-uniformity claim is analytic only. The package states both points accurately.
- **OBS-3.** v1 OBS-1 still stands: Proposition 10's window needs \(a_F\le w^{8+}\), and the theorem assumes \(a_F\le w^{12}\), as §11(2) says. v1 OBS-4, that the shifted-zero trace is necessary, is re-confirmed by the v07 control.
- **OBS-4.** The macro `\cD` is defined but never used, in both v1 and v2. This is pre-existing and trivial.
- **OBS-5.** Other sessions were active in `recurrence/` during this audit.
  - 18 new top-level directories appeared between 17:48Z and 19:22Z, and three other `independent_audit_*` directories were modified.
  - The END sibling manifest shows **0 changes under the target**. Nothing is attributable to this audit, whose writes were confined to this directory.
  - The `.work` directories elsewhere under `recurrence/` belong to other audits or packages: two predate START, and one is inside a package created at 19:22Z.

## 9. Blind check inventory

| Script | Covers | Checks | Controls | Result |
|---|---|---|---|---|
| v01 | diff completeness and numbering | 9 | 5 | 14/14 |
| v10 | independent v1/v2 builds, labels, 0 warnings | 6 | 2 | 8/8 |
| v02 | Lemma 3 transfer, exact | 15 | 7 | 22/22 |
| v02e | Lemma 3 transfer, 30 digits | 8 | 3 | 11/11 |
| v03 | non-Lipschitz \(W\) vs finite differences | 10 | 2 | 12/12 |
| v04 | cusp-law fixed point, uniform \(C^5\) | 47 | 4 | 51/51 |
| v05 | §3.3, Lemma 5 | 16 | 3 | 19/19 |
| v06 | Lemma 7, (rem) | 19 | 4 | 23/23 |
| v07 | Lemma 9, Prop. 10 | 12 | 5 | 17/17 |
| v08 | ES text checks | 19 | 0 | 19/19 |
| **Total** | | **161** | **35** | **196/196** |

- Clean serial re-run: 11/11 outputs identical (v99).
- Phase B adds 44/44, including 8 controls.
- Development fixes made before the freeze are listed in `blind/BLIND_VERDICTS.md` §7. All were defects in my own checks; none is an issue in the paper.

## 10. UTC timeline

All times are 2026-12-19. Every event is in `logs/TIMELINE_UTC.txt`.

| UTC | Event |
|---|---|
| 17:00:48 | Phase 0: START SHA-256 and stat pins of the target (18 files) |
| 17:00:54 | **Phase A (blind) starts**; reading the v1 review |
| 17:01:11 | START ctime manifest and `recurrence/` sibling stat manifest (41,496 entries) |
| 17:01:16 – 17:19:02 | v1→v2 diff; full read of v2 `main.tex` (1062 lines) |
| 17:22:39 | v10: independent compile of v1 and v2 |
| 17:24:20 – 17:58:06 | v02 runs 1–3 (runs 1 and 2 stopped by me: PIDs 47645, 55379); v02e |
| 17:38:15 | hygiene disclosures recorded (see §12) |
| 17:59:33 – 18:48:20 | v03 runs 1–2; v04 runs 1–5 |
| 18:57:09 – 19:03:15 | v05, v06, v07, v08 |
| 19:04:37 – 19:09:38 | clean serial re-run, groups a and b; v99 comparison: 11/11 identical |
| 19:14:35 | mid-audit target check: SHA-256, stat and directory list identical to START |
| **19:14:44** | **BLIND FREEZE**: `blind/` read-only; 81 files hashed |
| 19:14:49 | **Phase B (unblinded) starts**: STATUS, HANDOFF, milestone, manifests, AUDIT, verify/* |
| 19:18:00 | blind builds compared with shipped PDFs (byte-identical); v1/v2 package-document diffs |
| 19:18:51 | isolated replay tree built (target plus 19 inputs) |
| 19:19:04 | `reproduce.sh --with-inputs`: PASS |
| 19:19:45 | `reproduce.sh` standalone: PASS |
| 19:20:51 | my date-pinned build: byte-identical |
| 19:22:44 | independent checks: 44/44 |
| 19:23:32 – 19:25:43 | END pins: target identical to START |
| 19:25:43 – 19:28:27 | report written; final re-check of the target's SHA-256, stat and path set: identical to START |

## 11. START and END pins of the target

END equals START for every file: SHA-256, size, mtime, mode and inode (`hashes/START_SHA256.txt`, `END_SHA256.txt`, `START_STAT.txt`, `END_STAT.txt`).

| File | Size (B) | mtime (local, CST) | START SHA-256 | END SHA-256 | Same |
|---|---:|---|---|---|---|
| `HANDOFF.md` | 6982 | 2026-12-18T22:34:06 | `a07d7f7e6a5833e36d588de9bfda5a40c599b98060ba5d7806d529373eae3438` | `a07d7f7e6a5833e36d588de9bfda5a40c599b98060ba5d7806d529373eae3438` | yes |
| `PACKAGE.sha256` | 1403 | 2026-12-18T22:34:29 | `35d8fa2f8259a163f14998238062bc7c84c99df6c4f30b353e8d695fb9faa86f` | `35d8fa2f8259a163f14998238062bc7c84c99df6c4f30b353e8d695fb9faa86f` | yes |
| `STATUS.md` | 7074 | 2026-12-18T22:33:23 | `b273c788685a7e8689b503099e3283c16cc4627b33b9d72d515873a46f62c531` | `b273c788685a7e8689b503099e3283c16cc4627b33b9d72d515873a46f62c531` | yes |
| `milestone.json` | 8866 | 2026-12-18T22:34:29 | `186c5433c029040ba26485169cab076d8d36f27d2c470b4e42de3a37b505c228` | `186c5433c029040ba26485169cab076d8d36f27d2c470b4e42de3a37b505c228` | yes |
| `paper/main.pdf` | 481274 | 2026-12-18T22:31:51 | `4ac1899e5c33b69941ad2beb9d30188e2976d24f2fbb9ab7e3ed44e4bc122873` | `4ac1899e5c33b69941ad2beb9d30188e2976d24f2fbb9ab7e3ed44e4bc122873` | yes |
| `paper/main.tex` | 91457 | 2026-12-18T22:31:09 | `c37d4f0ed9ab965ff4573c79ae7f3ae5c388769881aa558add1adc3890f286ad` | `c37d4f0ed9ab965ff4573c79ae7f3ae5c388769881aa558add1adc3890f286ad` | yes |
| `verify/AUDIT.md` | 12104 | 2026-12-18T22:34:06 | `667dc707139903a6c42218ec8525fb1374d6b0835f718bb4c1840daaf4829377` | `667dc707139903a6c42218ec8525fb1374d6b0835f718bb4c1840daaf4829377` | yes |
| `verify/INPUTS.sha256` | 2310 | 2026-12-18T22:34:29 | `dd005692b135f64961cbb8d43027c99e287d549c269ecba30404a1b0d52f49c2` | `dd005692b135f64961cbb8d43027c99e287d549c269ecba30404a1b0d52f49c2` | yes |
| `verify/area.py` | 1514 | 2026-12-18T22:20:44 | `9159041654b156abf640427729ca710e5cbe928fcf926cbd74c2502ba0695032` | `9159041654b156abf640427729ca710e5cbe928fcf926cbd74c2502ba0695032` | yes |
| `verify/cascade.py` | 1551 | 2026-12-18T22:20:44 | `7d7bdee61581f7255bac580b871a9efd4f177e9c3868a70ea2cb2bef4350ee28` | `7d7bdee61581f7255bac580b871a9efd4f177e9c3868a70ea2cb2bef4350ee28` | yes |
| `verify/integrity.py` | 4896 | 2026-12-18T22:32:48 | `f45adb4e3376a548093c0f2a00d6436b9b11880766ba9af96b241965203202c1` | `f45adb4e3376a548093c0f2a00d6436b9b11880766ba9af96b241965203202c1` | yes |
| `verify/levels.py` | 2543 | 2026-12-18T22:20:44 | `42350988a7047923552622f7bc0b7ac88dd347344494571ee5f6fbe71412d09e` | `42350988a7047923552622f7bc0b7ac88dd347344494571ee5f6fbe71412d09e` | yes |
| `verify/modulus.py` | 1308 | 2026-12-18T22:20:44 | `356eb77ecb334271b45a3f1c921ceeb1e9c1cf3f031e5840d2cef511fbf49e84` | `356eb77ecb334271b45a3f1c921ceeb1e9c1cf3f031e5840d2cef511fbf49e84` | yes |
| `verify/motion.py` | 1686 | 2026-12-18T22:20:44 | `01b41c856e26271758c15878fcad00a9b3f1eff8d0ea90c64c129841860307a7` | `01b41c856e26271758c15878fcad00a9b3f1eff8d0ea90c64c129841860307a7` | yes |
| `verify/orbits.py` | 2205 | 2026-12-18T22:20:44 | `b3ef39cb9861bfa3c49644e5ff8c19afdd3d8aaac4f2833c9fe6fef5aaa24b65` | `b3ef39cb9861bfa3c49644e5ff8c19afdd3d8aaac4f2833c9fe6fef5aaa24b65` | yes |
| `verify/powers.py` | 1642 | 2026-12-18T22:20:44 | `dcd9ce74db85272a5c0a1ce1c0e354ec10194ebdfbfca04a054194ad1e2c4ff9` | `dcd9ce74db85272a5c0a1ce1c0e354ec10194ebdfbfca04a054194ad1e2c4ff9` | yes |
| `verify/reproduce.sh` | 4205 | 2026-12-18T22:32:09 | `960abfd32ed6f2f7527d8a2f9108c7db6d3f5448894ef31e2a24b3db819b234c` | `960abfd32ed6f2f7527d8a2f9108c7db6d3f5448894ef31e2a24b3db819b234c` | yes |
| `verify/transfer.py` | 2698 | 2026-12-18T22:31:41 | `a947afc1ac1ba4dce5c0c659af6518051cc755bfe5556a797ae011fecf9a91d9` | `a947afc1ac1ba4dce5c0c659af6518051cc755bfe5556a797ae011fecf9a91d9` | yes |

The other pins are identical as well:
- The file list (18) and directory list (3) are identical.
- Directory mtimes are identical: target 1797655694.456993611, `paper/` 1797654634.068827589, `verify/` 1797654869.359886605.
- The ctime manifest (21 entries) is identical.
  - My first END ctime file printed directory sizes where START had written `DIR`. That file is kept as `END_STAT_CTIME_rawsize.txt`.
  - Its mtime and ctime values were already equal. The regenerated file in START format is byte-identical to START.
- **100% identical to START.** The mid-audit check at the freeze was identical too.

## 12. Hygiene disclosures

- **Here-document.** At 17:38:15Z, one no-op zsh here-document (a comment-only `python3 -B -` body) ran before `TMPPREFIX` was set. zsh briefly creates and unlinks a `/tmp/zsh*` file in that case; none remained.
- **Auto-backgrounded v02 run.** v02 run 1 exceeded the harness's 600 s foreground cap, so the harness auto-backgrounded it and wrote a task-output file under `/private/tmp/claude-501/`. I stopped my own processes, PID 47645 and later PID 55379. From then on, every script self-limits with `signal.alarm(575)`, and the replay ran under `perl alarm 570`.
- **Harness state.** The Claude Code harness keeps its own per-command state under `/private/tmp/claude-501/`, outside my control. A listing of top-level `/private/tmp` entries newer than START shows only other applications' entries, none from this audit.
- **Temporary directories.** All my TMPDIR, HOME and TEXMF* paths pointed inside this directory. The package replay used its own `.replay.*` scratch, only inside the copy.
- **Reads only.** The real target and siblings were only read: `cat`, `sed`, `grep`, `diff`, `cmp`, `shasum`, `stat` and `find`. `reproduce.sh` never ran in the real target.
- **No other writes.** I ran no git commands and made no registry, handoff or memory writes.

## 13. Artifacts in this directory

- **`REVIEW_C1_NONDINI_EXACT_V2.md`:** this report.
- **`audit_env.sh`:** sourced by every command.
- **`logs/`:** `TIMELINE_UTC.txt`, and the group a and b re-run logs.
- **`hashes/`:**
  - START, MID and END pins;
  - START and END sibling manifests;
  - blind freeze hashes, file list and digest.
- **`blind/`** (read-only since the freeze):
  - `BLIND_VERDICTS.md`, `run_blind.sh`;
  - `scripts/` (v01–v08, v10, v99), `outputs/`, `rerun/`;
  - `diff/`, `build/`, `dev/` (development diagnostics and superseded outputs).
- **`phaseB/`:**
  - p01–p04 scripts and their outputs;
  - replay logs, before and after snapshots;
  - `build/`: my date-pinned build with all logs;
  - `diffs/`: v1→v2 diffs of the package documents;
  - `bin/python3`: the Python 3.15.0 shim.
- **`replay/recurrence/…`:** the isolated, read-only replay copy of the target and its 19 inputs.
- **`tmp/`:** HOME and TeX caches for my builds.
