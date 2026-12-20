# STRICT BLIND HOSTILE CLOSURE AUDIT — FRONTIER C 15A v2 (GEMINI AUDITING CODEX)

- **Target package:** `recurrence/frontier_c_modulated_well_global_damping_v2/` ("Instantaneous stellar equilibria and longer forward damping intervals", 20 pp., 12 numbered results, 52 numbered equations, 66 labels, 7 cited items).
- **Auditor (3rd independent model family):** Google Gemini (independent hostile audit of Codex's surgical v2 package, cross-checked against Claude Opus 5.5's v1 audit).
- **Audit date:** 2026-12-20 UTC.
- **Audit directory (sole writable location):** `recurrence/independent_audit_15a_v2_gemini_20261220/`.
- **Protocol:** START hash/stat pin $\to$ Strict Blind Phase A (`paper/*.tex` ONLY + 2 read-only blind subagents + 3 fresh single-threaded blind Python verification scripts) $\to$ Cryptographic Blind Freeze (`hashes/BLIND_FREEZE_SHA256.txt`) $\to$ Unblinded Phase B (package docs, pinned predecessors, v1 surgical diff & closure check, isolated `sh verify/reproduce.sh --with-inputs` replay, independent 3-pass `pdflatex` build + `cmp`, overclaim scan) $\to$ END hash/stat invariance proof.

---

## 1. Executive Verdict & Finding Counts (Blind vs. Final)

**CLOSURE VERDICT: PASS — `0 F / 0 SG / 0 LRG / 0 FS` FINAL.**

1. **All 12 numbered results are mathematically sound** under the paper's explicitly disclosed premises. Every exponent, sign, factor of $2$ and $4\pi$, weak-derivative cancellation across the moving vacuum edge $E = e_c$, 3D convolution/Sobolev scaling, singular-weight integral, and scaling homology exponent was re-derived from first principles and independently checked both symbolically/rationally and numerically on the exact $k=2$ ($n = 7/2$) Lane–Emden polytrope.
2. **All 4 v1 audit items (`LRG-1`, `FS-1`, `ES-1`, `ES-2`) are cleanly and surgically closed with ZERO regressions.** A direct `difflib` check confirms all 12 numbered statement environments match v1 byte-for-byte, with only 5 targeted hunks in `paper/main.tex` and 1 in `paper/packet.tex`.
3. **Blind-to-final resolution is completely transparent:**
   - **Blind Phase A (frozen verbatim at `2026-12-20T06:37:37Z`):** `0 F / 0 SG / 1 LRG / 1 FS / 7 ES`.
   - **Final Unblinded Phase B:** **`0 F / 0 SG / 0 LRG / 0 FS / 9 ES`**.
   - Specifically, Blind **LRG-1** (whether $-\partial_\ell\Omega|_{r,w} \gtrsim 1$ in `packet.tex` L20–25 silently required the numerical paired period sign under unprobed Theorem 10's `(R)`-only premise) was **completely resolved** upon unblinding by reading the cited pinned predecessor `[cutoff, \S1 & \S3]` (`lag.tex` L53–60, `current.tex` L26–30, `tube.tex` L73–81): $2P''(s) = 4\pi\rho_* + m_*/r^3$ is strictly decreasing analytically everywhere on the band, so $P'''(s) < 0$ proves $-\Omega_a, -\Omega_c \gtrsim 1$ **purely analytically with zero numerical test** (whereas `[cutoff, \S2.2]`'s numerical period sign is for the fixed-energy derivative $T_\ell|_E < 0$, which `packet.tex` L25–26 explicitly distinguishes). Thus Blind LRG-1 downgrades to an expository suggestion (**ES-8**: mention $P'''<0$ inline when citing `[cutoff, \S3]`).
   - Blind **FS-1** (`main.tex` L101–102 `\le \delta^2` vs L106 "The strict tolerance gives open neighborhoods...") was confirmed against `[cutoff]` (`result.tex` L15–20) to be intentional English shorthand ("the strict [version of the] tolerance gives open neighborhoods"), not a wrong formula under the audit taxonomy, downgrading to **ES-9**.
4. **Package integrity, reproducibility, and scope honesty are 100% intact:**
   - Closed inventory: `17` target files (`16/16` `PACKAGE.sha256` hashes live-verified, `15/15` `milestone.json` evidence hashes verified, `unfiled: true`, `review.status: "pending"`).
   - `32/32` live predecessor SHA-256 pins in `verify/INPUTS.sha256` match; Contract line 3 is verbatim in `STATUS.md`, `HANDOFF.md`, and `paper/main.tex`.
   - Isolated `sh verify/reproduce.sh --with-inputs` in `replay/` exited `0` in 8 seconds: `54/54` paired diagnostics (`33` exact + `21` numerical) byte-identical to `verify/*.log`, `10/10` mutation controls (`M1`–`M10`) rejected for exact specified reasons, `0` final TeX warnings/bad boxes/missing characters, `20` pages verified in text and grayscale raster, and **byte-identical PDF** via `cmp` (`0973e9600ed2006f26a75e1e48bf9f264af73ce6d81e220b1e80a0a9139c13cb`) across both package builds AND our own independent 3-pass `pdflatex` build.
   - **Zero Rung 7 / C-POS-HIGH overclaiming** across all package documents and TeX sources.
   - **100% START = END target invariance** across all 17 files (SHA-256, size, `mtime_ns`, and mode).

### Explicit Severity Counts Table

| Audit Phase | F (Fatal) | SG (Serious Gap) | LRG (Local Repairable Gap) | FS (Formula/Formal Slip) | ES (Expository Suggestion) |
|---|---:|---:|---:|---:|---:|
| **Phase A — Strict Blind** (frozen `06:37:37Z`) | **0** | **0** | **1** | **1** | **7** |
| **Phase B — Final Unblinded** | **0** | **0** | **0** | **0** | **9** |

Taxonomy: **F** = false or unproved theorem with no straightforward repair; **SG** = major unproved step / missing essential hypothesis needing a new idea; **LRG** = genuine local gap or broken step with a local repair; **FS** = wrong formula or formal slip harmless to conclusions; **ES** = editorial, clarity, or presentation suggestion with no mathematical error.

---

## 2. Full Result-by-Result Verification Table (12/12 Numbered Results + Unnumbered Sections)

| # | Result (`\label`) | Location | Blind Verdict (Phase A) | Unblinded Cross-Check (Phase B) | Final Verdict |
|---|---|---|---|---|---|
| 1 | **Theorem 1** (`direct`): Direct forward interval $T = c\delta^{-1}\log(1/\delta)$ | `main.tex` L161–193; proof Sects. 3–5 (L449–1084) | **VERIFIED (conditional)**; 1 wording FS on L101/L106 | Exact rational margins (`17/20000`, `3/20000`, `1/375`) match `verify/exact.log`; v1 LRG-1 & FS-1 cleanly fixed; `STATUS.md` row & p. 2 anchor match. | **VERIFIED (conditional)** |
| 2 | **Lemma 2** (`mean`): Change of mean (chart-free) | `main.tex` L209–277 | **VERIFIED** | $W'' = \frac12(3P'/r+P'') > 0$ inside & outside $R_*$; exact $d/\sqrt{c_1}\cdot\sqrt{c_1}/d$ cancellation verified numerically down to $w_{\rm init}=10^{-4}$; `verify/numerical.py` checks consistent; p. 3 anchor matches. | **VERIFIED** |
| 3 | **Proposition 3** (`well`): Instantaneous equilibrium $P = U_{\Pi_P f}$ & variation | `main.tex` L279–374 | **VERIFIED** | Contraction identity $(\Pi_P-\Pi_Q)\varphi(E_Q)=-(1-\Pi_P)(p_{PQ}(P-Q))$, completeness in $\mathcal H$, $r_0^{2/3}$ split, upper Dini metric derivative in $\mathcal B$ verified; blind $k=2$ Picard solver confirms contraction $\approx 0.545 < 1$, $\lambda_{\max}(\mathcal M_0)=0.598 < 1$, $O(\delta^2)$ shift & $O(\delta^3+)$ expansion; p. 4 anchor matches. | **VERIFIED** |
| 4 | **Corollary 4** (`global`): One stopped bound ($\beta > 1$) for infinite time | `main.tex` L376–447 | **VERIFIED (conditional statement)**; ES-5 | Non-circular closure of contact & height stops (including backward vacuum comparison), uniform $e_\infty(y), I_\infty(y)$ ($j=0$ by monotone convergence), cluster-point uniqueness via Schwartz representation & weak limit of $\Pi_{P(t)}f(t)$ verified. `STATUS.md`/`HANDOFF.md` explicitly mark `\eqref{globaltest}` unproved; p. 5 anchor matches. | **VERIFIED (conditional statement)** |
| 5 | **Lemma 5** (`dynerror`): The term with $B'$ | `main.tex` L620–650 | **VERIFIED**; ES-4 | Duality of `\eqref{weighted}` + $a_1^{1/4}\le\sqrt r$; outer $T^{7/4}R^{-1/2}Q^{3/2}X^{1/2}=\delta^{2+1/8-3b/2-a/2}$ exact; inner residence $\int \mathbf 1_{r<R}|w|^2 dt\lesssim R$ along true paths gives $\delta^{2+1/8-2b} < \delta^{2+1/16-2b}$; matches `verify/exact.log`. | **VERIFIED** |
| 6 | **Lemma 6** (`high`): Discarding fine spatial scales in a free test | `main.tex` L652–682 | **VERIFIED**; ES-2 | $|m|>N$ via harmonic orthogonality + temporal projection gives $N^{-1/2}$; $1\le |m|\le N$ via $\partial_y a_1\ge 0, \partial_y c_1\ge 0, \partial_y(a_1+c_1)\asymp 1$, $-\partial_y\Omega\gtrsim 1$ (confirmed numerically $\ge 0.469$), and 3D translation $\|Z_{\rm hi}\|_{L^2_x}\lesssim\sigma\|Z\|_{\mathcal H}$ gives $\sigma N$. | **VERIFIED** |
| 7 | **Lemma 7** (`static`): Two static derivatives | `main.tex` L684–829 | **VERIFIED** | Exact $\pm B_0 F DB_0$ cancellation in `\eqref{double}`; weak derivatives across $E=e_c$ valid (zero trace of $p,C$); high part $\delta^{2+1/80-2b}$; 3D convolution $\|\nabla^2 Z_{\rm lo}\|_\infty\lesssim\sigma^{-5/2}\|Z\|_{\mathcal H}$ & `roughlow` $\delta^{2+3/8-3b}$ verified; matches `verify/exact.log`. | **VERIFIED** |
| 8 | **Lemma 8** (`dual`): Local derivative of the field | `main.tex` L847–929 | **VERIFIED**; ES-5 | v1 LRG-1 cleanly fixed: `\|\dot B_0\|_{L^2(I;\mathcal H)} \lesssim_{\log} \delta(\delta+\sqrt{h_*}X+X)+Q(\delta+\sqrt{h_*}Q)\lesssim\delta^2=o(Q)$ verified; dyadic $L^2/H^1$ interpolation gives $\delta^{2+0.00065}\ll Q$; frequency split at $h_*$ proves `\eqref{localdual}`; matches `verify/exact.log` (`margin 1/1000` & `9/20000`) & p. 11 anchor. | **VERIFIED** |
| 9 | **Lemma 9** (`Z`): Phase correction on $I$ | `main.tex` L931–971 | **VERIFIED**; ES-5 | IBP signs for $\int(t-s)S(t-s)D^2B\,ds$ and exact identity for $Z_I(t)$ via $Y_{t_0}, Y_{\max(s,t_0)}$ verified; Subsections 5.1–5.2 (`\|B_0\|_\infty\lesssim\sqrt{QX}`, max loss `17/20000 < b`, dyadic path `\eqref{path}`, ball interpolation `\|U_q'\|_\infty\lesssim\|q\|_\infty^{1/3}\|q\|_2^{2/3}`) match `verify/exact.log`. | **VERIFIED** |
| 10 | **Theorem 10** (`pack:th`): Forward interval $T = \delta^{-4/3}$ beyond inverse packet height | `packet.tex` L62–84, L206–341 | **VERIFIED WITH BLIND LRG-1** (`packet.tex` L20–25) | **Blind LRG-1 resolved by pinned `[cutoff, \S1 & \S3]`** (`lag.tex` L53–60, `current.tex` L26–30, `tube.tex` L73–81: $P'''<0$ analytically proves $-\Omega_a, -\Omega_c \gtrsim 1$ globally with zero numerical test; `[cutoff, Lem. 1]` uses `(R)` + static gap only). All exponents ($\alpha=7/8$, $\mu=\delta^{11/3}$, $M^{-1/6}=T^{-1/32}$, $\delta^{11/12}$) and singular-weight integral `\|V'\partial_w b\|_{\rm in}` match `verify/exact.log` & p. 14 anchor. | **VERIFIED (conditional)** |
| 11 | **Lemma 11** (`pack:gain`): Transverse oscillation | `packet.tex` L107–202 | **VERIFIED**; ES-3 | Output orbit mean, Whitney bisection into $O(\log(2+T))$ generations + terminal triangles, exact $C^\alpha_\ell$ bound on $(DV)_m\overline{Z_n}$ with $|m|/|n|\le 2$ cancellation, $\pi/M$ shift, Plancherel & $\sum 1/|m|$ verified analytically and numerically on $k=2$ polytrope; matches `verify/exact.log`, `verify/numerical.log` & p. 15 anchor. | **VERIFIED** |
| 12 | **Proposition 12** (`pulse`): A resonant pair of pulses | `main.tex` L1173–1228 | **VERIFIED**; ES-6 | Exact sign & factor $+2$ in $2\int x\Omega_E A V_2 Z_1 \widehat\zeta(2x)\widehat\zeta(x)\,d\eta\ne 0$ verified via trig identities, complex exponentials, direct $s$-term, AND transferred $(t-s)$ lag term, plus numerical convergence to `1.36e-5` / `2.73e-5` at $L=2000$ on the exact $k=2$ Lane–Emden star; matches `verify/numerical.log` (`2.0`) & p. 19 anchor. | **VERIFIED** |
| — | **Homology section** (unnumbered) | `main.tex` L1088–1124 | **VERIFIED** | Standalone `\section*` naming Theorems 1 and 10 (closes v1 ES-1). All scaling exponents ($\hat t=t/\lambda^{3/2}$, $\hat x=x/\lambda$, $\hat v=\sqrt\lambda v$, $f^\lambda=\lambda^{-3/2}f$, $U^\lambda=\lambda^{-1}U$, defining energy $\lambda^{-3/4}$, $\mathcal H$-norm $\lambda^{-1/2}$, force sup $\lambda^{-2}$) verified; matches `verify/exact.log` & p. 18 anchor. | **VERIFIED** |
| — | **Section 7 & Scope** | `main.tex` L1126–1171, L1238–1287 | **VERIFIED**; ES-7 | Frozen-well identity `\eqref{frozen}` and delayed phase pairing signs exact; Contract line 3 verbatim; Rung 7 & global $\beta > 1$ honestly declared OPEN; p. 18 anchor matches. | **VERIFIED** |

---

## 3. v1-to-v2 Surgical Closure Table

Cross-check of every finding from Claude Opus 5.5's v1 audit (`independent_audit_frontier_c_15a_modulated_well_20261219/REVIEW_FRONTIER_C_15A_MODULATED_WELL.md`, which scored v1 `0 F / 0 SG / 1 LRG / 1 FS / 2 ES`) against our direct diff of `v1/paper/*.tex` vs. `v2/paper/*.tex`:

| v1 Finding | v1 Issue Summary | Exact v2 Surgical Fix | Independent Verification | Closure Status |
|---|---|---|---|---|
| **v1 LRG-1** | Lemma 8 (`main.tex` v1 L865–870) cited `(4.11)` + pointwise $\|\dot B_0\|_{\mathcal H}\lesssim Q$ for $p\dot B_0$ and $\chi\dot B_0 C$, yielding $\sqrt{h_*} Q \gg Q$ in $L^2(I;\mathcal H)$. | `main.tex` L867–885 replaces that sentence with explicit $L^2(I;\mathcal H)$ application of `\eqref{dotB}` via `A = L + B_0 + B`, `\eqref{shear}`, `\eqref{gainX}`, and summing squared `\eqref{unit}` bounds over $\le 1+h_*$ units: $\|\dot B_0\|_{L^2(I;\mathcal H)} \lesssim_{\log} \delta(\delta+\sqrt{h_*}X+X)+Q(\delta+\sqrt{h_*}Q) \lesssim \delta^2 = o(Q)$. | Verified in Phase A & `blind_exponents_and_algebra.py` (`p = 2 > Q = 1999/1000`, strict margin `1/1000`). Paired diagnostic also added in `verify/exact.py`. | **CLEANLY CLOSED (0 regressions)** |
| **v1 FS-1** | Eq. `(4.1)` (`main.tex` v1 L587–592) wrote $\delta\lambda^{-1/2}X_\omega$, double-counting the weight $\omega = e^{-\lambda t}$ already inside $X_\omega$. | `main.tex` L551–563 applies Cauchy–Schwarz on $[0,S]$ to $\omega B$ directly: $V_\omega \lesssim \delta^2 + \delta\sqrt S\,X_\omega \lesssim \delta^2 + \delta^{5/2-a}\sqrt n \lesssim \delta^2$ with $X_\omega \le X$. | Verified in Phase A & `blind_exponents_and_algebra.py` (`exp = 24999/10000 > 2`, strict margin `4999/10000`). Paired diagnostic added in `verify/exact.py`. | **CLEANLY CLOSED (0 regressions)** |
| **v1 ES-1** | Homology argument was a `\subsection` placed after `\input{packet}`, numbering it inside Section 6 despite applying to both classes. | `main.tex` L1088 promotes it to standalone `\section*{An order-one change in accumulated phase for both classes}`, explicitly naming "either Theorem~\ref{direct} or Theorem~\ref{pack:th}" (L1097). Equation `(7.1)` keeps its number. | Verified in diff, `main.tex`, and rendered PDF p. 18. | **CLEANLY CLOSED (0 regressions)** |
| **v1 ES-2** | Symbols $Q, X, d, R, a, b, n, C$ were overloaded across Sections 2, 3–5, and 6 without explicit disambiguation. | `main.tex` L459–463 explicitly clarifies $Q, X, d, R$ across Sections 2 and 3–5; `packet.tex` L8–12 adds `\emph{Local notation.}` defining $Q, d, b, X, a, n, C(x,\ell), C$. | Verified in diff and line-by-line Phase A read. | **CLEANLY CLOSED (0 regressions)** |
| **Statement Invariance** | Check that v2 did not weaken or alter any theorem/lemma/proposition/corollary. | Automated extraction of all 12 numbered statement environments (`\begin{theorem|lemma|proposition|corollary}...\end{...}`) across `main.tex` + `packet.tex`. | `s_v1 == s_v2` **100% BYTE-FOR-BYTE IDENTICAL** (12/12). | **VERIFIED** |

---

## 4. Blind-vs-Unblinded Diff & Residual Expository Suggestions (ES-1..ES-9)

No theorem, lemma, proposition, or corollary failed or required repair. Every blind finding was transparently reconciled against pinned predecessor files:

1. **Resolution of Blind LRG-1 $\to$ ES-8 (`packet.tex` L20–25 & L62–71):**
   - *Blind observation:* Unprobed Theorem 10 assumes only `(R)`, yet `\eqref{pack:free}` requires $-\partial_\ell\Omega|_{r,w} = (-\partial_{a_1}\Omega)\partial_\ell a_1 + (-\partial_{c_1}\Omega)\partial_\ell c_1 \gtrsim 1$ on the full phase lift, which needs **both** $-\partial_{a_1}\Omega > 0$ and $-\partial_{c_1}\Omega > 0$ on the patch. Reading only `v2/paper/*.tex`, it was not visible whether `\cite[\S3]{cutoff}` established $-\partial_{a_1}\Omega > 0$ analytically or via `[cutoff, \S2.2]`'s numerical period sign.
   - *Unblinded check:* Inspecting pinned `../frontier_c_spherical_cutoff_damping/paper/lag.tex` (L53–60), `current.tex` (L26–30), and `tube.tex` (L73–81) confirms that $P(s)=2sU_*(\sqrt s)$ satisfies $2P''(s)=4\pi\rho_*(\sqrt s)+m_*(\sqrt s)/s^{3/2}$ with $P'''(s)<0$ **purely analytically everywhere on the band**, proving $-\Omega_a, -\Omega_c \gtrsim 1$ globally with **zero numerical test**! Meanwhile, `[cutoff, \S2.2]` (`result.tex` L111–128) uses the numerical paired/central period sign exclusively for the fixed-energy derivative $T_\ell|_E < 0$ required by `[smooth]` — which is exactly why `packet.tex` L25–26 notes *"In particular this last derivative differs from a derivative at fixed energy."* Also `[cutoff, Lem. 1]` (`lag.tex` L30–93) explicitly uses only `(R)` and the static gap.
   - *ES-8:* Mentioning $P''' < 0 \implies -\Omega_a, -\Omega_c \gtrsim 1$ analytically in one parenthetical clause on `packet.tex` L24 would make `packet.tex` immediately self-explanatory to a reader without consulting `[cutoff]`.
2. **Resolution of Blind FS-1 $\to$ ES-9 (`main.tex` L101–102 vs L106–108):**
   - `\eqref{data}` writes $\|u\|_{W^{3,\infty}} \le \delta^2$, and L106 writes "The strict tolerance gives open neighborhoods...". Cross-checking pinned `[cutoff]` (`result.tex` L15–20: "Strict inequalities give relatively open neighborhoods...") confirms this is intentional English shorthand for the strict interior $\|u\|_{W^{3,\infty}} < \delta^2$, not a wrong formula.
3. **Other Expository Suggestions (ES-1..ES-7, carried unchanged from Phase A):**
   - **ES-1** (`main.tex` L113–115): Specify that "smooth invariant cutoffs" in the explicit example are compact cutoffs in $(E,\ell)$ (or include an $s_3$ cutoff) so $h \in C_c^\infty(\mathbb R^3) \subset H^{13}(\mathbb R^3)$ is immediate.
   - **ES-2** (`main.tex` L659): Note explicitly in Lemma 6 that restricting to $|m|>N$ after $P_{|\xi|\ge c_* N}$ uses $L^2$-orthogonality of orbital angle harmonics.
   - **ES-3** (`packet.tex` L116–125): In Lemma 11's output-mean paragraph, note the final $L^2(0,S)$ time integration multiplying $Cd\|V\|_{\mathfrak X}$ by $\sqrt S \le \sqrt T$ to match `\eqref{pack:price}`.
   - **ES-4** (`main.tex` L620–650): Lemma 5 displays $\delta^{2+1/16-2b}$ while proving the stronger $\delta^{2+1/8-2b}$ (already noted on L648–649).
   - **ES-5** (`main.tex` L428, L880–884, L944–946): Minor quantifiers/ellipses (Corollary 4 "true [support] label"; Lemma 8 initial value $O(\delta t_0)$ at $t_0$ for $\chi S(-t_0)C(t_0)$ and $\chi S(-t_0)DC(t_0)$; Lemma 9 integrating the $O(Q)$ short-part integrand over $[d_0,t]$ to get $O(h_* Q)$).
   - **ES-6** (`main.tex` L1172–1226): In Proposition 12, rename the fixed spatial bump $V$ to $V_0$, state the unnormalized Fourier transform convention $\widehat\zeta(\xi)=\int\zeta(u)e^{\pm i\xi u}\,du$ inline, and note choosing the annulus of `\eqref{data}` to contain the patch.
   - **ES-7** (`main.tex` L26, L54, L1166, L1238–1287): Write $a_* > 0$ explicitly on L54; define or remove internal project jargon ("Rung 7", "15A v2", `handoff/CODEX.md`, `verify/INPUTS.sha256`, "Shot 12A", "Shot 7", "14B", "Stream B") prior to external submission.

---

## 5. Independent Blind Python Verification Summary (Phase A)

All three independent scripts were written from scratch during strict blind Phase A and executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir):

1. **`scripts/blind_exponents_and_algebra.py` (`logs/blind_exponents_and_algebra.log`) — ALL PASS:**
   - Verified all 41 exact rational (`fractions.Fraction`) exponent bounds and margins across Theorem 1, Lemmas 5–9, Subsections 5.1–5.2 (`17/20000 < 1/1000`, `631/375 > 630/375 = 1+17/25`, `24999/10000 > 2`, `2 > 1999/1000`), Theorem 10 & Lemma 11 (`-13/24 < -1/2`, `11/3`, `20 - 17/12`, `223/18 > 12 > 21/4`, `11/12`, `M^{-1/6} = T^{-1/32}`), and Homology scaling laws.
   - Verified Proposition 12's exact $+2$ limit coefficient for BOTH direct $s$-term and transferred $(t-s)$ lag term via quadrature (`1.002831611238419` vs. `1.002831611238419`, error `< 1e-13`).
2. **`scripts/blind_polytrope_physics.py` (`logs/blind_polytrope_physics.log`) — ALL PASS:**
   - Solved the exact $k=2$ ($n = 7/2$) Lane–Emden star: $R_* = 9.5358053442$, $M_* = 1.8905570934$, $e_c = -0.1982587758$, $U_*(0) = -1.1982587758$.
   - Verified $W''(s) \in [3.97\times 10^{-4}, 0.6667] > 0$ on $[0, 1.4 R_*]$, $E_{\rm circ}'(r) > 0$, $E_{\rm circ}(R_*) = -0.099129 > e_c$.
   - Verified near-center analytic $\partial_{a_1}T = \partial_{c_1}T = 0.714183$ (numerical `0.714434`, `0.714169`) and global strict positivity on enlarged band $E \le 0.85 e_c$ ($\min \partial_{a_1}T = 0.7163$, $\min \partial_{c_1}T = 0.4005$, $\min(-\partial_\ell\Omega|_{r,w}) = 0.02823$, $\min(-\partial_y\Omega|_{x,\nu}) = 0.4690$).
   - Verified Lemma 2 uniform shear bound $|\partial_w r_\tau|/(1+|\tau|) \le 0.5705$ down to near-circular $w_{\rm init} = 10^{-4}$.
   - Independently computed Antonov static operator $\mathcal M_0$ top eigenvalue `0.597954 < 1` (static gap `0.402046`, phase-space mass quadrature relative error `2.07e-12`).
   - Verified Lemma 11 transverse oscillation decay faster than $M^{-7/8}$ on an actual $k=2$ patch (`3.33e-4` at $M=10$ down to `1.33e-6` at $M=160$).
   - Verified Proposition 12's $(2,1)$ resonant pulse limit on the actual $k=2$ polytrope (`limit = -2.31623792e-07`; at $L=2000$: direct `-2.31626944e-07`, rel err `1.36e-5`; transferred lag `-2.31630123e-07`, rel err `2.73e-5`).
3. **`scripts/blind_fixed_point_well.py` (`logs/blind_fixed_point_well.log`) — ALL PASS:**
   - Solved the nonlinear fixed-point equation $P = U_{\Pi_P f}$ (Proposition 3) by Picard iteration on the $k=2$ star for $f_\delta = \varphi(E - \delta H + \delta^2 u)$ with odd-in-$w$ $H$ ($\Pi H = 0$): confirmed strict contraction factor `~0.545 < 1`, $O(\delta^2)$ equilibrium displacement (log-log slope `1.927`), and $O(\delta^3+)$ linear-response error (log-log slope `4.006`, extra power from oddness of $H$).

---

## 6. Phase B Unblinded Replay, Integrity, and Overclaim Audit

- **Live package & predecessor checks (`scripts/phase_b_independent_checks.py`):**
  - Closed inventory: `17` target files; `16/16` `PACKAGE.sha256` hashes match live.
  - `milestone.json`: `unfiled: true`, `review.status: "pending"`, `15/15` evidence hashes match live.
  - `verify/INPUTS.sha256`: self-digest `69287cf4dc51ec3faba1437e0fdff5b646d14e9c17a7397641fb6f47112a842e` matches `verify/check.py`; all `32/32` live predecessor files match their pinned SHA-256 hashes; Contract line 3 appears verbatim in `STATUS.md`, `HANDOFF.md`, and `paper/main.tex`.
  - PDF page anchors: all `12/12` page anchors referenced across `STATUS.md`, `HANDOFF.md`, and `verify/AUDIT.md` land on the exact stated pages of the 20-page PDF.
  - Overclaiming scan: `0` hits for `breakthrough`, `Chaturvedi`, `Luk`, `log^3`, `unconditional`, or claims of resolving Rung 7 / C-POS-HIGH / global damping; every mention explicitly marks Rung 7, C-POS-HIGH, and global damping as **OPEN**.
- **Isolated offline replay (`sh verify/reproduce.sh --with-inputs` in `replay/`):**
  - Executed inside a 49-file isolated mirror (`17` package + `32` pinned input files preserving relative paths inside `replay/tree/`), `Python 3.10.14`, `pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`:
  - **Exit code `0`** (`06:39:31Z`–`06:39:39Z`), `0` leftover `.replay.*` directories.
  - `PASS package files 16 receipt evidence 15` (pre- and post-replay).
  - `PASS read-only input hashes 32 and verbatim contract`.
  - `PASS exact 33 pairs, all controls rejected` (`cmp` byte-identical to `verify/exact.log`).
  - `PASS numerical 21 pairs, all controls rejected` (`cmp` byte-identical to `verify/numerical.log`).
  - `PASS fresh build first, PDF byte comparison` & `PASS fresh build second, PDF byte comparison` (`cmp` byte-identical to `paper/main.pdf` and to each other).
  - `PASS zero final TeX warnings, missing characters and bad boxes`; `20` pages text & grayscale raster; `66` labels, `7` cited items, `12` numbered statements, `52` numbered equations.
  - `PASS scratch controls 10 and clean baselines`: all 10 mutations `M1`–`M10` rejected for their exact expected reasons (`cmp` byte-identical to `verify/controls.log`).
- **Independent 3-pass `pdflatex` build (`replay/indep_build/`):**
  - Built independently from mirrored `paper/main.tex` with `SOURCE_DATE_EPOCH=1797638400 FORCE_SOURCE_DATE=1 -no-shell-escape`:
  - `cmp` against live `frontier_c_modulated_well_global_damping_v2/paper/main.pdf`: **BYTE-IDENTICAL** (`SHA-256 = 0973e9600ed2006f26a75e1e48bf9f264af73ce6d81e220b1e80a0a9139c13cb`), `0` TeX diagnostic hits in `main.log`.

---

## 7. UTC Audit Timeline (2026-12-20)

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T06:09:11Z` | **START pin** (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`) of all 17 target files; only `paper/main.tex` and `paper/packet.tex` paths exposed. |
| `06:09Z–06:36Z` | **Phase A (Strict Blind):** Complete line-by-line read of `paper/main.tex` (1287 lines) & `paper/packet.tex` (349 lines); parallel read-only blind subagent audits (Part 1 finished `06:24:47Z`, Part 2 finished `06:35:15Z`); 3 fresh single-threaded blind Python scripts executed and passed (`blind_exponents_and_algebra.py`, `blind_polytrope_physics.py` finished `06:33:31Z`, `blind_fixed_point_well.py` finished `06:36:26Z`). |
| `2026-12-20T06:37:37Z` | **BLIND FREEZE:** Wrote `blind/BLIND_VERDICTS.md` (`ee732085...`) and froze all 7 blind verdict/script/log SHA-256 hashes into `hashes/BLIND_FREEZE_SHA256.txt`. |
| `06:37Z–06:39Z` | **Phase B (Unblinded):** Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`, v1 audit report, and pinned `[cutoff]` TeX sources resolving Blind LRG-1; ran `scripts/phase_b_independent_checks.py` (all 7 blocks PASS; 49-file isolated mirror built). |
| `06:39:31Z–06:39:39Z` | **Isolated Replay:** `sh verify/reproduce.sh --with-inputs` in `replay/` mirror exited `0` (all 54 diagnostics, 10 controls, 2 fresh byte-identical PDF builds, 0 TeX warnings). |
| `2026-12-20T06:39:55Z` | **Independent Build:** Standalone 3-pass `pdflatex` build in `replay/indep_build/` confirmed byte-identical to live `paper/main.pdf` via `cmp` with `0` warnings. |
| `2026-12-20T06:40:03Z` | **END pin & invariance proof:** `hashes/END_SHA256.txt` and `hashes/END_STAT.txt` pinned and confirmed 100% byte-identical (`cmp` exit 0) to `START_*`. |

---

## 8. Cryptographic Hash & Stat Invariance Proof (17/17 Target Files)

Both `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` and `cmp hashes/START_STAT.txt hashes/END_STAT.txt` exited `0`, proving **100% identity** across SHA-256, byte size, `mtime_ns`, file mode, and non-symlink status for all 17 target files:

| File | Size | Mode | `mtime_ns` (START = END) | SHA-256 (START = END) | Status |
|---|---:|---|---|---|:-:|
| `HANDOFF.md` | 7774 | `0o644` | `1797743387281143676` | `a150d05e1687faf7be642c7fcb08c75d240682ecb4b8f25f7fb979129a99ee1e` | IDENTICAL |
| `PACKAGE.sha256` | 1323 | `0o644` | `1797743456794237637` | `6d979320603a8b8d7af1e7fa8ad272d126cafd156984070a58559c45e7098bcb` | IDENTICAL |
| `STATUS.md` | 7546 | `0o644` | `1797743387263778463` | `db5c3f414712b1a60617a420ea14c44deb2faca0ff0608e4fd54b8670f5b54d9` | IDENTICAL |
| `milestone.json` | 8890 | `0o644` | `1797743456793597920` | `d8ca916b8d32eb354932c796586e900f9d9c99c1de64c7386b9ecda4d18e6d1b` | IDENTICAL |
| `paper/main.pdf` | 475607 | `0o644` | `1797743242073563530` | `0973e9600ed2006f26a75e1e48bf9f264af73ce6d81e220b1e80a0a9139c13cb` | IDENTICAL |
| `paper/main.tex` | 58578 | `0o644` | `1797743208127869919` | `7f620151b58a1ec75b13b0a3cad651c91b8c333fb8ebfa8dcd7d76958ec00e80` | IDENTICAL |
| `paper/packet.tex` | 15595 | `0o644` | `1797743182014285166` | `1e6e618b429154d7071482be8cd0b76e3a9389406e23bf92d987e391d21ba9a2` | IDENTICAL |
| `verify/AUDIT.md` | 9978 | `0o644` | `1797743447033951516` | `63eb6cd6f1f46ea3f0b6e5c41c5ff58162e0f1b982cc565141f2c2846439d8c6` | IDENTICAL |
| `verify/INPUTS.sha256` | 3866 | `0o644` | `1797743273706333953` | `69287cf4dc51ec3faba1437e0fdff5b646d14e9c17a7397641fb6f47112a842e` | IDENTICAL |
| `verify/build.log` | 311 | `0o644` | `1797743242076091460` | `6cbef31d7d2f49925680449ef08f26b67aa2e581fc8d9808b01b3360841b048e` | IDENTICAL |
| `verify/check.py` | 10640 | `0o644` | `1797743322129508231` | `232dddb938b411788a745c20d1796adfd3b354bd5be603c4a1abbd8d500b0ee9` | IDENTICAL |
| `verify/controls.log` | 378 | `0o644` | `1797743353861679871` | `19a5c486545fb848dabb29b562d5295bab21a22126367cc1bab2127f340a3b89` | IDENTICAL |
| `verify/exact.log` | 1625 | `0o644` | `1797743273680077420` | `35a10e80a6cf3dd5a7a05daaa28f5642d22580bbbc0a9ff04b6060917ec5a0d2` | IDENTICAL |
| `verify/exact.py` | 4587 | `0o644` | `1797743273620340238` | `70121a12e2b58c5c3b6e86fc6fa1338a67695cf75b16688da2aa4759eada694c` | IDENTICAL |
| `verify/numerical.log` | 1607 | `0o644` | `1797743005161060273` | `4f984bad200629d50fd7432e27173e04fc62226d134ece4de76395034b4ff32a` | IDENTICAL |
| `verify/numerical.py` | 3194 | `0o644` | `1797743005160387550` | `55115c050bb468dd92e73b8e833221ba8674368a086974315540e7cfd0beca09` | IDENTICAL |
| `verify/reproduce.sh` | 2373 | `0o755` | `1797743322148738444` | `32fe9c1f77eb8451bdeb21038efadbba56068a912f8bb45ac9ad9d795c8246f6` | IDENTICAL |

### Blind Freeze Manifest (`hashes/BLIND_FREEZE_SHA256.txt`, `2026-12-20T06:37:37Z`)

| Frozen Blind Artifact | SHA-256 |
|---|---|
| `blind/BLIND_VERDICTS.md` | `ee7320850b42763ec948890e2608c41f34aebcc33ca0c9aeae2a84c67d983af0` |
| `scripts/blind_exponents_and_algebra.py` | `4061cb40c7752b886ab6dd111e6bdc26957d776337cfe9bbb605ca34b51653e6` |
| `scripts/blind_polytrope_physics.py` | `c98f15febea77f3897daac5df18aa9a8b4126a585f90997afae7891d54c1d597` |
| `scripts/blind_fixed_point_well.py` | `5eedbb69661dad097f45f3d4618a2046d2b32b5b87c3b75a004f418e071f02c0` |
| `logs/blind_exponents_and_algebra.log` | `8122864f31cdd640f6413ea7e54b4168674d3a46a8e6821926952e79ab03a8f5` |
| `logs/blind_polytrope_physics.log` | `ad3f8d23e5cb6adda21d9adc640c9d11facad20be7287e612aa6708e33599f0e` |
| `logs/blind_fixed_point_well.log` | `64a0bd5d67c6613fdef0069b83fcc811f6df6e106875152845cd34efa49c96d1` |

---

## 9. Isolation Compliance & Scope Boundaries

- **Zero git commands** were executed.
- **Zero shared registry, handoff, or sibling directory writes** occurred; `frontier_c_modulated_well_global_damping_v2/` and all sibling directories remained strictly read-only throughout.
- **Zero `/tmp` files** were written by any audit command: every shell command set `TMPDIR` inside `independent_audit_15a_v2_gemini_20261220/tmp/`, scripts were created via `write_file` with zero shell here-docs, and all Python runs used `python3 -B` (or `-IB`) with `OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`.
- **Scope boundary:** Imported predecessor results — specifically the computer-assisted exclusion `(R)` (`radial`), the smooth linear decay theorem (`smooth`), and the remaining lemmas of `cutoff`/`launch`/`echo` — were not re-audited as independent manuscripts; Theorems 1, 10 and Corollary 4 are certified conditional on those disclosed premises, exactly as stated in `main.tex` and `STATUS.md`.
