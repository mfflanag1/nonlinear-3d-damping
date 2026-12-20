# Independent blind hostile targeted re-audit · Frontier C · Shot 4 v2

**Target:** `recurrence/frontier_c_fgr_and_crossing_v2/`, "A radial gap in the pure Lane–Emden star", Shot 4 / v2, dated 18 Dec 2026.
* 26-page PDF, 2081-line `main.tex`, 15 numbered results, 39 labeled equations.
* It repairs Shot 4 v1 following `independent_audit_frontier_c_shot4_20261218/REVIEW_FRONTIER_C_SHOT4.md`.

**Auditor:** Claude Opus 5.5 (Claude Code).

**Protocol:** two phases.
* **Phase A (blind).** I opened only v2 `paper/main.tex`, v1 `paper/main.tex` and the v1 review. Notes, scripts and logs were then frozen and hashed.
* **Phase B (unblinded).** I opened the rest of the package and replayed it in an isolated copy.

**Audit directory:** `recurrence/independent_audit_frontier_c_shot4_v2_20261218/`. Every file this audit created is inside it.

---

## 1 · Verdict

**ACCEPT. All four v1 LRGs are repaired, and ES-2 and ES-3 are repaired. One minor notation item remains (ES-1′, non-blocking). There is no F, SG, LRG or FS.**

* **No regression.**
  * Outside the four repair sites, every v1→v2 hunk is a pure symbol rename.
  * Theorem 1 is unchanged apart from 2π/T → 2π/𝒯, and so are Lemmas 2–4 and all their constants.
  * The §5 certificate table is identical in v1 and v2: 14 printed lines, 17 polynomials, 22 floored minima.
* **Exact independent recomputation.** I recomputed all **17/17 Bernstein rows (22/22 minima with indices)** from scratch in exact rationals, by three independent routes plus a Sturm count on every subinterval. Every row matches. The pure-star crossing 8/125 < ω₀² < 12/125 < 97/1000 < Σ² therefore stands as a purely analytic proof, with no computer-assisted input, for 1 < k ≤ 1+10⁻⁴.
* **Each repair verified by hand and by script:**
  * **L-1:** compactness, zero exterior projection, simple maximum, rank-one pole.
  * **L-2:** C^{4,γ} regularity, and the trace-norm boundary value K_pv + iT*T.
  * **L-3:** the 3ⁿ corner series.
  * **L-4:** the Lemma 11 budget, and Theorem 10's derivative bound across two turns through J = 0.
  * I found no new gap or slip.
* **Labels preserved.** The 15 result labels and 39 equation labels are preserved in identical order: 54 triples, and the replay pins the same signature.
* **Replay passes in full.**
  * Ran under the recorded toolchain: Python 3.15.0, pdfTeX 1.40.29 / TL2026, Poppler 26.02.0.
  * 16/16 PACKAGE hashes and 20/20 INPUTS hashes check, as do the contract text and the Shot 3 pointer.
  * The three diagnostics are byte-identical, and every negative control fires.
  * The final TeX log has 0 warnings.
  * An independent rebuild gives a 26-page PDF that `cmp` reports **byte-identical**.
* **No Rung 7 overclaim.** Clause 6 (all-future common box), clause 7 (recurring absolute force gap), the coupled FGR sign and open-set convergence are all stated as open in `main.tex`, STATUS, HANDOFF, AUDIT and `milestone.json`.
* **Zero mutation of the target.** The 17 start and end SHA-256 hashes, sizes, mtimes, modes and the directory tree are all identical (§10).

---

## 2 · Finding-code rubric and counts

| Code | Meaning | Count | Items |
|---|---|---:|---|
| **F** | Fatal: a numbered result is false or its proof cannot be repaired | **0** | — |
| **SG** | Substantial gap needing a new idea | **0** | — |
| **LRG** | Locally repairable gap | **0 open** (4 closed) | L-1, L-2, L-3, L-4 all REPAIRED |
| **FS** | Formula, sign or constant slip | **0** | Every new displayed formula and constant I re-derived is correct (list in §4) |
| **ES** | Exposition or scope | **1 open** (3 closed) | Open: **ES-1′**, residual and newly introduced symbol collisions. Closed: ES-1 as flagged in v1, ES-2, ES-3 |

## 3 · Verdict per v1 item

| Item | v2 site | Verdict | Evidence |
|---|---|---|---|
| **L-1** Compactness, exterior zero projection, simple maximum, rank-one pole via scalar Schur derivative | §4.1 L401–544 | **REPAIRED** | Hand: the sign of H_lin = H_f + H_f J_w 𝒰_w from {f₀,U} = wDU, with 𝒰_w = −J_w*. Also (1−K_z)v = 𝒰_w R_z g; pairing l,−l; the u = rv′ isometry (exterior derivatives give constant fields, hence a zero block); Green kernel jump −π/2; Q(\|u\|) − Q(u) = 4Q(u₊,u₋); vanishing off-diagonal blocks give s′(ω₀) = −(K′h,h) < 0. Script L1 checks the resolvent identity to 7·10⁻¹⁵, a rank-one residue equal to −hhᵀ/(K′h,h), and a reconstructed eigenmode. Negative controls give a rank-2 residue (degenerate case) and a double eigenvalue (reducible kernel). |
| **L-2** regularity | L651–766 | **REPAIRED** | p − 2 = k − ½ > ½, so s₊^p ∈ C^{2,γ}. γ < k−1 is the binding condition, for w ∈ C^{0,γ}. Also checked: the centre identity, the Morse period formula, the S-formula and its denominator, the velocity-change constant 2^{3/2}a₀k y^{k+1/2}, and reality of B_l and (C_q)_l under velocity reversal. Script L2 (a)–(d). |
| **L-2** trace | L795–863 | **REPAIRED** | θ_α = Ω/(2√Q₁); r ≥ cα; ∫₀^{η^{1/8}}α^{−1/2} = 2η^{1/16}; η^{1/4}/α ≤ η^{1/8}; T*T = πF(λ); the slice weight ∝ (b−a); remainder ≤ (16+16/15)y^{1/16}. Script L2: exact X* norm of j₁ in a Plummer model, ‖Δj₁‖ ~ η^{0.95}. The Hölder-1/16 boundary value converges at rate y^{1/16}. Negative control: a Hölder-1/32 input converges at y^{1/32}. |
| **L-3** | L945–998 | **REPAIRED** | The u_n are exactly the Pell numbers, with u_n ≤ 3ⁿ. The bound u_n ≤ 2ⁿ fails at n=2 (negative control). Also checked: the primitive −√(1−v²)U_{n−1}/n; integer exponents from parity; the corner identity; the S₀ divided-difference factor. Script L3 builds an analytic model: W₀ = 1, zero means, the Cauchy, Chebyshev and order-j bounds, the series reconstruction of θ to 8·10⁻¹¹, and a corner factor in [0.984, 1.016]. |
| **L-4** Lemma 11 | L1446–1519 | **REPAIRED** | ‖𝒥_m‖ ≤ \|m\|⁻¹a^{−1/4}/π. \|1/r−1/r̃\|^{1/2} ≤ 2^{−1/2}h^{1/2}a^{−3/4}, a sharp constant. Exponents 1/8, 1/4, 7/8, so 1/8 is the binding one. (1+\|m\|)ρ_m^{1/8} = (1+\|m\|)⁻² exactly; this needs B > 16, and B = 16 or 8 is not summable (negative control). Plummer model: m²·sup‖F_m‖_tr ∈ [1.39, 2.37] for m ≤ 32; ‖ΔF_m‖_tr/((1+m)h^{1/8}) ≤ 0.47 and decreasing. |
| **L-4** Theorem 10 | L1687–1749 | **REPAIRED** | Re-derived: the (s₁, m₁, H_*) equations, Λ = J², the root slopes, 2(E−𝒱(0)) at Λ = 0, D_ZΦ_t = D_ZΦ_τ − jF⊗∇𝒯, and the radial bounce at s₁ = 0. Window error CδL² = L^{−5/2}. Script L4: the bound holds on all band states, including Λ/Λ_max ∈ {10⁻³, 10⁻⁵, 0} and the state (0,0,E). The chain rule holds to 7·10⁻¹¹, and the a_E and b_E formulas check. Negative control: there is no t-independent bound. |
| **ES-1** (v1 list) | L141–143, 270–274, 644–647, 786–788, 1342–1343 | **REPAIRED** as flagged | Every flagged clash is resolved and announced: d → d_p, d_c, ζ, ρ_L, trim d; T → 𝒯 and trace T; L → L_u, L_μ, time scale L; B/ℬ; P/𝒫; Q_g → N_g; u_ph. No bare period T or stray d remains outside §10. |
| **ES-1′** (new) | see §4 | **OPEN, minor** | Residual and newly introduced collisions |
| **ES-2** | L1186–1211 | **REPAIRED** | Exact: orthogonal for ds, with squared norms 1, 1/3, 1/5. The text now distinguishes Gram–Schmidt in the Y_λ pushforward. Negative control: (2s−1, 1)_w = 32/105 ≠ 0 under a weight. |
| **ES-3** | STATUS.md L57 | **REPAIRED** | It cites Shot 3 L93–94, which read "The time-reversed solutions of \cite{first} do have the box and have zero late gap." replay.py enforces the same check. |

## 4 · Findings in detail

**ES-1′ (ES, minor, non-blocking). Residual and new notation overloading.** Line numbers are v2.

The repair passages introduce new reuses:
* **η** now also denotes the slice distance |x−x̃| (L811–823). It already meant the Lemma 2 regularizer (L187), the Thm 6 Hölder exponent η > ½ (L1010) and the support margin in (9.1) (L1374).
* **W(v,ℓ) and W_j** (L949–963) clash with the potentials W and W_c of the same section.
* **z** is a phase point in S(z) and 𝒯(z) (L713–716). Elsewhere z is the complex frequency, and in Thm 6 z = ℓ².
* **ν_x** is a slice weight (L830). In §9, ν is a frequency.
* **F_f** is the free vector field (L1696–1726). At L83, F_f is the force of f.
* **v = ξ/ℓ** (L945) clashes with the spatial field v.

These pre-existing clashes remain:
* K(x,z) in (7.1) vs the operator K_z.
* Thm 6 states C^{3,α}, while §6 proves C^{3,γ}. They are consistent if α = γ, but this is not said.
* h has many meanings: the first field, h_*, h₀, h₁, h_n, the Lemma 11 increment and the Prop 15 window.
* u is binding energy, u_v = rv′, and u_n.
* Δ is the Laplacian, CδL², Δp, Δ_U and Δ_I.

The AUDIT.md notation table does not list the new items. No statement or proof is affected.

**FS: none found.** I re-derived every new formula and constant in the repaired passages and found no slip. Lines checked: L436, 444, 446, 480, 506, 512, 537, 661, 681–686, 698, 716, 748, 764, 780, 804–809, 818–820, 846–847, 851–856, 942, 950, 958, 964–988, 1448–1495, 1683–1747.

**Adversarial points examined and cleared.**
1. **Thm 6, "C² in z" at the circular end** (text unchanged from v1). The extra factor ℓ in ℓb_*(ℓ) gives an O(ℓ^{4+α}) remainder, so the claim holds. Only C^{1,η} with η > ½ is used anyway.
2. **The circular end of the L-2 trace estimate.** J² and E are smooth divided differences of A, and −Ω_b ≥ c₀ by turn monotonicity.
3. **Theorem 10 at J = 0.** The reduced radial orbit bounces at s₁ = 0 with ṁ₁ = 2(E−𝒱(0)) > 0. The bound passes by density of Λ > 0, and the Plummer model confirms it.
4. **L-1 positivity at k = 1.** w = a₀ on E < E₀, and every pair 0 < r, r′ < R is straddled by an open orbit set near (E₀, J → 0).

**Observations (not defects).**
1. **The new bounds are conservative.**
   * Using |r−r̃| ≤ Cη/α gives η^{5/16} in place of η^{1/16}.
   * In Lemma 11 the h^{1/2}log term is O(h^{1/4}).
   * Model moduli are ≈ η^{0.95} and ≈ h^{1}.
   * e^{M_D𝒯₊} is a valid but crude constant: about 7·10⁵ in the model.
2. **The brief cites `verify/build.log`, which is not in the package.** The toolchain is recorded in AUDIT.md L72, and the replay matched it exactly.
3. **pass1 has 128 cross-reference initialization warnings, which is expected.** The replay criterion covers pass2, pass3 and the final log, all of which have 0.

## 5 · Independent checks

### 5.1 Phase A (blind, frozen; manifest `hashes/BLIND_FREEZE_SHA256.txt`, sha256 `7e2a4606…e6bf`)

All runs were single-threaded (OMP, OPENBLAS, VECLIB, MKL and NUMEXPR thread counts all 1) with `python3 -B`, under Python 3.10.14 with numpy 2.2.6, scipy 1.15.3, sympy 1.14.0 and mpmath 1.3.0.

| Script | Scope | Result |
|---|---|---|
| `B1_bernstein_table.py` | §5 table from definitions only. Three routes: Taylor shift with (5.1), homogeneous expansion, integer S_i rule. Sturm on each subinterval. v1 and v2 tables parsed. | **PASS: 17/17 rows, 22/22 minima and indices.** Also Y(1) = −0.002267, Z₁(1) = Z₂(1) = 0, min G = 0.7232. 8/8 negative controls fire: d_p = 5·10⁻⁶, N₁ perturbed, α = 12/125, β = 11/125, 𝒟(F₋) > 0.0993, 𝒟(F₊) < 0.126, Z₁ perturbed, deep bound ½. |
| `L1_reduction_pole.py` | L-1 | **PASS** (see §3), 2 negative controls fire |
| `L2_regularity_boundary.py` | L-2 | **PASS**, 1 negative control fires |
| `L3_corner_series.py` | L-3 | **PASS**, 1 negative control fires |
| `L4_lemma11_thm10.py` | L-4 and window exponents | **PASS**, 3 negative controls fire |
| `E1_labels_symbols_legendre.py` | Labels, ES-1 audit, ES-2 | **PASS**: 15 results and 39 equations in the same order, no undefined references. 1 negative control fires. |

I found and fixed harness bugs of my own during Phase A. None is a paper defect, and each fix is annotated `HARNESS FIX` in its script:
* L1: an l = 0 multiplier evaluated as 0/0.
* L2: a negative-control threshold.
* L3: an Ω normalization off by a factor of 2.
* L4: a syntax error, two acceptance criteria, and a Λ range above the circular maximum.

### 5.2 Phase B (`unblinded/`)

| Check | Result |
|---|---|
| `shasum -c` on the original (read-only) | PACKAGE 16/16 OK, INPUTS 20/20 OK, at start and again at end |
| `sh verify/reproduce.sh --with-inputs` in `replay/` (17 package + 20 input files copied with `cp -p`; python3 → 3.15.0) | **exit 0, 5.38 s**: inventory and receipt (16), context (20) and contract text, Shot 3 pointer. polynomial, identities and response byte-match, and their one-byte mutations are rejected. Pages: 26. "Final TeX log clean". All 17 Bernstein rows match source and PDF, and a bad index is rejected. PDF byte match, one-byte mutation rejected. Five warning controls. 26 pages, 15 results, 39 equations. Log: `replay_with_inputs.log` |
| Independent `build.sh` into `replay/.work`, then `cmp` against the original `paper/main.pdf` | **IDENTICAL**, SHA-256 `8c5bb163…a8055`. Warnings: main.log 0, pass2 0, pass3 0. `.work` removed. No `.replay.*`, `.work` or `__pycache__` left anywhere. |
| Toolchain sensitivity | All three diagnostics are byte-identical under Python 3.10.14 |
| `U1_pages_scope_crosscheck.py` | **PASS**. 13 cited page anchors are exact: Thm 1 p.2, table pp.7–8, Prop 5 p.11, Thm 6 p.12, Prop 7 p.14, Prop 8 p.15, Prop 9 p.16, p.17 consequences, Thm 10 p.18, Lem 12 p.19, Cor 13 p.23, Prop 14 p.24, Prop 15 p.25. The receipt is unfiled and pending; its 15 evidence hashes equal PACKAGE minus milestone and the live files. The open-markers are present and there are no un-negated overclaims. **Blind B1 equals the package `polynomial.log`** (17 rows). |
| Diagnostic provenance | polynomial.py/.log, identities.py/.log and response.py/.log have the same hashes as v1, as AUDIT claims and as the v1 review's §9 table confirms |

## 6 · Blind vs unblinded

| Item | Blind (frozen 03:58:13Z) | Final | Change |
|---|---|---|---|
| L-1 | REPAIRED | REPAIRED | — |
| L-2 (regularity, trace) | REPAIRED | REPAIRED | — |
| L-3 | REPAIRED | REPAIRED | — |
| L-4 (Lem 11, Thm 10) | REPAIRED | REPAIRED | — |
| ES-1 (v1 list) | Repaired as flagged | Repaired | — |
| ES-1′ | OPEN, minor | OPEN, minor | Confirmed. The AUDIT notation table omits these collisions. |
| ES-2 | REPAIRED | REPAIRED | — |
| ES-3 | Not assessable blind | **REPAIRED** | Resolved in Phase B: STATUS L57 → Shot 3 L93–94, verified verbatim |
| Table / Theorem 1 | 17/17 exact, no regression | 17/17, equal to the package log, source and PDF | — |
| Counts | F0 SG0 LRG0 FS0 ES1(+1 pending) | **F0 SG0 LRG0 FS0 ES1** | The pending ES-3 closed |

No blind verdict was reversed.

## 7 · Scope alignment (Rung 7)

| Claim | `main.tex` | STATUS | HANDOFF | AUDIT | milestone | Aligned? |
|---|---|---|---|---|---|---|
| Thm 1 analytic, no numerical inputs | L2062–2063 "does not use any earlier computer-assisted result" | L7, L11 (§1) | §1 | row 1 | summary | ✔ (verified exactly) |
| Clause 6: all-future common box | "The all-time spatial bound is open" (L2050–2051) | L7; L54 "**Open.**" | §3 items 4–6 (conditional on common confinement) | — | blockers | ✔ no overclaim |
| Clause 7: recurring absolute force gap | "A fixed positive late gap remains open" (L2054–2055) | L7; L41; L55 "**Open.** … No positive late diameter has been proved" | §3 item 6 | — | blockers | ✔ no overclaim |
| Coupled sign / nonlinear FGR | L2059–2062 "no proof of a strictly positive coupled coefficient … nonlinear Fermi golden rule" | L7; §2 "No such continuum border is certified" | §2 item 4, L20 "hypothesis to falsify" | "sign … unresolved" | "exact radiation sign remain open" | ✔ |
| Grid diagnostics | not in proofs | "no continuum error bound" | L20 "No part of that grid is an enclosure" | "No reported floating-point value enters a theorem" | "excluded from proofs" | ✔ |
| Incoming solutions | — | L57 cites Shot 3 L93–94 | — | ES-3 bullet | — | ✔ (ES-3 closed) |

## 8 · UTC timeline (`TIMELINE_UTC.txt`; script times from file mtimes)

| UTC (2026-12-19) | Event |
|---|---|
| 03:32:20Z | Target listed. Confirmed the audit directory did not exist. |
| 03:32:27Z | **START pin**: 17 SHA-256 hashes, stat (size, mtime, mode) and tree (`hashes/START_*`) |
| 03:32:37Z | Phase A inputs pinned: v1 `main.tex` and the v1 review |
| 03:32:43Z | **Phase A start.** Read the v1 review, computed the v1→v2 diff |
| 03:35–03:41Z | v2 `main.tex` read in full in chunks of about 250 lines. NOTES_A01–A03 written. |
| 03:43–03:56Z | Blind scripts run: B1 03:43, L1 03:46, L2 03:48, L3 03:49, L4 03:55, E1 03:56 |
| 03:58:13Z | **Blind freeze.** 18 files hashed (manifest `7e2a4606…`), `chmod -R a-w blind` |
| 03:58:19Z | **Phase B start.** Unblinded. |
| 03:58:47Z | PACKAGE 16/16 and INPUTS 20/20 verified on the originals. Shot 3 L93–94 read. |
| 03:58:59Z | Replay tree built |
| 03:59:04Z → 03:59:09Z | `reproduce.sh --with-inputs`, exit 0 |
| 03:59:36Z | Independent build, `cmp` IDENTICAL, `.work` removed |
| 04:00:23Z | U1 PASS. Python 3.10 sensitivity rerun. |
| 04:00:42Z | **END pin**: identical to START (§10) |
| 04:00:48Z | Blind freeze re-verified 18/18. A first attempt ran from the wrong directory and read no files; this is logged in the timeline. |
| ~04:02Z | This report written |

## 9 · Hygiene

* **Writes.** Every file this audit created is under `independent_audit_frontier_c_shot4_v2_20261218/`.
  * The replay scratch (`.replay.*` from replay.py, my `.work`) lived inside `replay/` and was removed.
  * The sibling inputs are byte copies under `replay/`; the originals were only read, by `cp` and `shasum`.
* **/tmp.** I wrote nothing to `/tmp`. Every command set `TMPDIR` to the audit directory, in a `_tmp` folder (empty at the end and removed) or to the replay copy. One caveat: Claude Code's own tool harness manages its session files outside my control.
* **Other rules followed.**
  * No git command was run.
  * No registry or handoff was touched. The user's instruction overrides the CLAUDE.md handoff rule.
  * The target and all siblings stayed read-only.
  * All computation was serial with thread variables set to 1. Python ran with `-B` or `-I -B`, and no `__pycache__` was created anywhere.
* **Concurrent sibling activity (not this audit).** Files changed after my START pin in `independent_audit_fgr_gamma_pos_20261218` (9), `independent_audit_frontier_c_shot7_v2_20261218` (35) and `independent_audit_frontier_c_shot8_v2_20261218` (11). These belong to other sessions. The target is unchanged (§10).

## 10 · Start / end hash table: zero mutation

`hashes/START_SHA256.txt` = `hashes/END_SHA256.txt` (bodies). `START_STAT` = `END_STAT` (size, mtime, mode). `START_TREE` = `END_TREE`.

| File | Size | mtime (UTC) | SHA-256 (start = end) |
|---|---:|---|---|
| HANDOFF.md | 11603 | 2026-12-19T02:03:45Z | `5cdd20955a00cddacad3d75fd9a111053aa6b5b25c28c64600a485401f557c07` |
| PACKAGE.sha256 | 1337 | 2026-12-19T02:04:25Z | `1ba60227b5b61d935695d515b428ddd818dfddf53350f22b0559b3e2765f152e` |
| STATUS.md | 10041 | 2026-12-19T02:03:45Z | `843b30d7d2f4560976c7019584ffd773fa20f087284086aed30ada5591998439` |
| milestone.json | 6286 | 2026-12-19T02:04:25Z | `bbae4b414ee632b6225287a16e4a90b05d013b4c4909899ba8c7daeaf1267517` |
| paper/main.pdf | 533692 | 2026-12-19T02:01:18Z | `8c5bb1634e3c85ae5f6dc227d19fe0bd292e33cc880c0df713e8dfeaf60a8055` |
| paper/main.tex | 94958 | 2026-12-19T02:01:01Z | `7f36c33e447bb8b2412938618b6d113f1a97ab0fc5bc1770afc3bf8e4a1822d7` |
| verify/AUDIT.md | 13938 | 2026-12-19T02:04:18Z | `b64bbc59dbad01d5a21698e148b35e63382eff5a56681885ffc6f8eb530bd71d` |
| verify/INPUTS.sha256 | 2202 | 2026-12-19T02:01:19Z | `625cd392c7921b2a9a183c3e9edc92264c416776cd69573691679b8454080e11` |
| verify/build.sh | 1280 | 2026-12-19T01:54:32Z | `bb8613567688a854d1d4b950f021b94ba21c31bd4ec3a732f814c645e2d3a448` |
| verify/identities.log | 333 | 2026-12-19T01:51:16Z | `6c665ef7cc6b729875f5e23aa0f97da1280c8bec2155b3c8a5f68451304c6536` |
| verify/identities.py | 4267 | 2026-12-19T01:51:16Z | `53050ab9e622b3bf50159ddb93637199251f4efbc91f7a884d243777973f375d` |
| verify/polynomial.log | 459 | 2026-12-19T01:51:16Z | `dfb2620c25c8fcfdd56dff1b4241718ecb0813b85b25ef619f500c470d99d51f` |
| verify/polynomial.py | 6554 | 2026-12-19T01:51:16Z | `615c49ca1c25f8affb0c0a04e109ed372c8801ccbccb4358abba2879c3cf275c` |
| verify/replay.py | 8674 | 2026-12-19T02:02:13Z | `f6b24f994e279f819900adfafe505ad8cf7f60623a36629d4973940051b24a47` |
| verify/reproduce.sh | 534 | 2026-12-19T01:54:32Z | `c9af401cea9281f9fc9369467022f8c0a3381b1fb4731785dfe922a1761b241a` |
| verify/response.log | 2391 | 2026-12-19T01:51:16Z | `1ec8ade0d11f725e52a5fdee45587c44c887ef66972efb50190bcbe2f42f279e` |
| verify/response.py | 18125 | 2026-12-19T01:51:16Z | `30f4ea7801776a54cb0ef0d996b154baee8f8ee5bbabd7b4bd3035661637978a` |

No dotfiles or `__pycache__` appeared in the target. The Phase A read-only inputs (v1 `main.tex` `b2019eeb…`, v1 review `557b8bf7…`) are also unchanged.

## 11 · Recommendations to the author (optional, non-blocking)

1. **ES-1′.** Rename the slice distance η (§6) to some unused letter. Rename W(v,ℓ) and W_j (Thm 6) to, say, 𝒲. Write the phase point in S(z) as ζ_ph or similar. Rename ν_x, the free field F_f and v = ξ/ℓ. State α = γ in Thm 6, or write C^{3,γ}. Add these to the AUDIT notation table.
2. Optionally record the sharper exponents (η^{5/16}; h^{1/4} in Lemma 11). Nothing depends on them.

## 12 · Directory manifest

```
independent_audit_frontier_c_shot4_v2_20261218/
├── REVIEW_FRONTIER_C_SHOT4_V2.md      (this report)
├── TIMELINE_UTC.txt
├── hashes/   START_SHA256/STAT/TREE, END_SHA256/STAT/TREE, START_PHASE_A_INPUTS_SHA256,
│             BLIND_FREEZE_SHA256.txt
├── blind/    (read-only, frozen) BLIND_VERDICTS.md, NOTES_A01..A03, DIFF_v1_v2_main_tex.{diff,udiff},
│             scripts/{B1,L1,L2,L3,L4,E1}*.py, logs/*.log
├── unblinded/ UNBLIND_NOTES.md, replay_with_inputs.log, independent_build.log, pages_rebuilt.txt,
│             U1_pages_scope_crosscheck.{py,log}, py310_*.out, py310_sensitivity.txt,
│             blind_freeze_reverify.txt, replay_tree_files.txt, py315_shim/python3 (symlink)
└── replay/   frontier_c_fgr_and_crossing_v2/ (byte copy, 17 files) + 20 read-only input copies
```
