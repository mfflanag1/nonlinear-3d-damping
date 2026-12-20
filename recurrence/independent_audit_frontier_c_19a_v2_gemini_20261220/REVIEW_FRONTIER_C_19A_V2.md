# REVIEW — Frontier C · `19A v2` (`frontier_c_vrr_nutation_and_alltime_lift_v2`)

**Strict blind hostile closure audit (3rd independent model family: Gemini Neon XHigh auditing Codex; closing Opus 5.5's v1 audit).**

- **Target (read-only throughout):** `recurrence/frontier_c_vrr_nutation_and_alltime_lift_v2/` (24 files; 9 TeX sources, 1,955 lines, 25-page PDF)
- **Prior v1 audit cross-checked in Phase B:** `recurrence/independent_audit_frontier_c_19a_vrr_nutation_20261219/REVIEW_FRONTIER_C_19A_VRR_NUTATION.md` (`ef103c7b...a09f9`, Opus 5.5) and read-only diff against `recurrence/frontier_c_vrr_nutation_and_alltime_lift/` (`PACKAGE.sha256` `88e4e22e...a6a38`)
- **Audit window (UTC):** `2026-12-20T15:14:42Z` → `2026-12-20T16:30:41Z` (blind freeze `2026-12-20T16:28:18Z`)
- **Audit outputs:** strictly inside `recurrence/independent_audit_frontier_c_19a_v2_gemini_20261220/`
- **Isolation compliance:** ZERO git commands executed; ZERO shared registry/handoff edits; ZERO `/tmp` files written by audit commands (`TMPDIR` set inside audit dir, zero shell here-docs, all scripts written via file tool); target and all 10 sibling inputs 100% hash-, size-, mtime-, and mode-invariant.

---

## 1. Executive Verdict

**PASS — SPOTLESS `0 F / 0 SG / 0 LRG / 0 FS` (10 minor ES). READY FOR FLAGSHIP PRE-RELEASE.**

1. **All 13 numbered results (`Theorem 1`–`Corollary 13`) and all 26 labeled equations (`1.1`–`8.1`) hold under ruthless blind line-by-line verification**, corroborated by two independent strictly-blind referee passes and three fresh single-threaded blind Python symbolic/numerical verification suites.
2. **All 3 v1 LRGs and all 7 v1 ES from Opus 5.5's v1 audit are genuinely, substantively closed**, with **zero new regressions** introduced anywhere in the 1,380-line diff from v1 to v2.
3. **Genuine $SO(3)\times\mathbb R^3$ non-rigidity, no hidden mode exclusion, no Kepler equidistribution.** The rotating interior quadrupole is rigid by itself; non-rigidity arises from its exact relative orientation $\operatorname{tr}(S_\tau B)=\cos(2\tau)$ against the stationary exterior marker, with translations strictly controlled in Section 7.C via center-of-mass lock ($M_*|y|\lesssim E_{\rm fit}$) and Plancherel shift-undo ($\|\nabla^2 U_2\|_2 = 4\pi\|\rho_2\|_2 \le C$). Theorem 8 uses only the static Antonov gap (Lemma 2) plus a single finite-time free-orbit primitive (Lemma 9), with zero dynamic spectral or occupied mode-exclusion premises.
4. **Exact offline reproduction & tamper resistance.** `sh verify/reproduce.sh --with-inputs` in an isolated mirror exits `0` with `0` bytes stderr, closed SHA-256 chain (23 payload files + 22 receipt rows + 10 sibling inputs + verbatim contract line 3), `0` final TeX warnings / bad boxes / missing glyphs, byte-identical 25-page PDF (`cmp` exact match, SHA-256 `08c874f5c8b9735d00a041e99b14b938979e52c3e3cf2c4057279851a079e4c4`), and `7/7` hostile mutation tests verified (control passes; all 6 tampered copies rejected).
5. **Zero Rung 7 overclaiming.** `paper/main.tex`, the rendered PDF (enforced by `replay.py`), `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` all explicitly state **"Rung 7 remains open"** and transparently state the limits of Clauses 6–7.

---

## 2. Explicit Finding Counts (Blind & Final)

Rubric: **F** Fatal flaw · **SG** Serious/Substantial gap · **LRG** Local/Repairable gap · **FS** False/Misstated statement or formula slip · **ES** Editorial/Style/Minor exposition slip.

| Phase | F | SG | LRG | FS | ES | Notes |
|---|---:|---:|---:|---:|---:|---|
| **Phase A — Strictly Blind** (frozen `2026-12-20T16:28:18Z`) | **0** | **0** | **0** | **0** | **10** | Opened ONLY the 9 v2 `paper/*.tex` files (`blind/BLIND_VERDICTS.md`, SHA-256 `ae2c3682...7d83`) |
| **Phase B — Final** (post-unblinding & isolated replay) | **0** | **0** | **0** | **0** | **10** | 0 blind verdicts reversed; 0 new Phase B findings; all 3 v1 LRGs + 7 v1 ES closed |

---

## 3. Full Result-by-Result & Equation Verification Table

| # | Result (`label`) | Labeled Eqns | File (PDF pg) | Blind Verdict | Final Verdict | Independent Verification Evidence |
|---|---|---|---|---|---|---|
| 1 | **Theorem 1** (`th:train`, Repeated separation) | `(1.1)` `eq:gap`, `(1.2)` `eq:train` | `main.tex` (p. 1) | **PASS** | **PASS** | Hand audit + Section 7.C diagonalization (`h -> n -> delta`) + `SO(3) x R^3` translation removal (`blind_extra_checks.py` Plancherel shift-undo). Minor ES-1. |
| 2 | **Lemma 2** (`lem:static`, Static gap) | `(2.1)` `eq:static`, `(2.2)` `eq:polar`, `(2.3)` `eq:ell`, `(2.4)` `eq:vrr` | `planes.tex` (p. 2) | **PASS** | **PASS** | SymPy exact check of `ell=0` Hardy coeff `-(g_0'/a)'/g_0 = 3(U'/r+4pi rho)/(r^2 s^3)` & `ell>=2` IBP (`blind_symbolic_check.py`); numerical Lane-Emden `k=1.5,2,3` max `ell=0` ratio `0.7500 < 1` (`blind_numerical_check.py`). VRR sign `{L_1,L_2}=L_3` verified symbolically. Minor ES-2, ES-3. |
| 3 | **Lemma 3** (`lem:marker`, Exterior component) | `(3.1)` `eq:marker-density`, `(3.2)` `eq:marker-lap` | `reduced.tex` (p. 3) | **PASS** | **PASS** | SymPy exact verification of all 6 terms of `eq:marker-lap`, all 4 `T`-identities, commutation `(1-j)` sign, `W(d) = -sqrt(d) + O(d^{3/2})`, `W^{(4)}(d) = (15/16)d^{-7/2}` (`blind_symbolic_check.py`), exact symbolic compact support & `int g = 0` (`blind_extra_checks.py`), numerical `Delta Psi = 4pi int m dv` to `rel_err = 7.97e-7` & `P_2 = 1.526e4 > 0` (`blind_numerical_check.py`). |
| 4 | **Lemma 4** (`lem:gap`, Explicit shape test) | `(3.3)` `eq:marker-gap` | `reduced.tex` (p. 5) | **PASS** | **PASS** | SymPy exact `2/15` fourth-moment factor, `tr(S_tau B) = cos(2 tau)`, `|B|_F^2 = 2/3`, `|S_tau|_F^2 = 2`; BFGS optimization over `SO(3)` respects `c_0|cos 2tau - cos 2tau'|` (`blind_numerical_check.py`). Minor ES-4 (clarify "rotation-only `L^2` force distance"). |
| 5 | **Proposition 5** (`prop:rotor`, Periodic extended solution) | `(4.1)` `eq:rotor` | `rotor.tex` (p. 6) | **PASS** | **PASS** | SymPy exact check of great-circle `-1/2`, Green Wronskian `r^2(u'w - uw') = 1`, `[L_3, Q_tau] = -d_{az} Q_tau = +d_tau Q_tau`, exact VRR residual `= 0` (`blind_symbolic_check.py`); numerical 3-annulus Lane-Emden tests for `k=1.5,2,3` give `A_ext > 0`, `K_{33} < u_3 w_3`, exterior `v_out <= 3.47e-17` (`blind_numerical_check.py`). Minor ES-5. |
| 6 | **Lemma 6** (`lem:aux`, Approximation at fixed mass) | — | `auxiliary.tex` (p. 7) | **PASS** | **PASS** | Polynomial `rho_n(Y)` starting at `Y^3`, `C^2` convergence including center Hessian, complex-disk analyticity, exact mass scaling `a_n = M_tilde/M_*` verified numerically (`mass rel_err = 1.92e-12`, `blind_numerical_check.py`). Minor ES-6. |
| 7 | **Lemma 7** (`lem:apsis`, Apsidal sublevels & orbit coordinates) | `(5.1)` `eq:aux-flow`, `(5.2)` `eq:aux-sublevel`, `(5.3)` `eq:aux-period` | `auxiliary.tex` (p. 8) | **PASS** | **PASS** | SymPy exact `B''(y) = U'/(2r) + 2pi rho`, `(S, J^2)` Jacobian `-2 S_u S_b`, `int d ell/y = pi/sqrt(ub)` (`blind_symbolic_check.py`); 3D free-orbit integration confirms cycle formula `Phi^P z = -exp(+Gamma[L]_x) z` to `6.08e-12` (`blind_numerical_check.py`); Faà di Bruno implicit root bound `|D^m y| <= C_m h^{1-2m}` & analytic cover in `(sqrt u, sqrt b)` verified line-by-line. Minor ES-7. |
| 8 | **Theorem 8** (`th:prep`, Prepared comparison) | `(6.1)` `eq:profiles`, `(6.2)` `eq:prep`, `(6.3)` `eq:log`, `(6.4)` `eq:fenchel`, `(6.5)` `eq:init`, `(6.6)` `eq:defect`, `(6.7)` `eq:linearpart`, `(6.8)` `eq:trace`, `(6.9)` `eq:work` | `prepared.tex` (p. 10) | **PASS** | **PASS** | Full hand + dual-referee audit of `eq:log` (uniform to `r=0`), exact conservation of `E_delta`, Fenchel bound `eq:fenchel`, connected positivity (`nabla_z E != 0` on `{E=e_0}`), exterior mass `O(delta^{1/4})`, height-Casimir coercivity of `M`, exact linear cancellation to `int(e+pW)G_h`, zero-mode-exclusion-free Gronwall, and complete short-time velocity covering & kernel product for `eq:trace` and `eq:work`. |
| 9 | **Lemma 9** (`lem:primitive`, Averaging only the linear error) | — | `prepared.tex` (p. 11) | **PASS** | **PASS** | Cutoff `epsilon = h^4`, `b - u >= c sqrt(epsilon)`, smoothing `sigma = h^{L'}`, torus map omitting `s Delta`, explicit `C^1` cost `O(epsilon^{-5} sigma^{-1}) = O(h^{-A_0})`, azimuthal tail, resonant volume `O(h^{kappa C_2 - 2 C_1})`, geometric sums, `D Z_h = G - bar G_{L_0}` and `C^1` bound `O(h^{-C})` all verified exact. |
| 10 | **Proposition 10** (`prop:radial`, Radial initial labels) | `(7.1)` `eq:smooth`, `(7.2)` `eq:approx`, `(7.3)` `eq:tracesphere` (in §7 before §8) | `transfer.tex` (pp. 15–19) | **PASS** | **PASS** | Section 7.A self-contained proof of `eq:smooth`, Yudovich log-Lipschitz Picard iteration, `X_m` induction, `C^{1,beta}_y` label regularity; Section 7.B operator-norm convergence `b_n -> b_*`, `eq:tracesphere` via 3D Hardy, explicit `h^2`-strip cutoff Gronwall; Section 8 double Abel inversion, exact Alekseev nonlinear variation of constants, `d_E I_r = P/(2pi)`, `d_J I_r = -Delta/(2pi) -> -1/2`. |
| 11 | **Proposition 11** (`prop:radiallimit`, Averaged motion & bounded actions) | `(8.1)` `eq:radial-ode` | `radial.tex` (p. 20) | **PASS** | **PASS** | Seam matching `n = exp(sigma Gamma [L]_x) e_+` at `sigma = 1`, exact signs `D n = (Gamma/P) L x n` & `bar T = n x grad_n U_cal`, SymPy exact verification of `|n|^2`, `Y.n`, `I` conservation (`blind_symbolic_check.py`), primitive averaging without pointwise smallness of `q`, `kappa < min(1/4, zeta_1)`. |
| 12 | **Corollary 12** (`cor:libration`, Repeated action changes) | — | `radial.tex` (p. 21) | **PASS** | **PASS** | SymPy exact invariant circle `phi' = gamma_d y`, `y' = -alpha_d sin(2 phi)` (`blind_symbolic_check.py`); direct 3D perturbed radial orbit ODE integration at `delta = 1e-4` matches reduced libration ODE to `max|J/eps - |y|| = 0.0032` vs amplitude `0.7302` (`blind_numerical_check.py`). |
| 13 | **Corollary 13** (`cor:pure`, Interior data) | — | `interior.tex` (p. 22) | **PASS** | **PASS** | Pure star `B in C^4` verified for ALL `1 < k < 7/2` (`rho_* ~ (e_c-U)_+^{k+3/2} in C^2`); SymPy exact turn differential `d(2E xi - J^2)` canceling `b-u`; `d_{sqrt u} Delta = R_* sqrt(K(0)) Gamma > 0` at unique boundary pair `(0, R_*^2)`; logarithmic launch `ell = L^{-q}`, `mu = ell^{2/k}`, `d_log > max(1, 2(2-k)/k)`, `M(0) = O(ell^2)`, trace work `O_S(L^{1-q+o(1)}) = o(1)` for `q>1`; self-contained two-annulus excursion `dot V != X V`; conservation of `b(V,V)` giving uniform `||f(0)-f_*||_infty ~ delta`. Minor ES-8, ES-9, ES-10. |

All 26 labeled equations (`1.1, 1.2, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 3.3, 4.1, 5.1, 5.2, 5.3, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 7.1, 7.2, 7.3, 8.1`) verified intact and consistent.

---

## 4. Closure Audit of Opus 5.5's v1 Findings (3 LRGs + 7 ES)

Cross-checked via full read-only `diff -ru` (`logs/v1_vs_v2.diff`, 1,380 lines) between `frontier_c_vrr_nutation_and_alltime_lift` (v1) and `frontier_c_vrr_nutation_and_alltime_lift_v2` (v2):

| v1 ID | v1 Issue (Opus 5.5) | v2 Patch Verified in Diff & Blind Phase A | Status |
|---|---|---|---|
| **v1 LRG-1** | `transfer.tex` §7.A condensed `(7.1)` and VRR existence / `C^{1,beta}` label regularity as "adaptation of `[prior, §8]`". | Expanded from 65 lines to 170 fully self-contained lines: proves `(7.1)` from per-degree `H`-coercivity, Jensen, `P_ell(0)` & turning-strip split; proves Yudovich log-Lipschitz Picard iteration, `X_m` induction, and `C^{1,beta}_y` flow-variation ODE `dot Y = (d_omega b_a)Y + d_y b_a`. Zero reliance on `[prior, §8]`. | **GENUINELY CLOSED** |
| **v1 LRG-2** | `auxiliary.tex`, `prepared.tex`, `interior.tex` asserted "polynomial derivative cost off deleted strips" without derivation. | Lemma 7 (`auxiliary.tex` ll. 224–256) explicitly proves `|D_z^m J|`, `|D_z^m omega|`, torus-map `C_m h^{-m}`, and inductive Faà di Bruno implicit root bound `|D^m y| <= C_m h^{1-2m}`; Lemma 9 (`prepared.tex` ll. 87–148) tracks explicit `epsilon = h^4`, `sigma = h^{L'}`, `epsilon^{-1}`, `epsilon^{-3}`, `epsilon^{-5} sigma^{-1} = h^{-A_0}`, `C_1`, `C_2`, `L_0`; §6.D (`prepared.tex` ll. 380–395) sharpens `delta lambda^{-C}` to explicit `delta lambda^{-1}`; Corollary 13 (`interior.tex` ll. 56–73) explicitly proves `|D_z P| <= C epsilon^{-1}`, `|D_z^2 P| <= C(epsilon^{-3}+epsilon^{-2})`, `|p'| <= C(1+lambda^{k-2}) <= C lambda^{-1}`. | **GENUINELY CLOSED** |
| **v1 LRG-3** | `prepared.tex` §6.D covering argument for trace estimate `(6.8)` was condensed. | `prepared.tex` ll. 317–373 writes out the full log-Lipschitz bootstrap `|Delta X| <= 2 r d`, explicit velocity diameter `<= 4 R / a` (both `d >= b_0` and `d < b_0`), dyadic sum `<= C(b_0+a)^{-2}`, and the two spatial regions `|y-x(s)| <= D_0` and `R < |y-x(s)| <= 2R` with volume-preserving change of variables to time `t`. | **GENUINELY CLOSED** |
| **v1 ES-1** | "nutation" directory/brief vs rigid precession about `e_3`. | `main.tex` abstract, `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json` explicitly state rigid precession about `e_3` and relative orientation vs stationary exterior; `PACKAGE` constant removed from `replay.py`. | **GENUINELY CLOSED** |
| **v1 ES-2** | Symbol overloading (`b_0`, `M`, `d`, `W`, `l`). | `interior.tex` renames `d -> d_{log}`, `l -> ell`, `b_0 -> mu`, `M -> Xi_delta`; `prepared.tex` explicitly disambiguates `B, h, b`, and `W` vs `W_tau`. | **GENUINELY CLOSED** |
| **v1 ES-3** | Project-management contract line printed verbatim in `main.tex`. | Wrapped inside `\iffalse ... \fi` in `main.tex` (preserving offline contract check), replaced by clean mathematical prose, and `replay.py` l. 102 explicitly forbids `"target checkpoint"` and `"handoff/codex.md"` in rendered PDF text. | **GENUINELY CLOSED** |
| **v1 ES-4** | `transfer.tex` §7.B strip widths ("by `J dJ` measure" unstated for circular/energy edges). | `transfer.tex` ll. 215–227 explicitly removes `J < h`, `J_{circ}(E)^2 - J^2 < h^2`, and energy strips of width `h^2` at `U_*(0), e_c, e_b`, with exterior period bound via `B'' = M_*/(2r^3)` and `J dJ = (1/2) d(J^2)` yielding `O(h^2)` measure. | **GENUINELY CLOSED** |
| **v1 ES-5** | Subsection `8.1` collided with equation `(8.1)`; Lemma 4 said "By the lemma". | `\renewcommand{\thesubsection}{\thesection.\Alph{subsection}}` gives `§3.A, §6.A–D, §7.A–C, §8.A` (zero collision with `(8.1)`); `reduced.tex` l. 158 explicitly cites `Lemma~\ref{lem:marker}`. | **GENUINELY CLOSED** |
| **v1 ES-6** | `interior.tex` attributed excursion to `[prior, Corollary 15]` (which uses mode exclusion). | `interior.tex` ll. 122–124 rewritten to credit motivation to `[prior, Proposition 3]` and explicitly state independence from Corollary 15 and its mode-exclusion hypothesis. | **GENUINELY CLOSED** |
| **v1 ES-7** | `verify/exact.py` rotor checks evaluated algebraic tautology `(c-h)+(1-c/h)h`. | `verify/exact.py` ll. 95–142 replaced with genuine 5-indeterminate exact polynomial arithmetic over `Q[x, y, z, cos_t, sin_t]` computing `d_tau a_i` and `omega.(grad a_i x grad H)/J` independently, verifying all coefficients vanish and rejecting 3 genuine mutations (`reverse spin`, `drop odd term`, `omit 1/J`) on `S^2 x S^1`. | **GENUINELY CLOSED** |

**Bonus hardening verified in v2:** `milestone.json` converted from absolute paths to strict package-relative paths, `replay.py` validates exact membership/sorted ASCII manifests/exact 13 results + 26 equations/no rendered project metadata, `build.sh` requires an empty output directory, `reproduce.sh` pins single-threaded BLAS/OMP variables. **Zero regressions found.**

---

## 5. Remaining Editorial / Style Polish Notes (10 ES, Non-Blocking)

All 10 items are pure editorial/clarity suggestions frozen in `blind/BLIND_VERDICTS.md` (0 mathematical impact; 0 blocking items for pre-release):

1. **ES-1 (`main.tex` l. 77):** *"zero position and velocity moments"* → *"zero first position and velocity moments"*.
2. **ES-2 (`planes.tex` ll. 8, 23):** *"regular orbit"* appears before formal definition; Lemma 2 tacitly assumes real-valued `V`.
3. **ES-3 (`planes.tex` l. 33):** Qualify `u = U' > 0` for `r > 0`.
4. **ES-4 (`reduced.tex` l. 152):** *"the `L^2` force distance"* → *"the rotation-only `L^2` force distance"* (within §3.A *"Separation after independent rotations"*, immediately after `\eqref{eq:marker-gap}`; Section 7.C handles translations separately via center-of-mass lock).
5. **ES-5 (`rotor.tex` ll. 48, 61):** *"near small circles"* → *"near circular orbits of small eccentricity"*; subscript `i` in `a_i` ("interior") follows orbit index `i in {1,2,3}`.
6. **ES-6 (`auxiliary.tex` l. 17):** *"On every occupied energy interval"* → *"On its occupied energy interval"*.
7. **ES-7 (`auxiliary.tex` ll. 104, 113, 251):** Tacit restriction to `{E <= e_0}` on l. 104; brief note that `e_0 - E >= h` stays off the edge `r = R_n` and that the apocenter root of `x.v = 0` has `2E - B'(b) < 0`.
8. **ES-8 (`interior.tex` ll. 85–95):** Optional half-sentence noting `|int (g(0)-g^0(0)) B(0)| <= ||B(0)||_infty ||g(0)-g^0(0)||_1 = O(ell^2)` in `M(0)` (already immediate from l. 85) and absorption of `C_j` into `L^{d_{log} - q max(1, 2(2-k)/k)}` for `delta <= delta_j`.
9. **ES-9 (`interior.tex` ll. 142–147):** Optional half-sentence *"hence also a compact smooth submanifold of `H`"* making `H = S_2 oplus S_2^perp` explicit.
10. **ES-10 (`prepared.tex` ll. 8–12, 50/83/277; `transfer.tex` l. 63; `radial.tex` l. 21):** Minor local symbol reuse across sections (`h, b, epsilon, kappa`), softening *"smoothly"* on l. 8 to *"regularly"*, explicit *"for sufficiently small `delta > 0`"* in Props 10–11 & Cor 13, and strip width `min(L^{-1}, (r_+-r_-)/4)` for small `L`.

*(Adjudication of blind subagent candidates — recorded identically in `blind/BLIND_VERDICTS.md`: Subagent 1's candidate FS on `reduced.tex:152` was verified to be ES-4 because "force distance" is never the defined name of `d(F,G)` and §3.A explicitly treats rotation-only distance; Subagent 2's candidates on `interior.tex:85-95` and `142-147` were verified to be ES-8 and ES-9; Subagent 2's candidate on `interior.tex:44-54` was dismissed as already explicitly stated in `auxiliary.tex:180-191`.)*

---

## 6. Phase B Isolated Replay, PDF Identity & Hostile Mutation Suite

- **Isolated mirror:** Copied all 24 files of `frontier_c_vrr_nutation_and_alltime_lift_v2/` plus all 10 read-only sibling inputs into `replay/recurrence/` preserving exact relative paths.
- **`sh verify/reproduce.sh --with-inputs`** (`2026-12-20T16:29:34Z` → `16:29:40Z`, `logs/REPLAY_STDOUT.txt`):
  - **Exit code:** `0` | **Stderr:** `0` bytes
  - **Closed hash chain:** `PACKAGE.sha256` (23 payloads) + `milestone.json` (22 evidence rows) + `verify/INPUTS.sha256` (10 sibling inputs, matching pre-pin `95a2cf92...bc4c`) + verbatim contract line 3 verified.
  - **Diagnostics & controls:** `verify/exact.py` and `verify/numerical.py` matched `exact.log` and `numerical.log` byte-for-byte with empty stderr (all altered controls rejected).
  - **Clean builds one & two:** Both 3-pass builds produced identical 25-page PDFs and `build.log` reports.
- **Independent build & `cmp` PDF verification (`logs/INDEP_BUILD_STDOUT.txt`):**
  - Fresh `verify/build.sh` in `.build/`: **rc=0**, **0 bytes stderr**, **0 final TeX warnings / overfull / underfull / missing characters / undefined references**, **25 pages**.
  - `cmp .build/main.pdf target/paper/main.pdf`: **PASS (byte-identical)**, SHA-256 `08c874f5c8b9735d00a041e99b14b938979e52c3e3cf2c4057279851a079e4c4`.
- **Hostile mutation suite (`scripts/hostile_mutation_test.py`, `logs/HOSTILE_MUTATIONS.txt`):**

| Test Case | Expected | Observed | Verifier Message |
|---|---|---|---|
| `01_control` (unmutated mirror) | PASS (`rc=0`) | **PASS (`rc=0`)** | `PASS serial offline replay. Independent mathematical review is pending.` |
| `02_pdf_flip` (1-byte flip in `paper/main.pdf`) | REJECT | **REJECTED (`rc=1`)** | `FAIL paper/main.pdf` |
| `03_exact_log_edit` (append to `verify/exact.log`) | REJECT | **REJECTED (`rc=1`)** | `FAIL verify/exact.log` |
| `04_sibling_edit` (append to `CONTRACT.md`, `--with-inputs`) | REJECT | **REJECTED (`rc=1`)** | `FAIL ../angle_time/notes/CONTRACT.md` |
| `05_stray_file` (inject `stray.txt`) | REJECT | **REJECTED (`rc=1`)** | `FAIL inventory {'stray.txt'}` |
| `06_abs_receipt_path` (absolute path in `milestone.json`, repinned) | REJECT | **REJECTED (`rc=1`)** | `FAIL receipt evidence` |
| `07_scope_removed_repinned` (remove `"Rung 7 remains open"`, rebuild PDF & repin all hashes) | REJECT | **REJECTED (`rc=1`)** | `FAIL scope or unresolved references` |

---

## 7. UTC Timeline (`2026-12-20`)

| UTC Timestamp | Milestone |
|---|---|
| `15:14:42Z` | START SHA-256 and `stat` (mode, size, mtime) pinned for all 24 target files (`hashes/START_*`) |
| `15:15Z–15:38Z` | Phase A (strictly blind): read all 9 `paper/*.tex` (1,955 lines); coordinator + 2 parallel blind referee subagents verified all 13 results and 26 equations |
| `15:39Z–16:26Z` | Phase A (strictly blind): authored and ran 3 single-threaded blind Python verification scripts (`blind_symbolic_check.py`, `blind_numerical_check.py`, `blind_extra_checks.py`) — all PASS (`rc=0`) |
| **`16:28:18Z`** | **BLIND FREEZE:** wrote `blind/BLIND_VERDICTS.md` (`0 F / 0 SG / 0 LRG / 0 FS / 10 ES`) and froze `hashes/BLIND_FREEZE_SHA256.txt` (`c99e41dc...d5f6`) |
| `16:28:25Z` | Phase B unblinding: inspected `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`, Opus 5.5's v1 review, and `diff -ru` v1 vs v2 |
| `16:29:34Z–16:29:40Z` | Isolated replay `sh verify/reproduce.sh --with-inputs` (`rc=0`, 0 stderr) + independent `build.sh` + `cmp` PDF byte-identity |
| `16:30:02Z–16:30:13Z` | 7-case hostile mutation test suite (`7/7` verified) |
| `16:30:41Z` | END SHA-256 and `stat` pinned for all 24 target files & 10 sibling inputs; 100% invariance and blind-freeze immutability confirmed |

---

## 8. Hash & Stat Invariance Proof

| Check | Scope | Pin File A | Pin File B | Result | Aggregate SHA-256 |
|---|---|---|---|---|---|
| Target SHA-256 | 24 / 24 files | `hashes/START_SHA256.txt` | `hashes/END_SHA256.txt` | **`cmp` IDENTICAL** | `e21c082b9e4c2866de80dcd08837a7b1ef242d0a417e9c5ed53535eeb615ea14` |
| Target `stat` (mode, size, mtime) | 24 / 24 files | `hashes/START_STAT.txt` | `hashes/END_STAT.txt` | **`cmp` IDENTICAL** | `ff2254fde9abfe1ad78052680145e525f0eccd2ca06ec0521537c127f8a68718` |
| Sibling inputs SHA-256 | 10 / 10 files | `hashes/SIBLING_INPUTS_PRE_SHA256.txt` | `hashes/SIBLING_INPUTS_POST_SHA256.txt` | **`cmp` IDENTICAL** (also `== verify/INPUTS.sha256`) | `95a2cf927ec8b91ac53b3905d45011282fcf4cec3701064ef55143891348bc4c` |
| Sibling inputs `stat` | 10 / 10 files | `hashes/SIBLING_INPUTS_PRE_STAT.txt` | `hashes/SIBLING_INPUTS_POST_STAT.txt` | **`cmp` IDENTICAL** | verified (`rc=0`) |
| Blind freeze immutability | 7 / 7 blind files | `hashes/BLIND_FREEZE_SHA256.txt` | live files after Phase B | **`shasum -c` ALL OK** | `c99e41dcec966eb896441b07be04cfcde744d160a5060dc100b806464d0cd5f6` |

**Audit Artefacts (all strictly inside `recurrence/independent_audit_frontier_c_19a_v2_gemini_20261220/`):**
- `REVIEW_FRONTIER_C_19A_V2.md` (this final report)
- `blind/BLIND_VERDICTS.md`
- `hashes/` (`START_{SHA256,STAT,UTC}.txt`, `END_{SHA256,STAT,UTC}.txt`, `BLIND_FREEZE_{SHA256,UTC}.txt`, `SIBLING_INPUTS_{PRE,POST}_{SHA256,STAT}.txt`)
- `scripts/` (`blind_symbolic_check.py`, `blind_numerical_check.py`, `blind_extra_checks.py`, `hostile_mutation_test.py`)
- `logs/` (`blind_*_check.log`, `v1_vs_v2.diff`, `REPLAY_{START_UTC,END_UTC,STDOUT,STDERR}.txt`, `INDEP_BUILD_{STDOUT,STDERR}.txt`, `HOSTILE_MUTATIONS.txt`)
- `replay/` and `replay_neg/` (isolated verification mirrors)
