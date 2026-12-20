# Strict Blind Hostile Cross-Model Audit Report — `frontier_c_superpolynomial_3d_beats` (16C)

- **Target Package**: `recurrence/frontier_c_superpolynomial_3d_beats/` (Frontier C, draft 16C, *Arbitrary finite powers in a compact stellar beat train*, dated 19 December 2026; produced by Codex)
- **Auditor**: Independent hostile cross-model audit (Gemini, 3rd independent model family)
- **Audit Directory**: `recurrence/independent_audit_frontier_c_superpoly_3d_gemini_20261220/`
- **Audit Protocol**: Strict two-phase blind/unblinded hostile audit with SHA-256 + `stat` invariance pinning, zero git commands, zero `/tmp` writes, and isolated replay
- **Overall Verdict**: **PASS (Conditional on stated provisional inputs `10B`/`11A`/`13B`/`15C`)** — **0 Fatal (`F`), 0 Serious Gaps (`SG`), 0 Local Rigor Gaps (`LRG`)**, 5 minor Formal/Subtlety (`FS`) items, and 6 Editorial/Stylistic (`ES`) items. Offline replay passes 100% cleanly (`sh verify/reproduce.sh --with-inputs`), with closed local + input hashes, 0 final TeX warnings, byte-identical PDF via `cmp`, and **zero Rung 7 overclaiming**.

---

## 1. Explicit Severity Counts (Blind vs. Final)

### Taxonomy
- **F (Fatal)**: False theorem, lemma, or identity; broken core proof; sign/factor error invalidating a main conclusion; or irreproducible contradiction.
- **SG (Serious Gap)**: Substantive unproved step, missing essential hypothesis, broken exponent budget, or hidden parameter circularity.
- **LRG (Local Rigor Gap)**: Localized proof gap or incorrect intermediate step/constant requiring a substantive local mathematical repair.
- **FS (Formal / Subtlety)**: Minor implicit hypothesis, quantifier omission, or formal precision slip that does not compromise proof validity and is immediately satisfied by the construction.
- **ES (Editorial / Stylistic)**: Local notation collision, elliptical phrasing, silent absorption of a trivially dominated term, or minor expository omission.

### Summary Table
| Severity | Phase A (Strictly Blind — Frozen) | Phase B (Final — Unblinded) | Delta |
|---|---:|---:|---:|
| **F** (Fatal) | **0** | **0** | `0` |
| **SG** (Serious Gap) | **0** | **0** | `0` |
| **LRG** (Local Rigor Gap) | **0** | **0** | `0` |
| **FS** (Formal / Subtlety) | **5** | **5** | `0` |
| **ES** (Editorial / Stylistic) | **6** | **6** | `0` |

> **Scope & Provisional-Input Boundary**: As explicitly declared in `paper/main.tex` (`\paragraph{Inputs}`, Section 9, bibliography), `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md`, Theorem 1 and Corollary 11 import local analytic drafts (`10B`, `11A`, `13B`, `15C`) as provisional inputs (pinned in `verify/INPUTS.sha256`). All new analytic proofs, spectral constructions, Hamiltonian reductions, Jacobi commutator estimates, finite graph iterations, physical bootstrap allocations, rigid-fit arguments, and sharp obstruction/limit theorems inside `paper/*.tex` are mathematically sound conditional on those explicitly stated imported bounds. **Rung 7 and C-NEG remain explicitly OPEN.**

---

## 2. Full Result-by-Result Audit Table

All **11 numbered results** and all **37 labeled equations** (`1.1`–`1.3`, `2.1`–`2.7`, `3.1`–`3.3`, `4.1`–`4.5`, `5.1`–`5.7`, `6.1`–`6.7`, `7.1`–`7.2`, `8.1`–`8.3`) plus prose sections (`Section 3`, `Section 7.1`, `Section 7.3`, `Section 9`) were verified line by line during Phase A before unblinding.

| # | Result / Section | Source Location | Labeled Equations Verified | Blind Verdict | Final Verdict | Key Adversarial Checks & Findings |
|---|---|---|---|---|---|---|
| **1** | **Theorem 1** (`main`): Finite trains of arbitrary contrast order | `paper/main.tex:63–95`; proof in `paper/physical.tex:3–272` | `(1.1)` `clock`, `(1.2)` `signal`, `(1.3)` `gap`, `(6.1)` `launch`, `(6.2)` `blocks`, `(6.3)` `sumtest`, `(6.4)` `bpowers`, `(6.5)` `compare`, `(6.6)` `full`, `(6.7)` `work` | **PASS** (ES-5) | **PASS** (ES-5) | All signs across Vlasov–Poisson, angular bracket, block pairing, and $\dot Z = -[Z,\widehat H_p] = [Z, GZ+K_{\rm e}]$ exact; $d_1$-cancellation in `(6.4)` verified ($p_0 \le a'/(64d_1)$ kills $(2d_1+1)Mb$); exact 4-term source algebra for $g'=f-f_{\rm a}$; exact rigid-fit scalar $\mathcal F$ and translation control; zero Rung 7 overclaiming. Cutoff force integral $CT_\delta\delta h_0^{1/3} \ll C(1+T_\delta)\delta\varepsilon^{2M}\log(2/\delta)$ silently absorbed in `(6.7)` (ES-5). Conditional on stated provisional inputs. |
| **2** | **Lemma 2** (`spec`): Two isolated lines | `paper/preparation.tex:68–137` | `(2.1)` `Gbound`, `(2.2)` `orders`, `(2.3)` `gapL` | **PASS** (FS-1) | **PASS** (FS-1) | Exact free $S_l^{-1}$ kernel and normalized $2\times 2$ block matrix; consecutive ratio $\frac{(l+1)^2(2l+1)}{l(l+2)(2l+5)} < 1$ verified; endpoint ratio margins $\ge 0.105\eta > \eta/20$ confirmed in exact `Fraction` arithmetic; first-hitting-time monotonicity gives $\varepsilon\downarrow 0$ convergence; $G_2\mathbf 1 > 0$ and overlapping eigenfunctions verified. Degree $l=0$ omitted from `(2.1)` (FS-1). |
| **3** | **Proposition 3** (`prep`): Prepared motion | `paper/preparation.tex:149–253` | `(2.4)` `prepB`, `(2.5)` `conj`, `(2.6)` `monotone`, `(2.7)` `div` | **PASS** (FS-2) | **PASS** (FS-2) | Non-fundamental invertibility $|p\cdot\lambda/(p_1+p_2) - L_0| \le N\eta L_0$; odd-in-$n$ order-2 forcing giving $G B_2|_{\rho=(1,1)} = A_{\rm ax}(G_2\mathbf 1)P_2(z)$; nonlinear pullback sign $[V,w_1]/2$ verified by complex-step ODE integration ($O(\varepsilon)$ convergence to $2.666\times 10^{-5}$ at $\varepsilon=10^{-5}$); exact $C_s$, $H_2(s,z)$, $\ell^1$ bound $2^{d-2}d^2$, and small divisors `(2.7)`. Order-by-order interleaving of $B_j^{\rm const}(\rho)$ and $w_j$ is implicit (FS-2). |
| **S3** | **Section 3** (prose): Reduction to nonzero longitude orders | `paper/preparation.tex:259–396` | `(3.1)` `boot`, `(3.2)` `tangent`, `(3.3)` `trans` | **PASS** (ES-1) | **PASS** (ES-1) | Axial flow frame-change $C^1$ scaling verified as $O(R_0^2) \le C R_0^3$ (using $\det D\Phi_0 = 1$ in 2D); $1/4$-H\"older axial $H_n^{-2}$ conservation bound verified (omitted $O(\varepsilon^{5(N+1)/4})$ remainder from $PB-d_0$, ES-1); $\mathcal J$-unitary intertwiner $U_T = ((1-2\Pi_T)(1-2P_0))^{1/2}$ verified numerically to $4.4\times 10^{-15}$; exact cancellation in $\dot c_T = N_T c_T + O(F)$ with $N_T^2=0$. |
| **4** | **Lemma 4** (`esc:positive`): Positive commutator for axial transport | `paper/escape.tex:30–94` | `(4.1)` `esc:form`, `(4.2)` `esc:jacobi` | **PASS** | **PASS** | Jacobi identity `(4.2)` (including bottom boundary $l=|u|$), $q_l^2-q_{l-1}^2 = \frac{4(u^2-1/4)}{(2l-1)(2l+1)(2l+3)}$, and $[T,z] = 2\operatorname{diag}(q_l^2-q_{l-1}^2)$ verified to $< 10^{-15}$; 60-digit `Decimal` checks confirm $a_{l+1} \le 10(r+1)w_l/l$ (max ratio $0.144$) and $|\Delta^2 a_l| \le 100(r+1)^3 w_l/l^3$ (max ratio $0.075$); polynomial commutator bound exact. |
| **5** | **Proposition 5** (`esc:integrated`): Integrated high degree estimate | `paper/escape.tex:96–223` | `(4.3)` `esc:main`, `(4.4)` `esc:weighted`, `(4.5)` `esc:time` | **PASS** (FS-1, ES-2, ES-3) | **PASS** (FS-1, ES-2, ES-3) | Self-adjoint multiplier $-\mathrm i\operatorname{sgn}(u)A$ yields $+|u|[A,s_0]$ for both signs of $u$ (verified to $10^{-15}$); all three $l$-ranges of `(4.4)` verified; duality for $w^{1/2}$ via $\|w^{-1/2}\Lambda^j f\| \asymp_r \|f\|_{H_n^j} + L^{r/2}\|f\|_{H_n^{j-r/2}}$ exact; pole identity $\|y\|^2-\|zy\|^2 = \|Ty\|^2 + \sum(1-2q_l^2-2q_{l-1}^2)|y_l|^2$ exact to $0.00$; strict DAG order ($H_2$ fixed before $A_{\rm ax}$). Minor symbol collision $a_l$ vs $a$ (ES-2) and phrasing of $C_s$ (ES-3). |
| **6** | **Lemma 6** (`graph`): Graph with a localized error | `paper/graph.tex:60–268` | `(5.1)` `highpass`, `(5.2)` `graphB`, `(5.3)` `graphE`, `(5.4)` `weak`, `(5.5)` `diff` | **PASS** (FS-3, ES-4) | **PASS** (FS-3, ES-4) | Support $5i$ and $(2^M-1)P_* = B_*$, Schur multiplier $\sqrt{uv}/(u+v)$ norm $\le 1/2$, Neumann margin $(2-B_*\eta) > 2(1-4\eta(1+B_*+N))$, shell inverse $\mathcal I_K$ without log loss, exact $E_C$ algebra for $C=C_{\rm f}+Y_h$, 5-derivative kernel gain on self-adjoint $T_{\rm p}$, and low-degree leakage $(1+\beta-11/4)J_* - \beta 2^h = (4-\beta)2^h > M+2$ all exact. Free $s$ quantifier vs $\varepsilon_0(m,s)$ (FS-3) and even cutoff parity on $(1/2,1)$ for $1/(it)$ (ES-4). |
| **7** | **Proposition 7** (`angular`): Angular tracking | `paper/graph.tex:272–419` | `(5.6)` `wenergy`, `(5.7)` `metric` | **PASS** | **PASS** | Weighted duality for $D_1 C D_1^{-1}$ exact; moving-metric exact cancellation `(5.7)` verified both analytically (8-term expansion + $\mathcal J$-identity) and numerically to $1.22\times 10^{-16}$; exponents $11/2-\beta-2=13/8$ and $\beta-1=7/8$ exact; pole-vanishing vector field $\varepsilon(n_1 V_1 + n_2 V_2)$ and longitude orthogonality of $n_j(x_h)_\pm$ exact; bootstrap closes cleanly ($Y \le 2C\varepsilon^{97M} \le \varepsilon^{24M+2}$). |
| **S7.1 & S7.3** | **Subsections 7.1 & 7.3**: Order dependence & extra-threshold ceiling | `paper/boundary.tex:1–111, 213–253` | Summary table, `(6.4)` | **PASS** (ES-3) | **PASS** (ES-3) | Signal upper bound $Cd^{-7/4}$ via $\|Q_0\|_{L^2_\sigma}^2 \le \sqrt\pi/(4\sqrt d)$ and $\lambda_i \le Cd^{-3}$, slow period $\ge cd^3(1+B_*+N)$, physical bound $mb < p_0/10^4 \le 1/160000$, and extra-threshold ceiling $(3+4a-4\omega-a_1-m)/2 < (10-m)/2$ (or $(11-m)/2$ for constant $H_1$) all exact. Summary table states `100` vs Lemma 2's stronger `200` (ES-3). |
| **8** | **Proposition 8** (`polar`): Sharp asymptotic coefficient | `paper/boundary.tex:125–211` | `(7.1)` `threshold`, `(7.2)` `hardy` | **PASS** (FS-4) | **PASS** (FS-4) | Hardy identity `(7.2)` verified to machine precision; exact $r^3$ cancellation gives sharp threshold $u^2 - (r-1)^2/4$ (strict coercivity lost at $r=2|u|+1$, negative tests above) and polynomial factor $h'(1)$ at north pole, confirmed numerically via full-$b_l$ 1D matvec ($N=200{,}000$, $D_0'=8.5$). Simultaneous diagonalization in $D_0'(L)$ for polynomial part noted (FS-4). |
| **9** | **Proposition 9** (`edge:prop`): Phase approximation at the edge | `paper/limits.tex:29–131` | `(8.1)` `edge:small`, `(8.2)` `edge:uniform` | **PASS** (FS-5, ES-6) | **PASS** (FS-5, ES-6) | Uniform $1/2$-H\"older moduli $|s_\pm(E,J)-s_\pm(E,J')| \le C\sqrt{h|J-J'|}$, divided-difference radial period formula (verified via `quad` to $9.58\times 10^{-12}$), strip-measure product $e^2 \ge c\delta^2\varepsilon^7 \implies e \ge c\delta\varepsilon^{7/2}$, both measure criteria, and $\limsup \frac{\log T_\delta}{\log(1/\delta)} \le 2$ as $m\to\infty$ all exact. Implicit $\delta\le 1$ & prose rectangle hypotheses (FS-5) and unstated $\mathcal H$ norm in prose (ES-6). |
| **10** | **Proposition 10** (`range:prop`): Singularity in the speed coordinate | `paper/limits.tex:157–237` | `(8.3)` `range:eq` | **PASS** | **PASS** | Resonance mesh construction, exact sign of $\gamma=0$ uncompressed integral solution, $1/J_0$ cancellation restoring exact $v$-orthogonality, compactness of linearized graph coefficients $B_1', B_2'$ via norm-limit of $\Lambda G_l\Lambda$, and contradiction $j^{-4}I_j/\rho_j \ge j^4/(1-2\gamma)\to\infty$ all exact. |
| **11** | **Corollary 11** (`radial:cost`): Relative phase gradient | `paper/limits.tex:251–352` | — | **PASS** | **PASS** | Radial orbit $a'=2R_2$, $g_0 \asymp_d 1/a'$ on $(0,2a'/3]$ uniformly in $q_0$, $0 \le S_d-D_d \le W_*$, $S_d(g-g_0)^{1/2} \le C_d\sqrt{a'}$, eigenvector error $o(\sqrt{q_0})$ vs mass fraction $\sqrt{q_0}$, $L^6$ gradient error via $L^2$ Poisson + $\dot H^1\hookrightarrow L^6$, and $c_m h'\eta'/(\eta'+e_{h'}) \ge c_m\delta\varepsilon^{-(24M+1)}$ with zero launch increment on $J\le C_m h'$ all exact. Conditional on `15C` Theorem 13. |
| **S9** | **Section 9**: Campaign contract & scope | `paper/main.tex:135–183` | — | **PASS** | **PASS** | Verbatim contract line 3 matches `CONTRACT.md`, `STATUS.md`, `HANDOFF.md`; Requirement 6 explicitly open beyond $T_\delta$; Requirement 7 and equilibrium convergence explicitly open; **Rung 7 remains open.** |

---

## 3. Complete Catalog of Minor Findings (FS / ES)

No Fatal (`F`), Serious Gap (`SG`), or Local Rigor Gap (`LRG`) issues were found in either Phase A or Phase B. All 11 minor findings below are non-blocking polish items from Phase A:

### Formal / Subtlety (`FS`: 5)
1. **FS-1 (`paper/preparation.tex:29–31, 48`; `paper/escape.tex:142, 162–172`)**: Equation `(2.1)` states bounds on $G_l$ for odd $l$ and even $l \ge 2$, omitting $l=0$, while later prose invokes the diagonal three-derivative gain of $G$ on `P G P^{-1}` (and extends $w_l$ to $l=0$ by $w_1$). Harmless because $\sqrt a Q v$ has zero longitude mean (hence zero sphere mean) and area-preserving $P^{-1}$ preserves zero sphere mean, so $l=0$ is never excited (and $G_0$ is bounded by even coercivity anyway).
2. **FS-2 (`paper/preparation.tex:176–234`)**: In Proposition 3, fixing the free constant lines $B_j^{\rm const}(\rho)$ for even $j \ge 2$ is deferred to paragraph 3 after paragraph 1 describes solving through $N$; because $B_j^{\rm const}(\rho)$ feeds into $B_{j+1}(\rho)$, constructing $(B_j, \nu_{j-1}, w_j, B_j^{\rm const})$ must be interleaved inductively in $j=1,\dots,N$. Also concluding $(PB)_j$ is phase-independent from $D_\lambda(PB)_j=0$ at `preparation.tex:218` uses $|p|\le j\le N$ (stated later in `graph.tex:100`). Completely benign since $G B_j^{\rm const}$ is purely axial/constant and leaves $w_j$ unchanged.
3. **FS-3 (`paper/graph.tex:60–72, 179–191`)**: Lemma 6 displays a free Sobolev index $s$ with constants $C_s$, relying on `graph.tex:46` ("at every fixed index used below"). In the Neumann inversion for $\mathcal I_K = \mathfrak D_{S_0}^{-1}$, $\|[S_0,\cdot]_{\rm op}\|_{H_n^s\to H_n^s} \le C_s \varepsilon^2 q'$ makes the smallness threshold $\varepsilon_0$ depend on $s$. Harmless because $\mathcal I_K$ is canonically defined mode-by-mode and Proposition 7 invokes only finitely many fixed indices $s$.
4. **FS-4 (`paper/boundary.tex:125–133, 188–202`)**: In Proposition 8, realizing the exact polynomial limit $h'(1)(u^2-(r-1)^2/4)$ along a single admissible diagonal sequence requires sending $D_0'(L)\to\infty$ slowly enough that both $H e^{D_0'(L)}=o(L)$ and the $O_{D_0',r,u}(H^{-1})$ error from $(z^j-1)y$ vanish simultaneously. Standard diagonalization, completely valid.
5. **FS-5 (`paper/limits.tex:16–20, 35–48, 102–112`)**: In Proposition 9's order-independent bound `(8.2)`, fitting the strip $0 < y < c(\delta\varepsilon)^2$ inside $\Delta J \ge c'\varepsilon^2$ implicitly assumes $\delta$ is bounded above (e.g., $\delta \le 1$; otherwise one obtains $e \ge c\min(\delta,1)\varepsilon^{7/2}$, which still forces $\delta\to 0$ and $\limsup\frac{\log T_\delta}{\log(1/\delta)}\le 2$ as $m\to\infty, \varepsilon\to 0$). Also the geometric rectangle hypotheses appear in the preceding prose rather than inside the proposition statement.

### Editorial / Stylistic (`ES`: 6)
1. **ES-1 (`paper/preparation.tex:296–299`)**: In the Section 3 axial $H_n^{-2}$ estimate, expanding $\Phi(d_0 + y + r(\tau)) - \Phi(d_0 + r(0))$ with $r = PB - d_0 = O(\varepsilon^{N+1})$ yields an additional $O(\varepsilon^{5(N+1)/4})$ Taylor remainder alongside $C\varepsilon^{19M/4}\|y\|$ and $O(\varepsilon^{N+1})$, trivially absorbed into $F$.
2. **ES-2 (`paper/escape.tex:156, 161`)**: Local symbol collision between $a_l = b_l - b_{l-1}$ (`escape.tex:156`) and $a = (d_0)_z/J$ inside $\mathcal V = Q\sqrt a P G P^{-1}\sqrt a Q$ (`escape.tex:161`).
3. **ES-3 (`paper/escape.tex:97–99`; `paper/boundary.tex:16–19`)**: Elliptical phrasing "choose the positive coefficient $C_s$ ... large enough uniformly on the patches" (strictly $C_s(s)$ is a label-dependent function made uniformly large via scalar $A_{\rm ax}>0$); and `boundary.tex:16–19` summarizes the spectral gap with factor `100` where `preparation.tex:111` uses the stronger `200`.
4. **ES-4 (`paper/graph.tex:172–190`)**: Choosing the smooth cutoff on $(1/2,1)$ for the auxiliary $1/(it)$ real-line multiplier to be even makes the convolution kernel real-valued on all frequencies (on the active shell $|t|\ge 1$ where it is evaluated, $1/(it)$ is already conjugate-odd, so self-adjointness is unaffected).
5. **ES-5 (`paper/physical.tex:189, 215–217`)**: In `(6.7)`, the time-integrated cutoff force supremum $C T_\delta \delta h_0^{1/3}$ is silently absorbed into $C(1+T_\delta)\delta\varepsilon^{2M}\log(2/\delta)$ (valid because `(6.4)` implies $2Mb \ll a_*/3$, so $h_0^{1/3} \ll \varepsilon^{2M}$).
6. **ES-6 (`paper/limits.tex:41–43, 116–120`)**: The second measure criterion in Proposition 9 omits explicit mention of the $\mathcal H$ (equivalently spatial $L^2$ force) norm inside the proposition statement, though unambiguous from the proof and `(1.2)`.

---

## 4. Blind-vs-Unblinded Diff

| Aspect | Phase A (Blind — `paper/*.tex` only) | Phase B (Unblinded — full package + replay) | Diff / Reconciliation |
|---|---|---|---|
| **Severity counts** | `F=0, SG=0, LRG=0, FS=5, ES=6` | `F=0, SG=0, LRG=0, FS=5, ES=6` | **Exact match (zero reclassifications, zero new defects in non-TeX files).** |
| **Inventory & structure** | Identified 11 numbered results, 51 total TeX labels (`verify_blind_v4.py`), 5 bibitems, 27 cites, 0 missing refs. | `verify/build.log` confirms 25 pages, 11 numbered results, 37 labeled equations (+ 11 theorem + 3 section = 51 labels). | **100% match.** |
| **Scope & Rung 7 posture** | `paper/main.tex` declares provisional inputs and keeps Rung 7 & future confinement open. | `STATUS.md`, `HANDOFF.md`, `milestone.json` (`unfiled: true`, `review: pending`), `verify/AUDIT.md` all match `paper/main.tex` verbatim including Contract line 3. | **Zero Rung 7 overclaiming; complete alignment across all package documents.** |
| **Diagnostic coverage comparison** | Independent blind Python suite (`blind/verify_blind*.py`) additionally verified: Prop 3 complex-step pullback `[V,w_1]/2`, Sec 3 axial frame-change $O(R_0^2)\le CR_0^3$, Sec 3 intertwiner $U_T$, Lemma 4 60-digit constants (`10`, `100`), Prop 5 time-derivative sign & pole identity, Lemma 6 Schur multiplier $\le 1/2$, Prop 7 moving-metric `(5.7)`, Prop 8 full-$b_l$ + cubic polynomial $[A,h(z)]$, and Prop 9 divided-difference radial period & $\sqrt{h|J-J'|}$ moduli. | Package scripts `verify/exact.py` and `verify/numerical.py` verified exact rational Jacobi identity via square-root-free similarity at $u=d=404{,}010{,}000$, 174 Hardy powers, 101 even spectral ratios, 7 contrast orders, degree-12 rotated spherical quadrature vs rigid rotor, and harmonic radial free-Green-function cancellation controls. | **Complementary and mutually reinforcing; zero contradictions.** |
| **Package self-audit (`verify/AUDIT.md`)** | Did not read during Phase A. | Checked core mathematical guards, replay hygiene, and Toolchain (Python 3.15.0, TeX Live 2026, Poppler 26.02.0); did not flag the 5 FS / 6 ES polish items. | Minor polish items documented transparently here; no mathematical discrepancies. |

---

## 5. Isolated Replay & Verification Summary

- **Staging**: Copied the 22-file target package and all 32 read-only sibling input files pinned in `verify/INPUTS.sha256` into `replay/` mirroring exact relative paths (`scripts/stage_replay.py`, `logs/stage_replay.log`).
- **Package replay (`sh verify/reproduce.sh --with-inputs`)** (`logs/reproduce.log`, duration 12s, exit code `0`, running on Python 3.10.14 / pdfTeX 3.141592653-2.6-1.40.29 TeX Live 2026 / Poppler 26.02.0):
  - `PASS 21 local files and pending receipt. 32 read-only input hashes and verbatim contract.`
  - `PASS exact diagnostics and failing controls` (byte-identical to `verify/exact.log`, empty stderr)
  - `PASS numerical diagnostics and failing controls` (byte-identical to `verify/numerical.log`, empty stderr)
  - `PASS clean rebuild one matches PDF and report byte for byte` (25 pages, letter `612 x 792 pts`, stable `.aux`, 0 final warnings/bad boxes/missing glyphs)
  - `PASS clean rebuild two matches PDF and report byte for byte`
  - Post-cleanup inventory recheck: `PASS 21 local files and pending receipt. 32 read-only input hashes and verbatim contract.`
  - `PASS serial offline replay. Mathematical review remains pending.`
- **Independent standalone build + direct `cmp` against original target PDF** (`logs/standalone_build.log`):
  - `sh verify/build.sh replay/frontier_c_superpolynomial_3d_beats/.build` -> exit code `0`
  - `cmp replay/frontier_c_superpolynomial_3d_beats/.build/main.pdf <target>/paper/main.pdf` -> exit code `0` (**100% byte-identical**, SHA-256 `8eea3e079af9fa53b7a32a1e046601dcfe44a59806fe8d255407718cb2e0b13f`)
  - Direct grep of `.build/main.log` for `warning|overfull|underfull|missing character|undefined reference|^!` -> **`0` matches**

---

## 6. UTC Timeline

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T17:54:15Z` | **Step (1)**: Pinned `START_SHA256.txt` and `START_STAT.txt` for all 22 target files (only `paper/*.tex` paths printed to maintain strict Phase A blinding). |
| `2026-12-20T17:54:15Z` – `18:50:22Z` | **Step (2) Phase A (Strictly Blind)**: Read all 2,098 lines across all 7 `paper/*.tex` files; ran parallel blind TeX adversarial checks and 4 single-threaded blind Python verification scripts (`blind/verify_blind*.py`). |
| `2026-12-20T18:51:43Z` | **Phase A Blind Freeze**: Froze `blind/BLIND_VERDICTS.md` (SHA-256 `31a36c5cdee056b19bb9d96beb4853e45ad1b0f783d0706c40029096a2c0c138`) and all 4 blind scripts into `hashes/BLIND_FREEZE_SHA256.txt` BEFORE opening any non-TeX file. |
| `2026-12-20T18:51:43Z` – `18:52:39Z` | **Step (3) Phase B (Unblinded)**: Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/build.sh`, `verify/replay.py`, `verify/exact.{py,log}`, `verify/numerical.{py,log}`, `verify/build.log`. |
| `2026-12-20T18:52:39Z` – `18:52:50Z` | **Isolated Replay**: Staged target + 32 verified sibling inputs into `replay/` and executed `sh verify/reproduce.sh --with-inputs` (exit `0`, 12s). |
| `2026-12-20T18:52:50Z` – `18:53:35Z` | **Standalone Build & `cmp`**: Ran standalone `verify/build.sh` in `replay/.../.build`, confirmed `cmp` byte-identity against original `paper/main.pdf` and `0` TeX warnings. |
| `2026-12-20T18:53:35Z` | **Step (4) END Pin & Invariance Check**: Pinned `END_SHA256.txt` and `END_STAT.txt` for all 22 target files; confirmed `cmp START END = IDENTICAL` for both SHA-256 and `stat`, and confirmed `BLIND_FREEZE_SHA256.txt` intact. |
| `2026-12-20T18:53:43Z`+ | Finalized `REVIEW_FRONTIER_C_SUPERPOLY_3D.md` inside audit directory. |

---

## 7. Hash Invariance Proof & Audit Artifacts

### Target Read-Only Invariance (`recurrence/frontier_c_superpolynomial_3d_beats/`, 22 files)
- `hashes/START_SHA256.txt` SHA-256 (`17:54:15Z`): `0c4b3d8aaf68b8a3dccda634e2d7ce8efaf0324f35031774b9cda958ede16c6e`
- `hashes/END_SHA256.txt` SHA-256 (`18:53:35Z`): `0c4b3d8aaf68b8a3dccda634e2d7ce8efaf0324f35031774b9cda958ede16c6e`
- `cmp START_SHA256.txt END_SHA256.txt`: **IDENTICAL (exit 0)**
- `hashes/START_STAT.txt` SHA-256 (`17:54:15Z`, covering exact byte size, `mtime_ns`, and octal `mode` of all 22 files): `2a3e48d70904a87909a270661d7d69179ea99efa1eeb3eedac4b11d6419e23cc`
- `hashes/END_STAT.txt` SHA-256 (`18:53:35Z`): `2a3e48d70904a87909a270661d7d69179ea99efa1eeb3eedac4b11d6419e23cc`
- `cmp START_STAT.txt END_STAT.txt`: **IDENTICAL (exit 0)**

### Blind Freeze Immutability
- `hashes/BLIND_FREEZE_SHA256.txt` SHA-256 (`18:51:43Z`): `5ca80a5d9a99dbcb820ce83307565466904d5e983453ca829dd796b81e2652a0`
- `blind/BLIND_VERDICTS.md` SHA-256: `31a36c5cdee056b19bb9d96beb4853e45ad1b0f783d0706c40029096a2c0c138` (`shasum -a 256 -c` -> `OK` for all 5 files in `blind/` at `18:53:35Z`)

### Isolation Compliance
- Zero `git` commands executed.
- Zero writes to `/tmp` (`TMPDIR` pinned inside audit directory; no shell here-docs used; all scripts written via `write_file`).
- Zero edits to target package, sibling directories, registries, or shared handoffs.
- All audit artifacts confined strictly inside `recurrence/independent_audit_frontier_c_superpoly_3d_gemini_20261220/`:
  - `REVIEW_FRONTIER_C_SUPERPOLY_3D.md` (this report)
  - `blind/BLIND_VERDICTS.md` and `blind/verify_blind{,_v2,_v3,_v4}.py`
  - `hashes/{START,END}_{SHA256,STAT}.txt` and `hashes/BLIND_FREEZE_{SHA256,STAT}.txt`
  - `scripts/{pin_hashes,stage_replay}.py`
  - `logs/{start_pin,verify_blind*,blind_freeze,stage_replay,reproduce,standalone_build,end_pin}.log`
  - `replay/` (isolated replay tree)
