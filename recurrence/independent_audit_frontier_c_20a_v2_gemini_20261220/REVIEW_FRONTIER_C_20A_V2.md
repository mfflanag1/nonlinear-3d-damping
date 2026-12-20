# INDEPENDENT STRICT BLIND HOSTILE CLOSURE AUDIT — FRONTIER C · `20A v2`

**Target Package (STRICTLY READ-ONLY):** `recurrence/frontier_c_k2_sharp_damping_echo_threshold_v2/`  
**Package Author / Producer:** Codex (`Frontier C, 20A v2, 2026-12-20`)  
**Independent Auditor (3rd Model Family):** Gemini Neon (XHigh) (dual-pass blind TeX audit + independent blind Python suite + isolated Phase B replay)  
**Audit Directory:** `recurrence/independent_audit_frontier_c_20a_v2_gemini_20261220/`  
**Protocol:** Strict Blind Phase A (`paper/main.tex` & `paper/echo.tex` ONLY + independent single-threaded blind Python verification + SHA-256 freeze of `blind/BLIND_VERDICTS.md`) followed by Unblinded Phase B (full package inspection, read-only `v1` vs `v2` diff against `REVIEW_FRONTIER_C_20A_THRESHOLD.md`, sibling-source cross-check, isolated relocated replay `sh verify/reproduce.sh --with-inputs`, standalone replay, and 5 adversarial negative controls on `verify/replay.py`).  
**Isolation Compliance:** ZERO `git` commands run; ZERO `/tmp` files written (`TMPDIR` confined to audit directory, no shell here-docs); target package and all sibling directories kept strictly read-only (`START == END` SHA-256 and `stat` invariance confirmed 100% across all 17 files).

---

## 1. Executive Verdict & Severity Counts

### Summary Counts (`F / SG / LRG / FS / ES`)

| Severity | Definition | Phase A (Blind, Frozen) | Phase B (Final) | Diff (Blind → Final) |
|---|---|---:|---:|---|
| **F** | Fatal mathematical flaw (falsifies a theorem or breaks proof beyond local repair) | **0** | **0** | `0` |
| **SG** | Serious proof gap (major unproved step or missing structural hypothesis) | **0** | **0** | `0` |
| **LRG** | Localized repairable gap (genuine mathematical imprecision, quantifier flaw, or loose bound requiring local patch) | **0** | **0** | `0` |
| **FS** | Framing / Scope slip (Rung 7 overclaiming, hidden unconditional claim, diagnostic used as proof) | **0** | **0** | `0` |
| **ES** | Minor editorial / expository / modularity polish (zero mathematical error) | **6** | **6** | `0` (`ES-1` confirmed strictly `ES` upon unblinding `17C` §3) |

### Flagship Release Verdict

**SPOTLESS CLOSURE PASS — `0 F / 0 SG / 0 LRG / 0 FS` (`6` minor optional `ES`).**

`20A v2` passes every hostile mathematical, structural, quantifier, reproducibility, and framing gate:
1. **All 4 v1 LRGs (`LRG-1`, `LRG-2`, `LRG-4`, `LRG-5`) and all 13 v1 ES (`ES-1`–`ES-13`, including relocatable replay) are 100% genuinely closed**, with **zero regressions** introduced anywhere across `paper/main.tex` (761 lines), `paper/echo.tex` (673 lines), `diagnostics/*`, `verify/*`, `STATUS.md`, `HANDOFF.md`, and `milestone.json`.
2. **Exact Same-Class Horizon Matching Survives Hostile Audit:** Theorem 1 & Corollary 2 (unconditional on spectral premises) and Theorem 3 (conditional on `\cite{cut}`) match optimal horizons exact up to constants ($\gamma = 1/\beta$ in $L^2$ for $1 \le \beta \le 5/2$ and $\gamma = 1$ in $H^1$ at $\beta = 1$) in the exact same regular spherical mean-free class ($H^q, W^{q,\infty}$ for $q \ge 13$, fixed Gevrey $\sigma > 1$) as well as in the defining-energy class `(3.1)` (with a genuinely moving boundary upper test). Full balls ($\forall\beta > 0$) and regular mean-free balls ($\beta > q$, even against arbitrary static fits) have exact optimal power $\gamma = 0$.
3. **Referee-Proof Bedrossian Quantifiers Survive Hostile Audit:** Theorem 4, Lemmas 5–6, Corollary 7, Theorem 8, and Corollary 9 have clean, non-circular quantifier hierarchies ($c \to u_0$ in Theorem 4; $c_1 \to K_0 \to r_*$ uniform for $L \ge 1$ in Theorem 8; $C \to \eta(c_f, |J_\pm|) \to L(C) \to \delta < r_*$ in Corollary 9; $\lambda_0 \to \xi' \to c \to \alpha_0$ and $0 < \xi < \xi'$ in Proposition 10).
4. **Relocatable Offline Replay & Byte-Identical PDF Verified:** Unmodified `sh verify/reproduce.sh --with-inputs` inside a renamed mirror directory whose parent path contains a space (`replay/relocated mirror/20a_v2_renamed/`) exited `0` with `0` bytes stderr, `0` final TeX warnings, `0` bad boxes, `0` missing glyphs, `0` undefined references, 18 rendered pages verified via Poppler, and a **100% byte-identical PDF** via `cmp -s` against read-only `paper/main.pdf` (`4748dd88f5c28935aae94bc921ca4ae6a6e1eade9acb25ce9e369387afe0d009`).
5. **Zero Rung 7 Overclaiming (`0 FS`):** Every conditional dependency is explicitly scoped, Contract line 3 is verbatim in both Markdown guides, no diagnostic supplies a proof input, and **Rung 7 explicitly remains open** in the PDF (p. 18), `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md`.

---

## 2. Full Result-by-Result Verification Table (`20A v2`)

| # | Result (`label`) | Location | Conditional? | Blind Verdict | Final Verdict | Key Adversarial Verification Highlights |
|---|---|---|---|---|---|---|
| 0 | Abstract & Sec. 1 (Setup, balls, norms, `(1.1)`) | `main.tex:28–122` | Unconditional | **PASS** (`0/0/0/0`) | **PASS** (`0/0/0/0`) | Signs of VP, $\{g,h\}$, $F_f=-\nabla U_f$, $a_*>0$, $p_*=-\varphi'\ge 0$, $\Pi Db=0$ on $\{E<0\}$, phase-space $\R^6$ unitary Fourier convention, $G^1_\lambda$ triviality under compact support, and $\|h\|_{C^1}\le C_X\delta$ all verified. |
| 1 | **Theorem 1** (`th:virial`: Energy deficit, `(2.1)`) | `main.tex:126–185` | Unconditional | **PASS** (`ES-2`) | **PASS** (`ES-2`) | Explicit nonnegative classical mass-$M_*$ statement; radial cutoff $\phi'=2r\chi$ has $\nabla^2\phi \le 2\,\mathrm{Id}$; no-support-hypothesis Poisson duality; $M_*-m(R)\le C_R e$; $W_*-W_f\le C_R e$ ($L^2$ & $L^\infty$ with nonpositive outside-star part); exact shell formula; odd-field reflection rigid-fit lower bound verified analytically and numerically on Lane–Emden $n=7/2$ including mass pushed past $2R$. |
| 2 | **Corollary 2** (`co:balls`: Fixed radii & powers, `(2.2)`) | `main.tex:187–271` | Unconditional | **PASS** (`ES-3`) | **PASS** (`ES-3`) | Exact identity `(2.2)` $\Delta = -\int Eh + (8\pi)^{-1}\|\nabla U_h\|_2^2$; explicit small-$\delta$ quantifier; $h_1$ & $h_2\propto D((x\cdot v)\psi)$ verified by orbit-angle quadrature (mass/energy pairing $\le 6.4\times 10^{-10}$, $\int|x|^2 h_2 = -2\int(x\cdot v)^2\psi$ to 7 digits); analytic interior star for Gevrey $\sigma>1$; short-time uniform $H^1\to H^2_x\hookrightarrow L^\infty$ lower horizon $\asymp 1$ (with $\|h\|_X$ prefactor); $\psi(E,J)L_3$ zero-density remark ($J=|\mathbf L|$ defined) exact. |
| 3 | **Theorem 3** (`th:match`: Equal-ball comparison, `(3.1)–(3.2)`) + §3 remarks | `main.tex:273–428` | Conditional on `\cite{cut}` | **PASS** (`ES-3, ES-4`) | **PASS** (`ES-3, ES-4`) | Explicit $0<d<d_0$ and small-$\delta$ quantifiers; submersion $\mathcal I=(|x|^2,|v|^2,x\cdot v)$ with free transitive $SO(3)$ fibers; $H^{13}$ transfer & quadratic $u\in W^{3,\infty}$; exact $L^2$ horizon $\delta^{-1/\beta}$ ($1\le\beta\le 5/2$) & $H^1$ at $\beta=1$ via $t/2$ Duhamel split ($(1+s)^{-31/25}$ early + $(1+s)^{-5/2}$ late); moving-surface upper test ($b_-$ strictly lower energy than $b_+$, $\lambda\to\epsilon\to d$, mass solver $\partial_{c_d}=-1+o(1)$, $\Delta\ge cd^2>0$, order-$d$ boundary shift) verified numerically; Newton $d^{5/3}$ ($1/3$ $L^\infty$ gap at $\beta=1$) and vacuum $H^{5/2}$ blowup $\int_0^\eta\int_0^\eta(u+v)^{-2}du\,dv=\infty$ exact. |
| 4 | **Theorem 4** (`th:logecho`: Log amplification, `(4.1)–(4.6)`) | `echo.tex:1–189, 387–483` | Conditional on `17C`/`16D`/`16A` | **PASS** (`ES-6`) | **PASS** (`ES-6`) | Euclidean/Frobenius norms explicit for $SO(3)$ isometry of $d_Y$; `17C` §3 cited for frequency charts; $a+pq=q+\epsilon$, $p>\rho>1$, $b\asymp\delta L^{-q}\le L^{-2+o(1)}$ ($\forall q\ge 1$), $\|h\|_{C^1}\le C\delta$; exact sign derivation of `(4.5)`; weighted echo operator $O(1/\alpha)$ contraction verified numerically ($400\times 400$ matrix) justifying $\|(1-\kappa\mathcal A_L)^{-1}\|\le 2e^{C\kappa}$; non-circular $c\to u_0$ ($\sigma<2c$); Hilbert interpolation $T^{-1/2}E_2+D_2^{1/3}E_2^{2/3}$; harmonic ratio $(j+1)/j\le 2$ in `(4.7)`; $|a|>4R$ mass cutoff; center-of-mass fitting; $j\ge 1$ linear comparison; real-$L$ IVT exact. |
| 5 | **Lemma 5** (`lem:quantreduce`: Power remainder) | `echo.tex:191–263` | Conditional on `17C` | **PASS** (`ES-5, ES-6`) | **PASS** (`ES-5, ES-6`) | Exact `Fraction` arithmetic confirms $e^{C\kappa}=T^{o(1)}$ ($a<1$), height $\le -0.3227$, work $\le -0.9840$, field $\le -0.69\lambda_0$, all 3 low-freq phase exponents ($-\frac14 u', -\frac25 u', -\frac{13}{20} u'$), and all 5 high-freq phase exponents ($-\frac12 u', -\frac9{10} u', -\frac74 u', -\frac3{16}+\frac{21}{10} u'\le -0.1665$, $-\frac{51}{16}+\frac12 u'$). |
| 6 | **Lemma 6** (`lem:quantprofiles`: Translating returns) | `echo.tex:265–385` | Conditional on `17C`/`16D` | **PASS** (`0/0/0/0`) | **PASS** (`0/0/0/0`) | Exact sign/factor derivation of $\Lambda_{j+1}$ (real $a_{r,0}$ cleaned); spectral separation $mJ_x\cap nJ_x=\emptyset$ ($\forall n\ne m$, $\eta<x_*/(2d+1)$); radial $H^1\hookrightarrow C^{1/2}$ on finite degrees; orbital bound $(1+|n|)^{-1}$ across turning points; all 5 explicit power errors with $H=L^{1/32}, R=L^{1/8}$ ($L^{-15/16}, L^{-31/64}, L^{-3/64}, L^{-61/64}, L^{-15/64}$); parallel norm $|n|^{-3/2}|l|^{-1/2}$; echo centers $t_{j+1}=(mt_j+M)/(m-1)$; raising centers earlier by $O(L)$; $m=1$ termination exact. |
| 7 | **Corollary 7** (`cor:packetfirst`: First failure on family) | `echo.tex:485–519` | Conditional on `17C`/`16D`/`16A` | **PASS** (`0/0/0/0`) | **PASS** (`0/0/0/0`) | Verified for all $0\le z<a(d-1)$ (including $z=0$ and integer $z/a$): $j=\lfloor z/a\rfloor+1\in[1,d-1]$ gives $a(j-1)\le z < aj$ and $t_j-(\log L)^R \le T_C \le t_j + y_j$ for raw/fitted and $Q=U_*$ or $Q=Q(h,S)$. Explicitly scoped to constructed family. |
| 8 | **Theorem 8** (`th:fixedradius`: Fixed launch radius, `(4.8)–(4.10)`) | `echo.tex:523–634` | Conditional on `17C`/`16D`/`16A` | **PASS** (`0/0/0/0`) | **PASS** (`0/0/0/0`) | Part 1 ($q\ge 2-\zeta_*$, $d=2$, explicit $p>\rho>1$, time-norm averaging avoiding $u_0$-shrinkage, $\|h\|_{C^1}\to 0$) and Part 2 (single pulse, explicit $d=2$, $\beta>q$, $q\ge 1$, causal prefix contraction, smoothing at $\ell=c_1/D_1$, strictly non-circular $c_1\to K_0\to r_*$ uniform for ALL $0<r_0<r_*$ and ALL $L\ge 1$, sharp $Cb\le C'r_0(1+t)^{-q}$) verified with zero circularity. |
| 9 | **Corollary 9** (`co:strict`: Strictly faster exponents) | `echo.tex:637–673` | Conditional on `17C`/`16D`/`16A` | **PASS** (`0/0/0/0`) | **PASS** (`0/0/0/0`) | Finite-order $X$ explicit; $J_+=[L-D_0, L+D_0]$, $J_-=[L/2, L/2+1]$, explicit $\sqrt{4\pi}\eta/\sqrt{|J_-|} < c_f/(2\sqrt{|J_+|})$; uniform $O(b^2)$ error from $r_*$ shrunk after $K_0$; clean $C\to\eta\to L(C)\to\delta<r_*$ quantifier order proves $T_C(\delta)\asymp 1$ even with arbitrary static fit. |
| 10 | **Proposition 10** (`pr:3D`: 3D uniform lower horizon) | `main.tex:432–540` | Conditional on `17C` | **PASS** (`ES-1, ES-6`) | **PASS** (`ES-1, ES-6`) | Explicit small-$\delta$ quantifier; zero launch separated; free $O_K((1+t)^{-1})$ decay (`17C` §3 confirmed bounded 2nd derivatives $Ca^{-C}$ on interior charts); Hölder causal multiplier + $2\theta/3$ pointwise decay; exact Casimir identity $a^3-b^3-\frac32 b(a^2-b^2) = h^2(a+b/2)/(a+b)^2 \le c_K^{-1/2}h^2$ (verified to $5.68\times 10^{-14}$ including $a=0$, preserving original $\delta_0$); self-contained short-flight Schur bound (integral $=3$, $\log^{5/4}\le\log^2$); angular Poincaré tail; cleanly separated $\alpha_0(1/2+\xi')\le 2c/3$ and $0<\xi<\xi'$. |
| 11 | **Proposition 11** (`pr:hardy`: One-sided model & ordered term) + §6.1–6.2 | `main.tex:542–673` | Unconditional | **PASS** (`0/0/0/0`) | **PASS** (`0/0/0/0`) | Explicit Fourier convention before use; $\widehat M(\eta)=-4\pi\eta^{-3}\mathbf 1_{\eta>0}$ verified numerically ($1.45\times 10^{-6}$ at $\eta=100$, one-sided $6.57\times 10^{-7}$); Prop 11 exact prefactor $(2\pi)^r(K-r)^{r-3}K^3/(\prod m_j)^2$, phase, and $O(t^{-1})$ convergence confirmed by independent direct quadrature for $(K,r)=(3,1)$ and $(4,2)$; all 5 table rows, $\delta t^{-3}/(1+\delta t)$ control, §6.2 $T_*$-fixed renormalization, and Gevrey lower bounds verified. |
| 12 | **Section 7** Summary Table & Rung 7 status | `main.tex:675–761` | Mixed (explicit) | **PASS** (`0/0/0/0`) | **PASS** (`0/0/0/0`) | Row 1 restricted to nontrivial $X$; Row 3 restricted to fixed Gevrey order $>1$; Row 5 restricted to $C^1, W^{q,\infty}, H^q$; all 5 rows match proved results accurately; **Rung 7 explicitly remains open.** |

---

## 3. Complete v1-Audit Closure Table (`4/4 LRG` + `13/13 ES` Closed, `0` Regressions)

Cross-checked line-by-line via read-only `diff -u` (`logs/v1_vs_v2.diff`, 531 lines) against `independent_audit_frontier_c_20a_threshold_gemini_20261219/REVIEW_FRONTIER_C_20A_THRESHOLD.md` (SHA-256 `c44a55cd659376a6427e970addef210b6b32f8640f5bc72526debd8574ec5f75`) and v1 manifest (`7fac6cb5274f882866b4ced38ad0790733806e102e62141693ff9b039370f21c`, matching `verify/AUDIT.md` verbatim):

| v1 Finding | Target Location in v2 | Closure Status | Verification Evidence |
|---|---|---|---|
| **`v1 LRG-1`** (Cor 9 `"less than a quarter"` fails for fitted $c_f/\sqrt{4\pi}\le 0.01412$) | `paper/echo.tex:644–672`, `diagnostics/exact.py:69–78` | **GENUINELY CLOSED** | Replaces `"quarter"` with explicit $\eta>0$ satisfying $\sqrt{4\pi}\eta/\sqrt{|J_-|} < c_f/(2\sqrt{|J_+|})$ and exact averaging inequality $d_{L^2}(U_f(s_+), U_f(s_-)) \ge \frac{c_f(bA_+-Cb^2)}{\sqrt{|J_+|}} - \frac{\sqrt{4\pi}(bA_-+Cb^2)}{\sqrt{|J_-|}} \gtrsim b$. Paired rational negative control in `exact.py` rejects `1/4`. |
| **`v1 LRG-2`** (Thm 8 vs Cor 9 uniformity in $0<r_0<r_*$ at fixed $L$) | `paper/echo.tex:558–619, 666–668` | **GENUINELY CLOSED** | Fixes $d=2$; proves $b\asymp r_0 L^{-q}$ for all $L\ge 1$; bounds rough term by $C K_0 r_*$; explicitly keeps $c_1, K_0$ independent of $r_*, L$; then shrinks $r_*$ to satisfy both operator bounds ($<1/4$), launch cap, and support contact ($O(b)=O(r_*)$) uniformly for $0<r_0<r_*$ and all $L\ge 1$. Zero circularity. |
| **`v1 LRG-4`** (Prop 10 missing small-$\delta$, shrinking $\delta_0$, conflated $\alpha_0/\xi$ reduction) | `paper/main.tex:436–446, 477–487, 529–534`, `diagnostics/exact.py:58–67` | **GENUINELY CLOSED** | Adds `"for all sufficiently small \delta > 0"`; separates zero launch; replaces $\delta_0$-shrinking with exact algebraic Casimir identity $a^3-b^3-\frac32 b(a^2-b^2) = h^2(a+b/2)/(a+b)^2 \le c_K^{-1/2}h^2$ valid through $a=0$ with original $\delta_0$; separates $\alpha_0(1/2+\xi')\le 2c/3$ from $0<\xi<\xi'$. |
| **`v1 LRG-5`** (Sec 7 Table Row 3 missing `"order > 1"` on fixed Gevrey) | `paper/main.tex:679, 685` | **GENUINELY CLOSED** | Row 3 now reads `"fixed Gevrey order > 1"` (and Row 1 also tightened to `"Full balls in nontrivial X"`), excluding trivial compact $G^1_\lambda$. |
| **`v1 ES-1`** ($a_*>0$ implicit) | `paper/main.tex:59` | **CLOSED** | Explicit `$a_*>0$`. |
| **`v1 ES-2`** ($\Pi Db=0$ bound region) | `paper/main.tex:64–65` | **CLOSED** | Explicit `"compactly supported in the bound region \{E<0\}"`. |
| **`v1 ES-3`** (Fourier conventions in Sec 1 & §6.1) | `paper/main.tex:75, 545–546` | **CLOSED** | Explicit unitary phase-space $\R^6$ transform in Sec 1 and explicit unnormalized 1D convention $\widehat M(\eta)=\int_{\R}e^{-i\eta z}M(z)\,dz$ before use in §6.1. |
| **`v1 ES-4`** (Thm 1 `"nonnegative classical"`) | `paper/main.tex:126` | **CLOSED** | Explicit `"For a nonnegative classical spherical solution of mass M_*"`. |
| **`v1 ES-5`** ($J=|\mathbf L|$ undefined) | `paper/main.tex:257` | **CLOSED** | Explicit `"and J=|\mathbf L|"`. |
| **`v1 ES-6`** (Thm 3 $b_-, b_+$ energy ordering) | `paper/main.tex:383–384` | **CLOSED** | Explicit `"with b_- at strictly lower energies than b_+"`. |
| **`v1 ES-7`** (Cor 2 & Thm 3 small-$\delta$ / $0<d<d_0$) | `paper/main.tex:200–202, 292–293, 309, 321` | **CLOSED** | Explicit quantifiers in all four locations. |
| **`v1 ES-8`** (§6.2 $T_*$ independent of $K$) | `paper/main.tex:630` | **CLOSED** | Explicit `"with T_* fixed independently of K"`. |
| **`v1 ES-9`** (Table Row 5 finite-order spaces & $d_Y$ Euclidean/Frobenius) | `paper/main.tex:691`, `paper/echo.tex:62–65, 638` | **CLOSED** | Explicit `C^1, W^{q,\infty} or H^q` in Row 5 (and finite-order $X$ in Cor 9); Euclidean/Frobenius norms explicit in `echo.tex`. |
| **`v1 ES-10`** (Thm 8 Part 1 $p>\rho>1$ & Part 2 $d=2$) | `paper/echo.tex:540–541, 558` | **CLOSED** | Explicit `$p>\rho>1$` and `$M=(\log L)^p$` in Part 1; explicit `fix $d=2$` in Part 2. |
| **`v1 ES-11`** (conjugation bar on real $a_{r,0}$) | `paper/echo.tex:282` | **CLOSED** | Replaced `\overline{a_{r,0}}` with `a_{r,0}`. |
| **`v1 ES-12`** (`echo.tex` chart citation) | `paper/echo.tex:27` | **CLOSED** | Explicitly cites `17C, Section 3` for the bi-Lipschitz interior frequency charts. |
| **`v1 ES-13`** (Relocatable replay in `verify/replay.py` & `milestone.json`) | `verify/replay.py:128–142`, `milestone.json` | **GENUINELY CLOSED** | All paths in `milestone.json` are strictly package-relative; `replay.py` compares literal relative paths and rejects absolute/traversal/duplicate entries; unmodified `sh verify/reproduce.sh --with-inputs` passed with exit `0` and `0` stderr in a renamed path with spaces! |

---

## 4. Minor Residual Editorial / Presentation Notes (`6 ES`, `0 LRG`)

All six items below were frozen in Phase A (`blind/BLIND_VERDICTS.md`) and represent strictly optional editorial polishes; none reflect a mathematical gap:

1. **`ES-1` (`main.tex:449–456`, Prop 10):** Writes *"the frequency map is bi-Lipschitz with bounded inverse Jacobian"* immediately before integrating by parts in $y=\Omega$ (which differentiates the inverse Jacobian $J$). Both the analyticity of the interior star (`main.tex:227`, `echo.tex:163`) and `17C/paper/slices.tex:26–30` (explicit $Ca^{-C}$ bound on second derivatives on interior charts) guarantee $J \in C^\infty(K)$; wording it *"smooth (analytic) with bounded inverse Jacobian"* makes this immediate.
2. **`ES-2` (`main.tex:126`, Thm 1):** Adding *"compactly supported"* in Theorem 1 itself makes it standalone rather than inheriting Pfaffelmoser compact $C^1$ support from Section 1 (`main.tex:61–62`).
3. **`ES-3` (`main.tex:231`, Cor 2; `main.tex:379`, Thm 3):** Two harmless implicit conventions: (i) *"last full unit window"* implicitly handles $T_C<1$ trivially; (ii) extending $j(\mathcal I)$ to $C_c^\infty(\R^3)$ implicitly cuts off $\mathcal I_2<0$ and large $|\mathcal I_3|$ (even in $v_r$).
4. **`ES-4` (`main.tex:358–360`, Thm 3):** *"spatial Sobolev on a bounded ball to control the additive constant"* compresses global 3D $\dot H^1(\R^3)\hookrightarrow L^6(\R^3)$ (since $\partial_s P(\infty)=0$) controlling the $B_{R_*}$-mean (or $1-\Pi$ killing constants).
5. **`ES-5` (`echo.tex:191–198` vs `echo.tex:433–446`, Lem 5 modularity):** Theorem 4 invokes $\|w\|_2\le Y_0=bT^\sigma$ and $u_0$-independence of the field-error exponent proved *inside* Lemma 5's proof rather than displayed in its statement.
6. **`ES-6` (`main.tex` & `echo.tex`):** Local symbol reuse ($\sigma$ for Gevrey order vs $3u_0/2$; $K$ for patch/kinetic energy/kernel/budget/harmonic) and prose codes (`17C`, `16D`, `16A`) alongside `\cite{C}`, `\cite{D}`, `\cite{sixteena}`.

---

## 5. Independent Blind Python Suite (Phase A) & Isolated Replay (Phase B)

### Phase A Blind Python Verification (`scripts/blind_verify_20a_v2.py`, `logs/blind_verify_20a_v2.log`)
- Executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1 python3 -B`), matrix sizes $\le 400$, zero `/tmp` files, frozen before unblinding.
- **33 / 33 checks PASSED (0 failures):**
  - Full RK4 numerical construction of the $k=2$ ($n=7/2$) Lane–Emden star ($R_* = 9.535805$, $M_* = 1.890559$), shell formula & stationary virial $(4K_*+2W_*)/|W_*| = -9.34\times 10^{-7}$, cutoff Hessian $\le 2\,\mathrm{Id}$, localized virial bound with mass pushed beyond $2R$, outside-star $L^\infty$ nonpositivity, orbit-angle quadrature of $h_2 = D((x\cdot v)\psi)$ (mass/energy pairing $\le 6.4\times 10^{-10}$, $\int|x|^2 h_2 = -2\int(x\cdot v)^2\psi = -8.763348\times 10^{-2}$), exact `(2.2)` identity (`id_rel = 1.52e-12`), and $L^2$/$L^\infty$ translation lower bounds across $10^{-3} \le |b| \le 50$.
  - Theorem 3 defining-energy transfer (`u/d^2 -> 2.0000`), full phase-space moving-surface Newton solver ($c_d$, $\partial_{c_d} = -1.00000$, $\int E(f(0)-f_*) < 0 \implies \Delta \ge c d^2$), and $H^1$ $t/2$-split Duhamel decay.
  - Exact `Fraction` verification of all Lemma 5 (3 low-freq, 5 high-freq, height, work, field) and Lemma 6 (5 power-error, echo recursion, raising center, spectral separation) exponents, Theorem 4 & Corollary 7 parameter algebra, `(4.7)` harmonic ratio $(j+1)/j \le 2$, and $400\times 400$ discretized weighted echo operator confirming $O(1/\alpha)$ scaling (not $O(1/\alpha^2)$) for `(4.6)`.
  - Proposition 10 Casimir identity verified through $a=0$ (`max_err = 5.68e-14`) and Schur kernel integral $= 3.000000$.
  - Section 6.1 $\widehat M(\eta) = -4\pi\eta^{-3}\mathbf 1_{\eta>0}$ (`rel_err = 1.45e-6` at $\eta=+100$, one-sided `6.57e-7` at $\eta=-100$), Proposition 11 independent direct quadrature for $(K,r)=(3,1)$ and $(4,2)$ confirming exact closed-form constants (`4.712389`, `8.772982`), phases, and $O(t^{-1})$ remainder, and Section 6.2 Gevrey lower bound.

### Phase B Isolated Relocated Replay & Negative Controls
1. **Relocated Replay with Inputs (`logs/replay_stdout.log`, `logs/replay_stderr.log`):** Mirrored `v2` + all 47 read-only pinned sibling inputs into `replay/relocated mirror/20a_v2_renamed/` (renamed directory inside a path containing a space) and ran unmodified `sh verify/reproduce.sh --with-inputs`:
   - Exit code: **`0`**, stderr: **`0 bytes`**.
   - Closed 16-file `PACKAGE.sha256` + `milestone.json` literal package-relative evidence + malformed-manifest controls: **PASS**.
   - All 47 pinned read-only sibling inputs in `verify/INPUTS.sha256` + verbatim Contract line 3 in `STATUS.md` and `HANDOFF.md`: **PASS**.
   - `diagnostics/exact.py` (including new v2 `local_bounds()` Casimir-at-zero and unequal-window negative controls) and `diagnostics/numeric.py` matched `verify/exact.log` and `verify/numeric.log` byte-for-byte with empty stderr: **PASS**.
   - Dual 3-pass `pdflatex` rebuilds (`verify/build.sh`, `-no-shell-escape`, `SOURCE_DATE_EPOCH=1797681600`, `pass2.aux == main.aux`): **0 final TeX warnings, 0 overfull/underfull boxes, 0 missing glyphs, 0 undefined references**, 18 pages rasterized & margin-checked via Poppler, `"Rung 7 remains open"` verified in PDF text, `verify/build.log` matched byte-for-byte: **PASS**.
   - **Byte-identical PDF via `cmp -s`** against original read-only `frontier_c_k2_sharp_damping_echo_threshold_v2/paper/main.pdf` (`4748dd88f5c28935aae94bc921ca4ae6a6e1eade9acb25ce9e369387afe0d009`): **`rc=0` (IDENTICAL)**.
2. **Standalone Offline Replay (`logs/standalone_stdout.log`, `logs/standalone_stderr.log`):** Ran `sh verify/reproduce.sh` (without `--with-inputs` and without sibling directories) in `replay/standalone_only/`: exit code **`0`**, stderr **`0 bytes`**.
3. **5 Adversarial Negative Controls on `verify/replay.py`:** In disposable copies, tested 1-byte PDF tamper, extra stray file, absolute evidence path in `milestone.json` (with recomputed manifest digest), parent traversal `../escape`, and duplicate evidence entry — **5 / 5 properly REJECTED**.
4. **PDF Page-Link Audit:** Verified every `#page=N` reference across `STATUS.md`, `HANDOFF.md`, and `verify/AUDIT.md` (pages 2, 4, 7, 12, 13, 14, 15, 16, 18) matches exact theorem/table locations in the 18-page PDF.

---

## 6. UTC Timeline & Target Hash/Stat Invariance Proof

### Complete UTC Audit Timeline (`logs/timeline.log`)

| Stage | Event | UTC Timestamp |
|---|---|---|
| Step 1 | START SHA-256 & `stat` pinned for all 17 target files (`hashes/START_*.txt`) | `2026-12-20T15:14:29Z` |
| Phase A | Strictly blind TeX audit started (`paper/main.tex` & `paper/echo.tex` ONLY) | `2026-12-20T15:14:37Z` |
| Phase A | Blind single-threaded Python verification (`scripts/blind_verify_20a_v2.py`, 33/33 PASS) | `2026-12-20T15:27:56Z` – `2026-12-20T15:32:05Z` |
| Phase A | Independent blind hostile TeX referee subagent report received | `2026-12-20T16:11:39Z` |
| Phase A | **BLIND FREEZE** (`blind/BLIND_VERDICTS.md` locked & hashed in `hashes/BLIND_FREEZE_SHA256.txt`) | `2026-12-20T16:13:18Z` |
| Phase B | Unblinded diff (`v1` vs `v2`), metadata, diagnostics, `17C` §3, and provenance check | `2026-12-20T16:13:59Z` |
| Phase B | Isolated relocated replay (`sh verify/reproduce.sh --with-inputs`, exit `0`, `cmp` identical) | `2026-12-20T16:14:17Z` – `2026-12-20T16:14:23Z` |
| Phase B | Standalone replay, 5 negative controls on `replay.py`, and PDF page-link audit | `2026-12-20T16:14:57Z` |
| Step 6 | END SHA-256 & `stat` pinned (`hashes/END_*.txt`) and verified identical to START | `2026-12-20T16:15:11Z` |

### Hash & Stat Invariance Proof

- **Target File Count:** `17` regular files in `recurrence/frontier_c_k2_sharp_damping_echo_threshold_v2/` (`hashes/START_SHA256.txt` & `hashes/END_SHA256.txt`).
- **SHA-256 Invariance:** `cmp -s hashes/START_SHA256.txt hashes/END_SHA256.txt` → **`IDENTICAL` (17/17 files, 0 diffs)**.
- **Stat Invariance (`mode`, `size`, `mtime`, `path`):** `cmp -s hashes/START_STAT.txt hashes/END_STAT.txt` → **`IDENTICAL` (17/17 files, 0 diffs)**.
- **Blind Freeze Integrity (`shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt`):**
  - `blind/BLIND_VERDICTS.md`: **`OK`** (`0b8871ccea29d806dae96df10eb162e7d03f7ca99b06241b365112bdfbb7470e`)
  - `scripts/blind_verify_20a_v2.py`: **`OK`** (`d9ad47bd4d3e723b7a75f509954ec2eee960ca6bca1124bad02559c2899f43e5`)
  - `logs/blind_verify_20a_v2.log`: **`OK`** (`39c582058ad5b11cd840451258b50cf1612d33b7c9898fa089343ac8a1ff8887`)
- **Zero `/tmp` / Zero `git` / Strict Read-Only Isolation:** Verified throughout.
