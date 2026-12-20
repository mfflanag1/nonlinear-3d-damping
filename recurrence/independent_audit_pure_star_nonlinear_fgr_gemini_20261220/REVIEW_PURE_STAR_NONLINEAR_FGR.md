# Independent Blind Hostile Cross-Model Audit Report: `recurrence/pure_star_nonlinear_fgr_damping/`

- **Target Package:** `recurrence/pure_star_nonlinear_fgr_damping/` (*Frontier C / 11B: "Initial radiation loss and a moving resonance in a pure collisionless star"*, Codex analytic draft, 19 December 2026)
- **Independent Auditor:** Gemini (3rd independent model family auditing Codex)
- **Audit Directory:** `recurrence/independent_audit_pure_star_nonlinear_fgr_gemini_20261220/`
- **Protocol:** Strict Blind Hostile Two-Phase Audit (Phase A blind TeX-only audit + independent blind Python symbolic/numerical checks + cryptographic blind freeze -> Phase B unblinded docs/diagnostics/pinned-inputs inspection + isolated full replay + byte-identical PDF `cmp` -> END hash/stat invariance verification)
- **Isolation Attestation:** Target directory and all sibling directories remained **100% read-only** throughout (cryptographically proven below); **zero** git commands executed; **zero** shared registry or handoff mutations; **zero** `/tmp` files written (`TMPDIR` pinned inside the audit directory, scripts written directly via file API, zero shell heredocs).

---

## 1. Executive Verdict & Explicit Severity Counts (Blind & Final)

Conditioned on the explicitly declared provisional external inputs pinned in `verify/INPUTS.sha256` (`\cite{cross}` = Release 45 / `frontier_c_fgr_and_crossing_v2`, `\cite{out}` = Release 50 / `frontier_c_outgoing_and_fgr_v2`) and Pfaffelmoser (`\cite{pf}`), with `\cite{sign}` (Release 42) explicitly unused in any proof:

| Severity Code | Meaning | Phase A Blind Count | Phase B Final Count | Delta (Final − Blind) |
|---|---|---:|---:|---:|
| **F** | Fatal error (mathematical falsehood, counterexample, unfixable error) | **0** | **0** | `0` |
| **SG** | Serious gap (missing major theorem/step, broken proof chain) | **0** | **0** | `0` |
| **LRG** | Local rigor gap (technical step, domain/regularity hypothesis, or edge case omitted; locally fixable in 1–3 sentences) | **8** | **6** | `-2` |
| **FS** | Framing slip (minor mismatch between title/abstract/prose and theorem hypotheses) | **2** | **2** | `0` |
| **ES** | Editorial / notation / citation slip (sign/factor slip in a vanishing term, convention omission, symbol overloading, missing explicit citation, draft prose) | **8** | **9** | `+1` |

- **Overall Mathematical Verdict:** **PASS WITH MINOR LOCAL RIGOR & EDITORIAL REVISIONS (0 F, 0 SG, 6 LRG, 2 FS, 9 ES).**
- **Mechanical Replay & Packaging Verdict:** **PASS 100%** (18/18 closed package hashes, 7/7 pinned read-only input hashes, verbatim contract line 3 in `paper/main.tex` and `STATUS.md`, 17/17 pending receipt evidence hashes, byte-identical `exact.log` & `numeric.log` with active failing controls, **0 final TeX warnings**, **byte-identical 19-page PDF** verified via both `replay.py` and standalone POSIX `cmp -s`, 11 ordered result labels & 33 labeled equations, 19/19 rendered pages non-blank).
- **Rung 7 Overclaiming Verdict:** **ZERO OVERCLAIMING.** The manuscript Abstract, Section 1, Proposition 11, Section 10 (*"Rung 7 remains open."*), `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json` accurately scope every theorem, explicitly separate toy diagnostics from stellar proofs, disclose provisional inputs and pending v6 sign certification, and unequivocally leave nonlinear damping on $\varepsilon^{-2}$, logarithmic cost divergence, and Rung 7 open.

---

## 2. Full Result-by-Result Audit Table (All 11 Results, 10 Sections, 33 Labeled Equations)

| # | Result / Section | TeX Location | Pages | Labeled Eqs Verified | Blind Phase A | Final Phase B | Final Findings |
|---|---|---|---|---|---|---|---|
| 0 | Abstract & Sec. 1 (`intro`): VP system, frequency bounds, provisional inputs | `paper/main.tex:30–106` | pp. 1–2 | unnumbered VP & frequency bounds | PASS (FS/ES) | **PASS (FS/ES)** | FS-2, ES-8 |
| 1 | Sec. 2 (`amp:section`): Mode projection, operators, profiles, $\Gamma$ normalization | `paper/amplitude.tex:1–150` | pp. 2–3 | (2.1) `amp:mode` – (2.6) `amp:normalization` | PASS (LRG/ES) | **PASS (LRG/ES)** | LRG-1, ES-3, ES-7 |
| 2 | **Proposition 1** (`amp:reciprocal`): Reciprocal coupling | `paper/amplitude.tex:152–184` | p. 4 | (3.1) `amp:reciprocity`, (3.2) `amp:flux` | PASS | **PASS** | ES-3, ES-7 |
| 3 | **Lemma 2** (`amp:primitive`): Oscillatory primitives | `paper/amplitude.tex:208–268` | pp. 4–5 | (3.3) `amp:profiles2`, (3.4) `amp:adjoint` | PASS | **PASS** | ES-3 |
| 4 | **Theorem 3** (`amp:law`): Exact scalar law with a measured remainder | `paper/amplitude.tex:270–325` | p. 5 | (3.5) `amp:split`, (3.6) `amp:error` | PASS | **PASS** | ES-3, ES-7 |
| 5 | **Corollary 4** (`amp:window`): A criterion for a growing observation window | `paper/amplitude.tex:327–354` | p. 6 | (3.7) `amp:endpoint` | PASS (ES) | **PASS (ES)** | ES-2, ES-3 |
| 6 | **Proposition 5** (`ac`): Absolutely continuous radiation (+ static decomposition) | `paper/spectrum.tex:1–135` | pp. 6–7 | (4.1) `quot` | PASS (LRG) | **PASS (LRG)** | LRG-2 (narrowed), LRG-3, ES-7 |
| 7 | **Theorem 6** (`meas`): Initial secular loss ($T = o(\varepsilon^{-2/7})$) | `paper/tracking.tex:1–329` | pp. 8–11 | (5.1) `can`, (5.2) `tracking`, (5.3) `poly`, (5.4) `radforce`, (5.5) `edge`, (5.6) `signededge`, (5.7) `edgeLip`, (5.8) `phys2`, (5.9) `ysize`, (5.10) `rem` | PASS (LRG/FS/ES) | **PASS (LRG/FS/ES)** | LRG-5, LRG-6, FS-1, ES-2, ES-3, ES-4, ES-7 *(blind LRG-4 resolved by `\cite[\S6]{cross}`)* |
| 8 | **Theorem 7** (`failure`): Failure of uniform quadratic tracking ($c'/\varepsilon$) | `paper/layer.tex:1–146` | pp. 12–13 | (6.1) `bad`, (6.2) `layerlimit`, (6.3) `fastlimit` | PASS (LRG) | **PASS (ES)** | ES-9, ES-7 *(blind LRG-7 downgraded via `\cite[Thm. 1 & \S3]{cross}`)* |
| 9 | **Theorem 8** (`mean`): A signed error on two time scales ($\varepsilon, \varepsilon^2$) | `paper/layer.tex:148–260` | pp. 14–15 | (7.1) `ret`, (7.2) `caserr` | PASS (ES) | **PASS (ES)** | ES-6, ES-7 |
| 10 | **Proposition 9** (`history`): Retarded work at the damping time | `paper/layer.tex:262–355` | pp. 15–16 | (7.3) `env`, (7.4) `envwork` | PASS (LRG/ES) | **PASS (ES)** | ES-1, ES-9 |
| 11 | **Proposition 10** (`criterion`): A scalar criterion through the damping scale | `paper/layer.tex:357–390` | p. 16 | (8.1) `log` | PASS | **PASS** | None |
| 12 | **Proposition 11** (`steady`): Steady contamination of the coordinate | `paper/layer.tex:392–519` | pp. 17–18 | (9.1) `central` | PASS (LRG/ES) | **PASS (LRG/ES)** | LRG-8, ES-4, ES-5, ES-7 |
| 13 | Sec. 10 (`decision`): The seven checks & Bibliography | `paper/main.tex:112–149` | p. 19 | `\eqref{can}` | PASS (0 Rung 7 overclaim) | **PASS (0 Rung 7 overclaim)** | ES-8 |

*All 54 TeX labels (10 sections + 11 numbered results + 33 labeled equations), 20 `\ref`, 70 `\eqref`, and 18 `\cite` resolve cleanly with zero duplicates and zero unused bibitems.*

---

## 3. Blind-vs-Unblinded Diff (Phase A -> Phase B)

Phase A blind verdicts were cryptographically frozen in `blind/BLIND_VERDICTS.md` (`sha256: e54093971726206cc64d30eacd41ee97517bc30d2da24edf100861781f2d615a`) at `2026-12-20T19:51:32Z` before opening any non-`paper/*.tex` file. Unblinding `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, and the pinned predecessor inputs in `verify/INPUTS.sha256` produced exactly **three** status updates and **one** independent corroboration:

1. **Blind LRG-4 (`tracking.tex:60–78`) -> RESOLVED (`LRG` -> `0`):**
   - *Blind concern:* Separated turns with $a \ge \delta > 0$ and $b$ crossing $R_*^2$ need regularity of $Q_1(0) = 2(E-U_0(\sqrt a))/b$, and the central limit $(E, J^2)=(U_0(0), 0)$ needs concavity $L''(0) < 0$ for the analytic square-root coordinate.
   - *Phase B resolution:* Inspecting the pinned input `\cite[\S6]{cross}` (`frontier_c_fgr_and_crossing_v2/paper/main.tex:658, 671–689`) confirmed both are explicitly proved there: $y \in C^{4,\gamma}$ through the surface (so $Q_1(0) = 2(U_0(\sqrt b)-U_0(\sqrt a))/(b-a)$ is $C^{4,\gamma}$ in separated $(a,b)$) and the analytic square-root coordinate $\xi$ at the concave maximum $s_0(u)$ is explicitly constructed through the central limit.
2. **Blind LRG-7 (`layer.tex:28–30, 306–308`) -> DOWNGRADED TO ES-9 (`LRG` -> `ES`):**
   - *Blind concern:* Connectedness of $\{\Omega = \lambda\}$ (needed in Theorem 7 so real analyticity + $\Omega_E|_J|_{a=0} < 0$ excludes $\Omega_E|_J \equiv 0$ on the support of $r_*$, and used in Proposition 9 via *"their two limiting endpoints are null"*) was asserted without proof or explicit citation.
   - *Phase B resolution:* Pinned input `\cite[Theorem 1 and \S3]{cross}` (`frontier_c_fgr_and_crossing_v2/paper/main.tex:220, 549–553`) already proves $\mathcal T_a > 0, \mathcal T_b > 0$ everywhere and deduces that the full level $\{\Omega = \lambda\}$ is a single connected arc from $a=0$ to $a=b$ strictly below $E=E_0$. Thus the gap reduces to an omitted explicit citation (`ES-9`).
3. **Blind LRG-2 (`spectrum.tex:68–73, 98–106`) -> NARROWED, REMAINS LRG (`LRG` -> `LRG`):**
   - *Phase B update:* The second clause of blind LRG-2 (the $l=0$ zero-extension preserving uniform Hölder regularity of $w L F_1 \overline{G_1}/|\Omega_b|$ for $K_{\xi+i\eta} \to K_{\xi+i0}$) is explicitly proved in pinned input `\cite[\S8]{out}` (`frontier_c_outgoing_and_fgr_v2/paper/main.tex:1251–1256`). However, the first clause — inserting a smooth frequency cutoff $\chi(\Omega)$ on the dense test vector's first harmonic $g_1$ near the enlarged strip ends in `spectrum.tex:98–106` — belongs to the new proof of Proposition 5 and remains a genuine LRG.
4. **Corroboration of Blind FS-2 (`main.tex:48–50`) and LRG-1 (`amplitude.tex:34–36`):**
   - `STATUS.md:16` explicitly describes Proposition 9 as holding *"with bounded initial value and total variation in the stated $C^1$ class"*, independently confirming that the Abstract (`main.tex:48–50`) slightly overstates Proposition 9 by dropping *"$C^1$"*.
   - Pinned input `\cite[\S9]{out}` (`frontier_c_outgoing_and_fgr_v2/paper/main.tex:1516–1523`) also treats $-D\mathcal K$ as a bounded perturbation on $\operatorname{Dom}(D)$ without writing the one-line $C_c^\infty$-closure check $\Pi\mathcal K(H_0)\subset\operatorname{Dom}(D)$, confirming **LRG-1**.
   - Pinned input `\cite[\S9, Theorem 11]{out}` (`lines 1554–1569`) matches the resolvent compression and $Z_\xi$ estimate `O(\xi^\sigma)` ($0 < \sigma < k-1$) used in `layer.tex:55–61` verbatim.
   - No new F, SG, LRG, FS, or ES defects were found in `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `verify/exact.py`, `verify/numeric.py`, or `verify/replay.py`.

---

## 4. Final Itemized Findings & Concrete Local Fixes

### Fatal Errors (F): 0
None.

### Serious Gaps (SG): 0
None (conditioned on the explicitly declared provisional inputs `\cite{cross,out}`).

### Final Local Rigor Gaps (LRG): 6 (All Locally Fixable in 1–3 Sentences)

1. **LRG-1 (`paper/amplitude.tex:34–36` — Operator domain $\operatorname{Dom}(-D(1+\Pi\mathcal K)) = \operatorname{Dom}(D)$):**
   Showing $\operatorname{Dom}(-D(1+\Pi\mathcal K)) = \operatorname{Dom}(D)$ requires verifying $\Pi\mathcal K(H_0) \subset \operatorname{Dom}(D)$, not only a formal bound on $D\mathcal K$.
   *Fix:* Approximate $V \in X$ by radial $V_n \in C_c^\infty(\mathbb R^3)$; then $\Pi V_n \to \Pi V$ and $D(\Pi V_n) = v\cdot\nabla V_n \to v\cdot\nabla V$ in $H_0$ via $\|DV\|_w^2 = \int\rho_0|\nabla V|^2\,dx \le C\|V\|_X^2$, so closedness of $D$ yields $\Pi\mathcal K(H_0)\subset\operatorname{Dom}(D)$.

2. **LRG-2 (`paper/spectrum.tex:98–106` — Frequency cutoff on $g_1$ in Prop.~\ref{ac}):**
   A dense test vector $g$ compactly supported in regular label charts $\{0<a<b, E<E_0\}$ can have first harmonic $g_1$ crossing the endpoints of the enlarged frequency strip around $\lambda$. Subtracting the value at $\xi$ requires splitting $g_1 = \chi(\Omega) g_1 + (1-\chi(\Omega)) g_1$ with a smooth cutoff $\chi$ supported inside the enlarged strip and equal to $1$ on a neighborhood of the compact subinterval away from $\lambda$, bounding the exterior piece directly.
   *Fix:* Add one sentence performing this smooth frequency split.

3. **LRG-3 (`paper/spectrum.tex:7–10, 108–115` — "has absolutely continuous spectrum" vs. "purely absolutely continuous"):**
   The proof establishes ${\bf 1}_N(\mathfrak A)=0$ for every Lebesgue null set $N\subset I_\lambda\setminus\{\lambda\}$ (absence of singular spectrum), without explicitly citing Weyl's essential spectrum theorem (via compactness of $D\mathcal K$) to guarantee $I_\lambda \subset \sigma_{\rm ac}(\mathfrak A)$ when $\Gamma = 0$.
   *Fix:* State *"purely absolutely continuous spectrum"* or note $\sigma_{\rm ess}(\mathfrak A) = \sigma_{\rm ess}(-iD) \supset I_\lambda$ by compactness of $D\mathcal K$.

4. **LRG-5 (`paper/tracking.tex:96–101, 263–274` — Continuity hypothesis for $\|B_{\rm f} u\|_{C^1}$ and domain/application to $\mathcal N(Y)$):**
   `line 96` writes $\|B_{\rm f} u\|_{C^1(K_2)} \le C\|u\|_\infty$ without stating $u$ continuous (required for $U_{wu}\in C^2(\mathbb R^3)$ at $r=0$, satisfied in all uses); and `lines 263–267` bound $\|\nabla(U-\varepsilon U_1)\|_{C^1}$ and $\|\nabla(U-\varepsilon U_1)\|_{H^1}$ (needed on $K_2$) for the unweighted density $\int \mathcal N(Y)\,dv$ while citing *"the two field estimates"* stated for $B_{\rm f} u = -DU_{wu}$.
   *Fix:* State the radial $C^1/H^1$ bounds on $\mathbb R^3$ directly for $\nabla U_\rho$ of continuous radial densities $\rho$ supported in the spatial projection of $K_1$.

5. **LRG-6 (`paper/tracking.tex:134–177, 290, 317` — Domain/extension of $Z$ in \eqref{signededge} and exterior vanishing in \eqref{edgeLip}):**
   In \eqref{signededge}, $Z$ is given on $K_2$ while integration runs over all $v$ (requires $\varepsilon\|Z\|_{\infty,K_2} < d$, extension outside $K_2$, and dependence of $C$ on $\|Z\|_{C^0_x C^1_v(K_2)}$). Applying \eqref{edgeLip} to $\mathcal N(Y) - \mathcal N(\varepsilon Y_1)$ on `lines 290, 317` relies on exterior vanishing of both $\mathcal N(Y)$ and $\mathcal N(\varepsilon Y_1)$ outside $K_1$ (where $|Y|\le C_0\varepsilon$ is not asserted, only $\{E+Y<E_0\}\subset K_1$).
   *Fix:* State the extension/smallness in \eqref{signededge} and explicitly note exterior vanishing outside $K_1$ when applying \eqref{edgeLip}.

6. **LRG-8 (`paper/layer.tex:487–499` — Below-center extension of $g_2$ in Prop.~\ref{steady}):**
   Extending $g_2$ below $U_0(0)$ arbitrarily smoothly does NOT keep the density functional $\Phi(U,0) = C_0\int_U^{E_0}(E-U)^{1/2}g_1(E)\,dE + C_1 s_0(U)\int_U^{E_0}(E-U)^{3/2}g_2(E)\,dE$ identically zero for $U < U_0(0)$, so $\partial_\eta d_\eta(U)|_{\eta=0}$ would acquire a $b$-dependent piece for $U < U_0(0)$.
   *Fix:* Either extend $g_2$ to $[U_0(0)-\delta_0, E_0]$ specifically by the $j=1$ shifted Abel inversion of $-\tilde\rho_1(U)/s_0(U)$ across $U_0(0)$ (giving $\Phi(U,0)\equiv 0$ identically on the extended lower interval), or note that flatness at $U_0(0)$ makes any $b$-dependent contribution $O(\eta^\infty)$ on the physical band $[U_\eta(0), U_0(0)]$.

### Final Framing Slips (FS): 2

1. **FS-1 (`paper/tracking.tex:16, 31`):** Theorem~\ref{meas} is titled **[Initial secular loss]** and concludes *"The fraction of modal energy lost tends to zero"*, while only assuming compatibility (not $\Gamma > 0$); when $\Gamma = 0$, the theorem gives an $o(\varepsilon^4 T)$ bound rather than genuine secular loss.
2. **FS-2 (`paper/main.tex:48–50`):** The Abstract states *"for bounded variation of a complex source envelope"*, slightly overstating Proposition~\ref{history} (`layer.tex:267–276`), which assumes $D_1 \in C^1([0, c'], \mathbb C)$ (as properly noted in `STATUS.md:16`).

### Final Editorial / Notation / Citation Slips (ES): 9

1. **ES-1 (`paper/layer.tex:340–341`):** `$-i|D_t|^2\int C\overline d$` has flipped sign and omits $\lambda$; exact expression from \eqref{amp:reciprocity} is $+i\lambda|D_t|^2\int C\overline d$ (harmless since $\int C\overline d \in \mathbb R$ so its real part vanishes).
2. **ES-2 (`paper/amplitude.tex:329, 331, 338`; `paper/tracking.tex:29`):** Unstated convention that `\sim` means strict asymptotic equivalence ($f/g \to 1$), not comparability ($\asymp$); essential for Corollary~\ref{amp:window}.
3. **ES-3 (`paper/amplitude.tex:120, 44, 79, 153`; `paper/tracking.tex:2–3, 16`):** Standing compatibility hypothesis from Section 2 prose omitted from Section 3 theorem statements; space $\mathcal D$ used without formal definition; smallness of $\varepsilon > 0$ and $4d\le\eta$ implicit in Theorem~\ref{meas}.
4. **ES-4 (`paper/layer.tex:396`; `paper/tracking.tex:10`):** Ambiguous phrasing *"connected positive set up to deformation"* (the positive set is itself connected and diffeomorphic to $\{f_0>0\}$).
5. **ES-5 (`paper/layer.tex:433`):** Radial period written $T$ (*"The flight length $T/2$ is less than $\pi/\omega$"*) instead of $\mathcal T$.
6. **ES-6 (`paper/layer.tex:151, 164`):** Joint measurability in $(t,x,v)$ implicit in *"measurable family"*, and $s$-dependence of $B_\varepsilon$ omitted in the argument display of \eqref{caserr}.
7. **ES-7 (cross-section):** Heavy symbol overloading ($a$, $b$, $B_0$, $d$, $J$, $L$, $m$, $r/r'$, $Y$, $Z$, $\eta$).
8. **ES-8 (`paper/main.tex:105, 115, 147`):** Working-draft internal prose (`handoff/CODEX.md`, `04:09 UTC` checkpoint, *"pending v6 sign calculation"*, `verify/INPUTS.sha256`).
9. **ES-9 (`paper/layer.tex:28–30, 306–308`; downgraded from blind LRG-7):** Connectedness of the resonant level curve $\{\Omega=\lambda\}$ from $a=0$ to $a=b$ (and its two limiting endpoints) is already proved in `\cite[Theorem 1 and \S3]{cross}` (`frontier_c_fgr_and_crossing_v2/paper/main.tex:220, 549–553`), but `layer.tex:28` omits an explicit citation to Theorem 1 / turn monotonicity for connectedness.

---

## 5. Independent Blind Python Verification Summary (Phase A)

All blind verification scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir, matrix sizes $\le 1200$, total runtime $< 16$ s):

| Script | Log | Independent Checks Performed & Key Quantitative Outcomes |
|---|---|---|
| `scripts/blind_check_lane_emden_orbits.py` | `logs/02_blind_lane_emden.log` (1.81 s) | Solved Lane–Emden ODE for $k=1$ ($R_*=5.3552754590, M=2.1871995655, E_0=-0.4084196195$) and $k=1+10^{-4}$ ($R_*=5.3555188002, M=2.1871608762, E_0=-0.4083938378$); verified $E_{\rm circ}(R_*)-E_0 = +0.20420 > 0$, $r_{\rm circ}(E_0)/R_* = 0.5539 < 1$, $\Omega_{\rm circ}^2$ strictly decreasing from $4/3$ to $0.12639$, boundary $\Omega^2 \in [0.10025, 0.12639] \subset (97/1000, 71/500)$, resonant arc strict interior binding ($\max(E-E_0)\le -0.152$), $\Omega_b<0$, $E_b>0$, twist $\Omega_E|_J \in [-1.067, -0.924]$ strictly negative everywhere, and exact one-period inversion+rotation flow formula vs 3D `DOP853` ODE (max error $2.7\times 10^{-12}$ for $k=1+10^{-4}$ including radial orbit $a=0$). |
| `scripts/blind_check_edge_and_algebra.py` | `logs/03_blind_edge_algebra.log` (0.30 s) | Verified Prop. 11 $j=1$ Abel inversion on Lane–Emden ($\rho_1(0)=7.4\times 10^{-16}$, relative density cancellation $1.64\times 10^{-5}$ on 800-point grid); discrete spectral model ($N=402$ with invisible atom at $\pm\lambda$) checking Prop. 1 flux identity ($\le 4.4\times 10^{-16}$), Lemma 2 $G_2$ ODE & $P_\lambda G_2$ formula ($1.26\times 10^{-17}$), Prop. 9 pointwise work identity ($4.16\times 10^{-17}$), and Prop. 10 scalar ODE criterion \eqref{log}. |
| `scripts/blind_check_edge_and_sympy.py` | `logs/04_blind_edge_prop9.log` (0.15 s) | Zero-warning log-substituted quadrature confirming \eqref{edge} ($\varepsilon^{k+1}$) and \eqref{signededge} ($\varepsilon^{k+3/2}$) across interior, near-surface, exact-surface, and exterior positions for $Z>0$ and $Z<0$ at $k\in\{1+10^{-4}, 1.2\}$ (exact surface $a_x=0, Z<0$ saturates slope $2.493$ vs $2.500$ and $2.692$ vs $2.700$); high-precision Prop. 9 convergence ($N=2402$, $\beta=0.02, 0.005, 0.002$: rel. error $0.110 \to 0.030 \to 0.012$); Thm. 8 pointwise convexity check over $10^5$ random samples (max violation $2.22\times 10^{-16}$). |
| `scripts/blind_check_symbolic.py` | `logs/05_blind_symbolic_refs.log` (13 s) | SymPy exact-zero verification of $(D-i\omega)S=h$, $f_1=\{S,f_0\}$, $(D-i\lambda)C=\{f_1,h\}-wDB$, $DC_0=\{f_1+\bar f_1,h\}-wDB_0$, initial cancellation in \eqref{phys2}, $(D^2+\omega^2)S_o=Dh$, $s+(2u/3)s'=c_1$, Abel $\beta$-integral $=\pi$; static TeX label/ref/eqref/cite audit (54 labels, 0 missing, 0 duplicates, 0 unused bibitems). |
| `scripts/blind_check_thm3_thm6_thm7.py` | `logs/06_blind_thm3_thm6_thm7.log` (0.51 s) | SymPy proof that $\alpha=2/7$ is the exact threshold of $B_T=o(\varepsilon^2)$ in Thm. 6 with all other bootstrap inequalities strictly positive at $\alpha=2/7$; Thm. 3 exact normal-form ODE $I'=-2\Gamma I^2+\mathcal E$ numerical verification (max error $4.76\times 10^{-14}$); SymPy exact-zero check of Thm. 7 Laplace transform $\mathcal L_s[V](\eta)=-\lambda r_*/(\eta(x'-i\eta))$ and $\partial_{x'}V(s,a,0)=-\lambda r_* s^2/2$. |

---

## 6. Phase B Isolated Replay Verification Summary

Executed via `scripts/run_isolated_replay.py` (`logs/08_isolated_replay.log`, 5 s total) inside `replay/` mirroring `pure_star_nonlinear_fgr_damping/` and all 7 read-only inputs from `verify/INPUTS.sha256` with zero writes outside the audit directory:

- **Command:** `sh verify/reproduce.sh --with-inputs` -> **EXIT 0**
  - `Checked 18 package hashes and closed inventory.` (19 files total including `PACKAGE.sha256`, zero symlinks, only `paper/` and `verify/` subdirs)
  - `Checked 7 read-only inputs and the full contract line.` (exact line 3 of `../angle_time/notes/CONTRACT.md` verified verbatim in both `paper/main.tex` and `STATUS.md`)
  - `Checked pending receipt and all evidence hashes.` (`milestone.json`: `unfiled: true`, `base_revision: 0`, `review.status: pending`, 17/17 evidence SHA-256 digests match)
  - `Reproduced exact diagnostics and controls.` (`verify/exact.py` under `python3 -I -B -W error`, byte-identical to `verify/exact.log`, active failing controls verified)
  - `Reproduced numeric diagnostics and controls.` (`verify/numeric.py` under `python3 -I -B -W error`, byte-identical to `verify/numeric.log`, active failing controls verified)
  - `Pages: 19`, `Page size: 612 x 792 pts (letter)`, `Clean final TeX log.`
  - `Byte-identical PDF. Rendered 19 pages. Checked 11 results, 33 labeled equations.`
- **Standalone Build + POSIX `cmp` Check:**
  - `sh verify/build.sh "$PWD/.build"` -> **EXIT 0**, `FINAL_TEX_WARNING_COUNT=0` (zero warnings, zero underfull/overfull boxes, zero missing characters, zero undefined references)
  - `cmp -s replay/pure_star_nonlinear_fgr_damping/.build/main.pdf <target>/paper/main.pdf` -> **EXIT 0 (byte-identical)**

---

## 7. UTC Timeline

| UTC Timestamp | Milestone | Evidence Log / File |
|---|---|---|
| `2026-12-20T19:10:06Z` | **START pin:** SHA-256 and stat (type, mode, size, mtime_ns) of all 19 target files pinned; only `paper/*.tex` paths printed | `hashes/START_SHA256.txt`, `hashes/START_STAT.txt`, `logs/01_start_pin.log` |
| `2026-12-20T19:10Z–19:49Z` | **Phase A (Strictly Blind):** Read every line of all 5 `paper/*.tex` files (1,486 lines); ran 5 independent blind Python symbolic/numerical scripts; completed 2 independent blind hostile referee subagent audits (Secs. 1–5 & Secs. 6–10) | `scripts/blind_*.py`, `logs/02_*.log`–`logs/06_*.log` |
| `2026-12-20T19:51:32Z` | **Phase A Blind Freeze:** Wrote `blind/BLIND_VERDICTS.md` (`0 F, 0 SG, 8 LRG, 2 FS, 8 ES`) and froze SHA-256 digests BEFORE opening any non-TeX file | `blind/BLIND_VERDICTS.md`, `hashes/BLIND_FREEZE_SHA256.txt`, `logs/07_blind_freeze.log` |
| `2026-12-20T19:51Z–19:53Z` | **Phase B (Unblinded):** Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`, and pinned inputs in `verify/INPUTS.sha256`; ran isolated replay (`sh verify/reproduce.sh --with-inputs`, standalone `build.sh`, `cmp -s`) and interface verification | `logs/08_isolated_replay.log`, `logs/09_unblinded_inputs.log` |
| `2026-12-20T19:53:50Z` | **END pin & Invariance Proof:** Re-pinned SHA-256 and stat of all 19 target files; verified 100% byte-for-byte identity with START via Python and POSIX `cmp -s` | `hashes/END_SHA256.txt`, `hashes/END_STAT.txt`, `logs/10_end_pin.log`, `logs/11_invariance_digests.log` |

---

## 8. Cryptographic Hash & Stat Invariance Proof

All 19 files in `recurrence/pure_star_nonlinear_fgr_damping/` were verified 100% invariant in content (SHA-256) and filesystem metadata (`type`, `mode`, `size`, `mtime_ns`) between `2026-12-20T19:10:06Z` (START) and `2026-12-20T19:53:50Z` (END):

```text
START_SHA256.txt  e31841739062594ad8a2d350fa28e3292325018d8b865ca5dce2a2e388761ad3
END_SHA256.txt    e31841739062594ad8a2d350fa28e3292325018d8b865ca5dce2a2e388761ad3  [MATCH]

START_STAT.txt    29c6df97618b960861c3e7df827cc77056ae2101be50abc3f07dfb05fd9077c6
END_STAT.txt      29c6df97618b960861c3e7df827cc77056ae2101be50abc3f07dfb05fd9077c6  [MATCH]

BLIND_FREEZE_SHA256.txt  bde1bb92c52c3e25680362a7a1f62ab9131d34dea71b115da252eae6d31785af
blind/BLIND_VERDICTS.md  e54093971726206cc64d30eacd41ee97517bc30d2da24edf100861781f2d615a  [UNCHANGED SINCE 19:51:32Z]
```

Full 19-file target SHA-256 inventory (identical at START and END):

```text
7d515adf4717b5c5c879dd30f25d4dfb3b17bd1ae443d949ac97ad1c14a6adfd  HANDOFF.md
18a1c48ea8dfd39173ea105b4f7e1ca24b8589aae49388d31ad767af8d26fa05  PACKAGE.sha256
8ef2386017a842071cf9c31729f0b91b30fc59555992f5144a7c754a9049cc32  STATUS.md
73bb9d27e0e41b42120d3370c5a56ff758a4dd0a008c4c15480728a67c490b3c  milestone.json
e7df2ca5aff4e0c967726878dedf2082191bbaa481f0851cdf5fea7e93927f09  paper/amplitude.tex
dd19a6b21da0a7bcee97c40527ed4a3f302b368c76e40c71c36ea325d6b20aa0  paper/layer.tex
cfb651ef04a181a4372bf0a7d0d755a0e9602cfa0bf392df6bdcfb19596bebdb  paper/main.pdf
922644e8b46768e645854bcb768fb01c68ab0b31fe729609b08de2ec73f49fbf  paper/main.tex
d251c8a2e6c07d4ec85c4951728c7698e3cf7ff10c67ac1b0e0b3ca70a06c6c8  paper/spectrum.tex
26d0da02498075e971c10ec48c80f839f81b9b8eb43dc170682409932c412d9d  paper/tracking.tex
24595d9db44dc3711dfd9098871ef5db267d3eb993e676b929271c149fd33c5c  verify/AUDIT.md
8212061566c9cfe9ab843071cbcc6ca150acd6bc820f97e19422d159ed0469f3  verify/INPUTS.sha256
b1055a6cb29e14ead63c90ca5d5f16683159e81b86ffea68472494da327bced2  verify/build.sh
f7b77b51ad53206bb9151a620f16714868583d51ad191a492eab1542f005b72b  verify/exact.log
dfeec74bfbea9ae116f254cb6a6b928c1ec2c121ba553c22deb9546798c7b061  verify/exact.py
e1ca555fb45fc0b3357f20c90250ec271a39e951f3a366ff6ffe0053a471d3c5  verify/numeric.log
93e4ab2681f20b40a5dde8788f2bfbb01644280e9e7a29d4cccfb76b15ee66c6  verify/numeric.py
b0ab60e9e879bf2dd75c87d9cee111b368e4c3073bc5ceb9caca85eaea5f5f0b  verify/replay.py
b3430d608321043e7029fc9333826693c96ee2a6507a26274c378d96d2e7edb8  verify/reproduce.sh
```
