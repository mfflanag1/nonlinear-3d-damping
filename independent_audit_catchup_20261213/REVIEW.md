# Independent hostile catch-up audit — Forward XXVI, Supplement XI, XVI–XVII response, Forward XVIII–XXV chain

Date: 2026-12-13. Auditor workspace: `independent_audit_catchup_20261213/` (W). Paths below are relative to
`BASE = …/theory-stretch/landau-damping/nonlinear_3d_damping`. Line numbers refer to the frozen TeX files whose
packages passed the integrity check.

Verdict vocabulary: `holds | holds conditional on named unrefereed input | repairable gap | major gap | false | unchecked`.

## 0. Bottom line

- **No theorem was broken.** I found no false statement, no counterexample and no major gap in anything I checked line by line.
- **Publication-ready as standalone mathematics (in my reading):** Forward XXVI Theorems 1, 2, 5 and the trace-norm
  bound of Theorem 6; Supplement XI Lemmas 1–2 (the arithmetic pivot). These are self-contained, every displayed
  identity was re-derived, and my own numerical tests with failing controls agree.
- **Not standalone:** XXVI Corollary 7 and Theorem 8 (they rest on XXII and XXV); Supplement XI Theorem 1 (its cost
  ledger rests on IX, VIII, VII, X, which I did not re-derive); everything in XVIII–XXV.
- **Single most dangerous remaining weakness:** the 17-line "transfer" paragraph in XXII
  (`recurrence/square/paper/main.tex` l.463–479). Forward XX Theorems 1 and 3 are stated for solutions "tending to
  f̄ uniformly at both ends" (`recurrence/review_response/sphere/paper/main.tex` l.86–88). XXII uses their
  conclusions under the weaker visit condition (V) and asserts, without a restated theorem, that the XIX/XX proofs
  need only `E₊=E₋, j₊=j₋` on small-j strips. Every "(V)" conclusion downstream (XXII Thm 1, XXIII Thm 1,
  XXIV Thm 3, XXV Cor 2 last part, XXVI Thm 8 last sentence) passes through this paragraph. I did not verify it:
  the proof of XX Theorem 3 (sphere l.572–876) is unread. It is not shown false; it is the least-checked load-bearing step.
- The part of XXVI Theorem 8 that does **not** use (V) — the finite set 𝓑 and estimate (shape) — does not touch
  XVIII, XIX or XX at all. Its chain is XVI §6 → XXI (§2, Lemma 3, Lemma 7, §7, §8) → XXII → XXIII → XXIV → XXV → XXVI.
- Integrity: start and end checks pass (10 pins, 228 entries, identical). All three shipped `reproduce.sh` scripts
  exit 0 on disposable copies. See §6.

## 1. Verdict table

### 1a. Forward XXVI standalone — `recurrence/square/twist/paper/main.tex`

| Result | Lines | Verdict | Basis |
|---|---|---|---|
| Thm 1 (twist / global diffeomorphism) | stmt 82–97; Lemma 3 140–195; T_E 236–263; Lemma 4 299–391; Abel 397–420; edge 422–453; completion 456–544 | **holds** | every step by hand; all displayed identities symbolically (tw1); 207 numerical checks over k=1.001…3.499 (tw2) |
| Thm 2 (reversal range) | 99–104; proof 547–589 | **holds** | hand + symbolic + finite differences; first reversal index numerically k*≈2.3433, consistent with the claimed sufficient range k≥5/2 |
| Thm 5 (vacuum edge / finite stationary list) | 592–737 | **holds** | hand; (odeb)/(frac) coefficient numerically for n=2.6…4.7; integer-n jets, both integer vectors, gcd and resultants exactly (tw1, tw4) |
| Thm 6 (high degrees), trace-norm bound | 769–905, 965–992 | **holds** | norms, (timeangle), (mode), slicing, summation by hand; exact dual norms l=2…128 (tw5) |
| Thm 6, Hölder boundary values | 905–965 | **holds, proof at sketch level** (not verified line by line; exponents unnamed) | read; plausible; no contradiction found |

### 1b. Forward XXVI §9

| Result | Lines | Verdict |
|---|---|---|
| Cor 7 (finite list per degree) | 1028–1061 | **holds conditional on** XXV Thm 1 (`square/levels` l.139–145) and XXII §9 geometry (`square` l.1254–1510, 1512–1560) |
| Thm 8, set 𝓑 and (shape) | 1063–1084, proof 1099–1221 | **holds conditional on** XXII Prop "Vanishing tested residual" (l.1184–1200), XXII Thm 3 (l.176–195), XXII §1 precompactness (l.214–216), XXV Thm 1, and the Hölder sketch XXVI l.905–965 |
| Thm 8, last sentence under (V) | 1085–1087, 1222–1225 | **holds conditional on** the above plus XXII l.447–479 (transfer of XIX Thm 10/§8 and XX Thms 1, 3) — see O2 |
| Kernel test, C¹ regularity, circular quotient | 1228–1299 | **holds** given the above (remarks, not numbered theorems); the integral at l.1289–1292 and its use of the global circular extremum (l.599–622) checked |

### 1c. Supplement XI and the IX clarification

| Result | Lines (`explicit/paper/main.tex`) | Verdict |
|---|---|---|
| Lemma 1 (cubic pivot) | 188–220 | **holds** |
| Lemma 2 (alternative) | 224–335 | **holds** |
| Thm 1 (explicit exponent, p=32768) | 70–94; §4 342–576; §5 578–655 | **holds conditional on** IX (frozen `quantitative/paper/main.tex`), VIII, VII, X: the ledger arithmetic is consistent and non-circular, but each cost claim attributed to IX was not re-derived |
| `explicit/clarified/clarifications.diff` | 133 lines | applies byte-exactly to frozen IX and reproduces `explicit/clarified/main.tex`; finite-cutoff repair (clarified l.839–849) **holds**; one silent hypothesis change, see O5 |

### 1d. XVI–XVII reconciliation and Forward XX

| Item | Lines | Verdict |
|---|---|---|
| F1 (flow-derivative bounds) closed in revised XVI | `review_response/tumbling/paper/main.tex` 1160–1253 | **closed; holds** (D² bound improved to C(1+|t|)²) |
| F2 (Hölder bootstrap) closed in revised XVI | 1279–1297, 1347–1359, 1526–1546, 1560–1577, 1611–1628, 1663–1681, 1704–1725 | **closed; holds** (every displayed integral bound re-derived) |
| Previously verified XVI results unchanged | full diff `logs/diff_xvi_revised.diff` | **unchanged**, except (asym) strengthened (l.235–237) and caveats added (l.121–124, 874–878) |
| Revised XVII, new Thm "Two visits at infinity" | `review_response/passage/…` 1910–2131 | **holds** for block inequality, DZ bound, A_∞, labels, injectivity, covering, f(a)=f₊∘Y, C¹ convergence; last four paragraphs (restriction to 𝓜, auxiliary orbits, periods, completion) **unchecked** beyond structure |
| Forward XX Thm 1 | `review_response/sphere/paper/main.tex` 101–110 | **holds conditional on** XIX Thm 10 (case |ξ|/δ→∞); remainder read, not line by line |
| Forward XX Thm 2 (speed rigidity) | 138–141 | **holds**: core identity, (linear), (interp), absorption, Abel inversion verified; (deflect) read only |
| Forward XX Thm 3 (band energy) | 557–566; proof 572–876 | **unchecked** (proof not read) |

### 1e. XVIII–XXV spine (targeted; see §5 for the exact coverage boundary)

| Paper | Result (label, line) | Verdict |
|---|---|---|
| XVIII `recurrence/paper` | Lemma flow 218–279: quotient identity and Δ=π+jH | **holds** (hand + t2_scale) |
| | Thm 10 "First departure" 1571–1638 | **holds conditional on** XVIII §3 compactness (l.365 ff., unread) |
| | Thm 1 (174), Thm 4 (699), Thms 5–8 (885, 1049, 1177, 1388), Cor 9 (1496), Thm 11 (1640), Prop 12 (1733) | statements read; proofs **unchecked** |
| XIX `recurrence/trapping` | Thm 1 (137), Cor 2 (159–190) | Cor 2 deduction from Thm 1 **holds**; Thm 1 proof **unchecked** |
| | Prop 5 (726), Thm 10 (1063) | **unchecked** |
| XXI `recurrence/fast` | Lemma "Scaling the two turns" 698–748 | **holds** (hand + t2_scale, with failing control) |
| | Thm 1 (127), Thm 2 (161), Thm 13 (1571), Lemma 3 (270) | statements read; proofs **unchecked** |
| XXII `recurrence/square` | Prop "Work of the streaming population" 939–1065: energy identity, convexity, exponent closure | **holds** at that level; block estimates (low)/(compare)/(stream) l.826–936 read, not re-derived |
| | Lemma test 1120–1182, Prop small 1184–1200 | **holds** (scalings re-derived; the y^{-1}√(1+|log y|) coefficient step is asserted, not expanded) |
| | Thm 4 "all" 249–445 and local version 447–461 | read in full; no gap found; **holds conditional on** XXI Thm 13 and XVI §6 |
| | Transfer paragraph 463–479 | **unchecked — most dangerous seam** (O2) |
| | Thm 1 (137), Thm 2 gap (170; proof 1203–1252 read), Thm 3 power (176; proof 1512–1745 read in part), Prop trace (1750), Cor lag (1853) | **holds conditional on** XX, XXI; not line by line |
| XXIII `square/extension` | Thm 1 (113), Thm 2 (148) | statements and hypotheses read; proofs **unchecked** |
| XXIV `square/packets` | Thms 1–3 (148, 157, 174), Prop 6 (970) | statements and hypotheses read; proofs **unchecked** |
| XXV `square/levels` | Thm 1 (139), Cor 2 (158) | proof l.287–470 read (exponent closure re-derived); Lemma vary circular jets l.519–560 **hold** (t2_hessian); §§5–8 **unchecked** |

## 2. Objections (earliest failing or weakest inference, severity, impact, repair)

**O1 — XXVI l.905–965 and its uses at l.1135–1155, 1157–1171 (minor; presentation).**
The Hölder continuity of the boundary values M_l(x+i0) is argued in a paragraph with unnamed exponents, and the
uniform bound on the streaming correction B_l cites "the same line integration". Theorem 8 needs both: the
replacement of ζ=x+iδ/2 by x+i0 in (resid) and the continuity of F_l on a compact annulus. I found no error; at the
edges where a level line is tangent the density behaves like a one-sided square root, which is Hölder, and the
weights vanish there. Impact: Thm 8 only. Repair: state the exponent and the constant's dependence on l explicitly.

**O2 — XXII `recurrence/square/paper/main.tex` l.463–479 (moderate; seam).**
Earliest unverified inference: "Thus both low-frequency conclusions of [XX], including the shell estimates used
below, hold with our local visit assumption." XX's hypotheses require uniform convergence to f̄ at both time ends
(sphere l.86–88); XXII has only the past limit plus (V). The claim that XIX §8 and XX §§3–4 use nothing but exact
action transmission on strips is plausible from the parts I read (XX Thm 2 is literally a transmission statement),
but XX Thm 3's proof is unread, so I cannot certify it. Impact: all (V) conclusions in XXII–XXVI; none of the
non-(V) conclusions. Minimal repair: restate XX Theorems 1 and 3 once with the hypothesis "E₊=E₋ and j₊=j₋ on
every compact regular subband of 0<j<j_*" and prove them in that form.

**O3 — XXI→XXII amplitude and norm seam (checked, no defect; coverage note).**
XXI works at B≤Kδ³ in a weaker norm with independent ε, δ (`fast` l.107–114); XXII works at B≤Kδ² in the
C^{1,α} angular norm with δ≍ε³. I listed every citation of XXI in XXII (l.214, 298, 341, 366, 525, 725, 846, 1223,
1455, 1475, 1495). Each is either amplitude-free (Lemma 7 geometry, Lemma 3 resolvent form, §2 static margins),
needs only the weaker norm (§7 precompactness), or needs only small total impulse B/δ≤Kδ (Thm 13, Lemma 11).
None imports XXI's δ³ peak theorem. I did not verify the cited proofs themselves.

**O4 — non-uniformity as k→7/2 (minor; statement is per star, so no error).**
Margins collapse at the vacuum edge: min Δ_j = 0.042 (k=3), 2.7e-3 (3.3), 1e-4 (3.45); 1−κ_c = 3.6e-5 (3.45),
1e-8 (3.499); R₀·∂_RΔ at fixed a falls to 1e-5 at k=3.3. Every constant in XXVI Thms 1, 5, 6 and in XXII (low)
therefore depends on k with no uniformity toward 7/2. The theorems are stated for a fixed star; a sentence saying
so would prevent misuse.

**O5 — Supplement XI / clarified IX (minor).**
(a) Thm 1's exponent is only as good as the cost claims attributed to IX (E₂ for IX Lemmas 4–5, the exp(CL²⁰)
budget items); the ledger arithmetic itself is right (19000>16500, 4200<4870, 82>60, 67>66>60, 32768>30000).
(b) The clarified IX changes "2m at least two" to "at least four" (clarified l.1394) while the package says claims
are unchanged. Harmless, but it is a hypothesis change and should be listed.

**O6 — revised XVII l.2100–2131 (unchecked tail).** The last four paragraphs of the new theorem were read for
structure only.

**O7 — XXII Lemma test l.1152–1158 (minor).** "The coefficient derivative terms cost at most C_U y⁻¹√(1+|log y|)"
is asserted from mixed-derivative bounds without a displayed computation. The final y^{-3/2} is dominated by the
denominator term (ibpco), which I re-derived, so the lemma's conclusion does not hinge on the exact log power.

Checks that came out clean and are worth recording: dependency graph of the chain is acyclic (citation map: XVIII
cites nothing in-chain; XIX→XVI–XVIII; XX→XVI, XVII, XIX; XXI→XVI, XVII, XX; XXII→XVI, XIX, XX, XXI; XXIII→XVI, XXI,
XXII; XXIV→XXI–XXIII; XXV→XXII–XXIV; XXVI→XXII, XXV, external B1 used only for comparison at l.113, 409, 514, 744).
The envelope (env), δ≍ε³, B≤Kδ², the 𝒱 norm, the measure μ normalisation (2π versus 8π² forms), the channel map
(n,m)=(2p+q,q), and the wording of (V) are identical or equivalent in XIX, XX, XXII, XXIII, XXIV, XXV and XXVI §9.
The limit order in Thm 8 (ε→0 at fixed degree; fix time cutoff M, shrink window, then M→∞) is consistent.
XXVI's list in Cor 7 matches XXV's definition of "regular"; on the radial edge the only constant channel is n=0
with value zero, which the corollary excludes.

## 3. Independent tests (all mine; authors' `verify/*.py` never read)

| Test | Target | Result | Failing negative control |
|---|---|---|---|
| `tw1_symbolic.py` | every displayed identity in XXVI Thms 1, 2, 5 | ALL PASS | altered polynomials rejected |
| `tw2_numeric.py` | Lemma 3, T_E>0, Δ_j>0, det<0, Lemma 4, 𝒫>0, circular slope/concavity, Thm 2; k=1.001…3.499 | 207 PASS | mt<3, t>2(3−m), tangent 1.3κ_c all rejected |
| `tw3_reversal_threshold.py` | first index of outer-circle reversal | k*≈2.34332 (information) | — |
| `tw4_vacuum.py` | (odeb)/(frac) coefficient n=2.6…4.7, integer-n jets, global circular extremum on 5 channels | ALL PASS | channel (−1,5) has no stationary point |
| `tw5_mode_bound.py` | Thm 6 (mode) bound, exact dual norms l=2…128 | ratio 0.43→0.23 (n=3), 0.37→0.20 (n=4.2); Parseval OK | bound without the min factor grows 1.3→13 |
| `xi1_pivot.py` | XI Lemmas 1–2: interval, Diophantine n·dist≥0.202, enclosures, 14,399 (r,j) pairs (min 0.94), sign-definite scan min|ℛ|=0.52 | ALL PASS | α=4.1 not sign-definite; Liouville-like α fails |
| `t2_scale.py` | XXI Lemma 7 (μ decreasing, v₀−1+2μ/(n+1)>0, ∂_RΔ>0 at fixed a, formula (drop), circular limit); XVIII quotient identity; k=1.2…3.3 | 38 PASS | artificial increasing mass slope gives ∂_RΔ<0; Kepler gives 2π |
| `t2_hessian.py` | XXV Lemma vary: rT′, rS′, Q, C₃, C₄, Hessian entries | ALL PASS | C₄ with wrong ST coefficient rejected |
| `patch` + `cmp` | clarifications.diff on frozen IX | byte-identical to clarified IX | — |

My own misdesigned tests (kept as logs, none indicated a defect in the papers):
`integrity_start_v1_wrong_cwd` (ran `shasum -c` from the wrong directory); `tw2_numeric_v1` (finite difference below
quadrature noise, bracket crash), `_v2` (star radius cap 400 while R≈17636 at k=3.499; cancellation near the
circle), `_v3` (absolute tolerance at k=3.499); `tw4_vacuum_v1/_v2` (below double precision), `_v3` (ignored the
O(v) correction); `tw5_mode_bound_v1` (arbitrary 4× control threshold); `t2_scale_v1` (my factor 2 in πρ+U_u/2);
`t2_hessian_v1` (sympy could not see y′<0; a dummy control line), `_v2` (tolerance below float inputs).

## 4. Tier 3 reproduction (disposable physical copies in `W/copy/tree`, 0 symlinks, 0 hard links)

Versions: Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0, mpmath 1.3.0, pdfTeX 1.40.29 (TeX Live 2026),
pdftotext 26.02.0. Copy hashes verified before running (`logs/copy_integrity_start.log`, 0 failures). No path in
the three scripts or their input lists leaves the copy.

| Script | Exit | Final line |
|---|---|---|
| `explicit/verify/reproduce.sh` | 0 | `PASS two exact logs, two clean builds and matching PDF text.` |
| `recurrence/review_response/verify/reproduce.sh` | 0 | `PASS 26 inherited logs and seven new logs byte-exact. Three warning-free builds with matching PDF text.` |
| `recurrence/square/twist/verify/reproduce.sh` | 0 | `PASS 65 inherited and eight new logs byte-exact. Warning-free XXVI build matches the shipped PDF text.` |

No diffs reported by any script; no FAIL, error or traceback lines in the three logs (`logs/repro_*.log`). A pass
here shows the packages reproduce themselves; it is not evidence for the theorems, which I judged from the TeX.

## 5. Exact coverage boundary (what I did NOT verify line by line)

- XXVI: l.436–453, 468–489 (corner regularity sketches); l.905–965 (Hölder).
- Supplement XI: every claim about the content of IX, VIII, VII, X.
- Revised XVII: l.2100–2131. Forward XX: (deflect) proof; all of l.572–876.
- XVIII: everything except Lemma flow (l.218–279), Lemma charges (l.281–337, read), l.339–362, and Thm 10 (l.1561–1638).
- XIX: everything except §1 (l.69–220).
- XXI: everything except §1 (l.76–183), Lemma 3's statement and first display (l.270–300), Lemma 7 (l.698–748).
- XXII: l.538–762 (§§3–4, near-diameter primitive); l.826–936 read but block estimates not re-derived;
  l.1262–1510 (§9) only skimmed at its head; l.1560–1690 not read; l.1750–1919 only the statement of Prop trace.
- XXIII, XXIV: all proofs (only §1 statements and hypotheses read).
- XXV: l.170–287 partly, l.560–1140 (§§4–8) except the head of Lemma vary.
- STATUS.md, HANDOFF.md, verify/AUDIT.md, RECONCILIATION notes and all authors' `verify/*.py`: never opened.
  My verdicts therefore owe nothing to the authors' self-assessment, and also do not confirm or contradict it.

## 6. Integrity

Start: `integrity_start.log` — 10 pinned digests OK, 228 internal entries OK. End (18:02:34 EST, after all reading, tests and reproduction runs): `integrity_end.log` — 10 pinned digests OK,
228 internal entries OK, `RESULT fail=0`; identical to the start log apart from the timestamp. `git status` is
unchanged (only the two audit directories and `recurrence/` untracked, as at the start). Nothing under BASE outside W was
written by this audit; no commit, push or registry update was made.
