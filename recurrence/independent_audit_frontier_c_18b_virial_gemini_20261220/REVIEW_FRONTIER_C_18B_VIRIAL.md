# Independent Cross-Model Hostile Audit Report — Frontier C · 18B (`frontier_c_17a_virial_recurrence_test`)

- **Target Package:** `recurrence/frontier_c_17a_virial_recurrence_test/` (Frontier C · 18B — *Virial tests for stellar echoes and the cost of a static shift*, authored by Codex, 19 December 2026)
- **Auditor:** Independent 3rd model family (Gemini, high-reasoning hostile cross-model audit)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_18b_virial_gemini_20261220/`
- **Protocol:** Strictly blind Phase A (`paper/*.tex` only + fresh blind numerical/symbolic Python verification + cryptographic freeze of `blind/`) $\to$ Unblinded Phase B (full package inspection + isolated mirrored replay `sh verify/reproduce.sh --with-inputs` + direct `cmp` PDF verification) $\to$ START/END SHA-256 & `stat` invariance confirmation.
- **Isolation Compliance:** Read-only target and sibling directories (100% hash & stat invariant), zero `git` commands executed, zero `/tmp` writes (`TMPDIR` confined inside audit directory, zero shell here-docs), zero shared registry/handoff modifications.

---

## 1. Executive Verdict & Finding Counts (Blind vs. Final)

**Overall Verdict: MATHEMATICALLY SOUND & REPRODUCIBLE (Conditional on explicitly declared 17A linear/spectral inputs \eqref{eq:obs} and radial premise (R); 0 Fatal Errors, 0 Serious Gaps, 3 Locally Repairable Gaps, 0 False Statements, 13 Editorial Slips).**

Every core theorem, sign, $4\pi$ factor, numerical constant ($3/4$, $1/2$, $2$, $4$, $16$), Jacobian determinant, commutator sign, rearrangement/free-boundary exponent, and ODE decay/lifetime exponent was independently re-derived from scratch and cross-checked numerically (`42/42 PASS`) and symbolically in SymPy (`13/13 PASS`). Isolated offline replay (`sh verify/reproduce.sh --with-inputs`) passed all closed hash inventories, all 4 paired-control diagnostics, 0 final TeX warnings/bad boxes/missing characters, and produced a **byte-identical** 20-page PDF verified via `cmp`. There is **zero Rung 7 overclaiming** anywhere in the manuscript or metadata.

| Category | Meaning | Phase A (Blind) | Phase B (Final) | Delta (Final $-$ Blind) |
|---|---|---:|---:|---:|
| **F** | Fatal error (false theorem or unrepairable core proof breakdown) | **0** | **0** | 0 |
| **SG** | Serious gap (major missing ingredient or wrong sign/exponent/constant) | **0** | **0** | 0 |
| **LRG** | Local repairable gap (under-specified hypothesis or omitted technical justification, locally fixable) | **3** | **3** | 0 |
| **FS** | False statement (false claim in prose, remark, or subsidiary statement) | **0** | **0** | 0 |
| **ES** | Editorial / minor clarity slip / compressed standard step | **13** | **13** | 0 |

---

## 2. Full Result-by-Result Verification Table

| # | Result / Component | Source Location | Conditional On | Blind Verdict | Final Verdict | Key Independent Checks |
|---|---|---|---|---|---|---|
| 0 | **Setting, Virial $I''=V$, Rigid-Motion Force Distance** | `paper/main.tex` Sec. 1 (L51–115) | Unconditional | PASS | **PASS** | All $4\pi$ cancellations in $(U_b,Z)_\HH=-\int bZ\,dz$, $\EE(f)=\EE(f_*)-q^2/2$, $I''=4\EE+\|U\|_\HH^2=V$, and Newton-shell maximization of radial convolution at zero displacement verified exact. |
| 0b | **Static Margin $\|\mathcal M\|\le 3/4$** | `paper/main.tex` Sec. 1 (L149–168) | Unconditional (no (R)) | PASS | **PASS** | $D^2Y=-(4\pi\rho_*+U_*'/r)Y$ and Sturm--Liouville identity verified symbolically; $\int pw^2\,dv=\rho_*$ verified symbolically & numerically ($3.47\times 10^{-18}$); explicit discretized $\mathcal M$ on $k=2$ Lane--Emden polytrope gives $\lambda_{\max}(\mathcal M)=0.586695\le 0.75$ (negative control dropping $N$ gives $3.481269>1$). ES-2. |
| 1 | **Theorem 1 (`thm:cost`) & Static Scaling $f_\lambda$** | `paper/main.tex` Sec. 2 (L170–279) | Linear input \eqref{eq:obs} | PASS | **PASS** | $\int J\chi\,dz=\frac12\|A\|_\HH^2$ exact (SymPy rational `256/255255` + non-polynomial test $1.39\times 10^{-17}$); adjoint domain of $L(t)^*N\chi$ verified; \eqref{eq:var} & \eqref{eq:rate} $V_2(C;[T,T+H])^2\ge cH(d_q-C_2/H)_+^4$ exact; static $f_\lambda$ achieves $\|U_\lambda\|_\HH=D_*\lambda^{-1/2}$ ($4.44\times 10^{-16}$), $O(|\lambda-1|^2)$ $L^2$-remainder, and $V_2^2\asymp H|\lambda-1|^4$ with zero two-time force distance; $q=0$ negative control gives $d_0=0$. ES-4. |
| 2 | **Theorem 2 (`thm:local`)** | `paper/spatial.tex` Sec. 3 (L1–80) | Linear input \eqref{eq:obs} | PASS w/ LRG-1 | **PASS w/ LRG-1** | $a_P(r)/r$ Lipschitz across $r=0$ (`1 - r/h_1` on central cell, $2.22\times 10^{-16}$) & cell boundaries; 8-cell decomposition exact (`3.79e-19`, SymPy rational sum `256/255255`; omitting $r<p_0$ fails at `2.94e-4`); \eqref{eq:spatial} (incl. factor-2 zero-crossing lemma) & dyadic tail equivalence exact. **LRG-1:** \eqref{eq:localvar} needs closed intervals $[s_k,t_k]$ with disjoint interiors (confirmed against 17A `transfer.tex` L228). ES-1, ES-5. |
| 3 | **Theorem 3 (`thm:finite`)** | `paper/main.tex` Sec. 4 (L286–582) | Linear input \eqref{eq:obs} | PASS | **PASS** | Scattering state $b_-$, Duhamel full linear group with $OJ=0$, $H\le C\delta L_T$, central passage \eqref{eq:passage} ($C_{\text{eff}}\le 0.5466$ on real $k=2$ orbits across $\varrho\in[0.005,0.8]$), $D_T=C\delta\sqrt{L_T Z_T}$, tangent $|v|\,|u_s|/r\le C|u|$ (max ratio $2.0$), divided-difference period vs ODE ($8.15\times 10^{-12}$), coalescence det $-\frac12(P_0''(u))^2$ (SymPy exact), $\ell$-preserving $D^2\Phi_\tau^0[Y,u]$, $J_1$ closing at $\delta\le\delta_m(1+T)^{-5/2}(\log(2+T))^{-1/2}$, virial signs \eqref{eq:signs}, and countable $q>0$ extension all verified exact. ES-6, ES-7, ES-8. |
| 4 | **Instantaneous Chart & Definition 4 (`def:class`)** | `paper/main.tex` Sec. 5.1 (L595–705) | Unconditional | PASS | **PASS** | Measure $m$ Jacobian (SymPy exact), $2P_0''=4\pi\rho_*+M_*/r^3>0$ ($2.66\times 10^{-11}$, SymPy exact) and $P_0'''<0$, $-\partial_c\om\ge c_0>0$, $|s_c|\le Cs/c$, cone $du\,dy\asymp dz$, $|F_e|+d|\partial_c F_e|\le C_K$, and $B(\sqrt{\cdot})\in C^0_t C^2_s$ exact. (See LRG-3 for $F_\ell$.) |
| 6 | **Lemma 6 (`lem:drift`)** | `paper/main.tex` Sec. 5.2 (L727–833) | Def. 4 | PASS | **PASS** | $B_r=-4\pi\int wg\,dv$, $\int s^{3/2}|b'|^2\,ds=j^2/2$, \eqref{eq:Y}, \eqref{eq:div} verified to $2.55\times 10^{-7}$ (frozen Jacobian fails at $0.34$); exact cancellation of $d$ in $mY_a,mY_c$; angle-independent $b'(a),b'(c)$ drop from $dY_\theta$; Young $L^2*L^{6/5}\to L^3$; $\beta=3/4$ weights; Abel integral \eqref{eq:abel} $\le 2\pi$; \eqref{eq:chart}, \eqref{eq:physical}, \eqref{eq:gron} exact. |
| 7 | **Cone Bounds \eqref{eq:interp} & Lemma 7 (`lem:shear`)** | `paper/main.tex` Sec. 5.3 (L834–920) | Def. 4 | PASS w/ LRG-2 | **PASS w/ LRG-2** | 3-ray Gagliardo--Nirenberg $\|\nabla g\|_3^2\le CG\|g\|_{W^{2,6}}$, weighted cone bound $\|z_0^{-3/4}g\mathcal J\partial_c g\|_2\le C\eps G$ (verified in all 3 regimes incl. $v_*=u$, max $C_{\text{cone}}=0.1410$), exact positive free commutator $\mathcal Q'_{\text{free}}=-\int\om_c g^2\,dz>0$ (verified numerically to $10^{-6}$), and $R_1, R_2$ bounds exact. **LRG-2:** $a\ge\sigma$ cutoff, time-mollification commutator with $\om$, and continuity of $\mathcal Q(t)$. ES-10. |
| 8 | **Lemma 8 (`lem:window`)** | `paper/main.tex` Sec. 5.4 (L922–1035) | Linear input \eqref{eq:obs}, Def. 4 | PASS w/ LRG-3 | **PASS w/ LRG-3** | Exact sign check of $\partial_t A_1^\flat=Z$ and $L(t)$ evolution of $u-pNA_1^\flat$, $H^{1/8}$ Fourier velocity-averaging compactness, and weak-limit contradiction exact. **LRG-3:** Global distributional validity of \eqref{eq:physical} across $\{a=0\}\cup\{d=0\}$ via $|F_\ell|\le C_K$. ES-11. |
| 5 | **Theorem 5 (`thm:shear`)** | `paper/main.tex` Sec. 5.1 & 5.4 (L706–726, L1037–1068) | Linear input \eqref{eq:obs}, Def. 4 | PASS w/ LRG-2, 3 | **PASS w/ LRG-2, 3** | Forward triangular window correction $\mathcal P(t)$, $\mathcal P'\ge (c_1/2)G^2$, $|\mathcal P|\le CG^{3/2}$, \eqref{eq:bulk}, \eqref{eq:projected}, and separated sample bound \eqref{eq:samples} exact (modulo LRG-2, LRG-3). ES-9. |
| 9 | **Theorem 9 (`thm:escape`) & Launch Compatibility** | `paper/main.tex` Sec. 6 (L1070–1296) | Static gap (lower); \eqref{eq:obs} (time cap) | PASS w/ LRG-2, 3 | **PASS w/ LRG-2, 3** | Fixed-$\ell$ rearrangement \eqref{eq:sort}--\eqref{eq:gain} ($Q_*''(f_*)=1/p$ exact in SymPy; numerical gain/$\eta^2\to 0.499$), topological disk monotonicity of $m_f$, $S^1$ $4/5$-interpolation, \eqref{eq:staticcontrol} contradiction, exact \eqref{eq:lowerA} algebra & $q^2\le\|\mathcal M\|\eta^2$, free-boundary $z_b^6\le C_K G^2\implies z_b^{3/5}G^{4/5}=G$ (tested on moving cutoff), lifetime integral $\int_\RR(\eta^4+|x|^{4/3})^{-1}\,dx=(3\pi/\sqrt{2})/\eta$ (SymPy & quad exact), and launch compatibility with Def. 4 all verified. ES-12. |
| 10 | **Corollary 10 (`cor:variation`)** | `paper/variation.tex` Sec. 7 (L1–82) | Hypotheses of Thm. 5 | PASS w/ LRG-2, 3 | **PASS w/ LRG-2, 3** | Physical $\partial_t F=F_e N_U B-\av{Y\cdot\partial g}$, signed cube-root integration of $G\le C|\mathcal P|^{-2/3}\mathcal P'$, sharp AC inequality $|v(b)-v(a)|^2\le 4\int|vv'|\,dt$ (factor 4 sharp, 50 random curves $\le 4$), half-line decay $G=O((t-t_0)^{-3/2})$ & $\|f-f_\infty\|_2+\|U-U_{f_\infty}\|_\HH=O((t-t_0)^{-1})$, and weak stationarity of $f_\infty$ exact (modulo LRG-2, LRG-3). ES-13. |
| 11 | **Package Metadata, Diagnostics & Replay** | `STATUS.md`, `HANDOFF.md`, `milestone.json`, `diagnostics/*`, `verify/*` | Offline serial replay | (Blinded) | **PASS** | 20/20 `PACKAGE.sha256`, 19/19 `milestone.json` evidence bindings, 10/10 `verify/INPUTS.sha256` & verbatim contract line 3, 4/4 diagnostics + `REJECT` controls, 0 final TeX warnings, byte-identical PDF via `cmp`, exact `STATUS.md` PDF page anchors, zero Rung 7 overclaim. |

---

## 3. Detailed Findings Catalog

### Locally Repairable Gaps (LRG: 3)

1. **[LRG-1] Under-specified disjointness in Theorem 2 \eqref{eq:localvar} (`paper/spatial.tex` L44–48, L67–71):**
   - **Statement:** *"For $n$ disjoint ordered pairs in $I$ with field distances at least $d>0$ in $\HH$, if $4Kh_1\le d/(4\sqrt R)$ then $\sum_{P\in\mathcal P} V_2(F_P;I)^2\ge nd^2/(16R)$."*
   - **Defect & Counterexample:** Taken literally, disjoint ordered pairs $(s_k,t_k)\in I^2$ ($s_k<t_k$) allow nested or overlapping closed intervals $[s_k,t_k]$ (e.g., $s_1<\dots<s_n<t_n<\dots<t_1$ clustered near a single pair $(s_*,t_*)$ with $\|U(s_*)-U(t_*)\|_\HH>d$ on a bounded interval $I$). On every non-stationary orbit with $d(I)>d$, the LHS is finite (each $F_P$ is $K$-Lipschitz on bounded $I$) while the RHS $nd^2/(16R)\to\infty$ as $n\to\infty$.
   - **Proof requirement & 17A comparison:** The proof (`spatial.tex` L67–71) applies \eqref{eq:spatial} to each pair's closed interval $[s_k,t_k]$ and concatenates the resulting partitions, which requires the closed intervals $[s_k,t_k]$ to have **disjoint interiors** ($s_1<t_1\le s_2<t_2\le\dots\le s_n<t_n$). Unblinding in Phase B confirmed that Theorem 1 (`main.tex` L197) explicitly states *"with disjoint interiors in $I$"* and 17A's `transfer.tex` L228 explicitly states *"ordered disjoint pairs $t_i<s_i<t_{i+1}$"*, whereas 18B's `spatial.tex` L44 compressed this clause.
   - **Local repair:** Replace *"For $n$ disjoint ordered pairs in $I$"* with *"For $n$ ordered pairs $(s_k,t_k)$ in $I$ whose closed intervals $[s_k,t_k]$ have disjoint interiors"*.

2. **[LRG-2] Distributional differentiation of $\mathcal Q$, continuity of $\mathcal Q(t)/\mathcal P(t)$, and $a$-truncation (`paper/main.tex` L909–919, L1045–1068, L1261–1267; `paper/variation.tex` L33–45, L56–63):**
   - **Omissions:** (i) Lemma 7 truncates the triangle with an outer cutoff and $d=\tau$, omitting $a\ge\sigma>0$ (needed for compactness inside $\{0<a<c<A_1\}$ where $Y_a,Y_c,Y_\theta$ are bounded; produces zero boundary terms since there is no $a$-derivative and passes to $\sigma\to 0$ by DCT). (ii) Time-mollifying $g$ at fixed $(a,c,\theta)$ yields commutator $E_\delta=\partial_\theta(\om g_\delta-\eta_\delta*(\om g))$, whose pairing $\int\chi_\tau g_\delta\mathcal J\partial_c E_\delta m$ vanishes in $L^1_t$ using only $\om,\om_c\in L^\infty$ (from $P\in L^\infty_t C^3_s$; no $\partial_t\om_c$ or $b\in C^3$ needed). (iii) Endpoint evaluation of $\mathcal P(t_1-L)-\mathcal P(t_0)$ and monotone integration $\Phi(\mathcal P(b))-\Phi(\mathcal P(a))\ge\int_a^b\Phi'(\mathcal P)\mathcal P'_{ac}\,dt$ require continuity of $t\mapsto\mathcal Q(t),\mathcal P(t)$ and noting that any singular Radon measure $\mu_s\ge 0$ in $\mathcal P'$ acts favorably for increasing primitives $\Phi$.
   - **Local repair:** From Definition 4, $b\in C^0_t C^2_s\implies m\in C^1_t$ and $j\in C^0_t$; classicality of $f$ and chart continuity give $g\in C^0_t L^2(\mathcal D)$, whence \eqref{eq:interp} applied to $g(t)-g(s)$ yields $\nabla g\in C^0_t L^3(\mathcal D)$ and therefore $t\mapsto\mathcal Q(t),\mathcal P(t)\in C^0_t$.

3. **[LRG-3] Global distributional validity of \eqref{eq:physical} and $D_U F=0$ across $\{a=0\}\cup\{d=0\}$ (`paper/main.tex` L822–825, L967–971, L1018–1025; `paper/variation.tex` L27–32, L72–76):**
   - **Omission:** Lemma 8 (Fourier velocity averaging on $\RR\times\RR^6$) and Corollary 10 (Bochner $W^{1,1}_t L^2_z$ variation of $F$ and weak stationarity $\int_{\RR^6} F D_U\chi\,dz=0$ for arbitrary non-spherical $\chi\in C_c^\infty(\RR^6)$) use \eqref{eq:physical} and $D_U F=0$ globally in $\mathcal D'(\RR^6)$ across the degenerate sets $\{a=0\}$ and $\{d=0\}$. The manuscript checks $|F_e|\le C_K$ (`main.tex` L691) but omits $|F_\ell|\le C_K$, which is needed to exclude singular distributions along $\{a=0\}\cup\{d=0\}$.
   - **Local repair:** Differentiating $\ell=2ae-P(a)=2ce-P(c)$ at fixed $e$ gives $F_\ell=d^{-1}(F_c/P[a,c,c]-F_a/P[a,a,c])$, which is bounded by $C_K$ via $F\in C^{1,1}(a,c)$, $F_a=F_c$ on $a=c$, and $P\in C^3$. Hence $F$ and $g=f-F$ are globally Lipschitz on $\RR^6$, so $D_U F=0$ and \eqref{eq:physical} hold globally in $\mathcal D'(\RR^6)$ without singular terms.

### Editorial / Minor Clarity Slips (ES: 13)

- **ES-1** (`spatial.tex` L12): $a_P(0)$ is an indeterminate $0^2\cdot\infty$ when $0\in P$; extend continuously by $a_P(0)=0$.
- **ES-2** (`main.tex` L80–82, L165–167): Implicit $Z(\infty)=0$ normalization in $(U_b,Z)_\HH=-\int bZ\,dz$ when $\int b\ne 0$; $\HH$ vs $\HH_R$ notation in Static Margin (isometric via zero extension beyond $R>R_*$).
- **ES-3** (`main.tex` L84, L120): "All fields here are real" vs complexified spectral problem $(-i\xi+D)b=-pDU_b$.
- **ES-4** (`main.tex` L190–191, L203–204): Implicit spherical symmetry of cutoff $\chi$; "a height bound" listed among Theorem 1 \eqref{eq:rate} dependencies is unused there.
- **ES-5** (`spatial.tex` L6, L42–44, L66–67): Terminology shift ("fitted force diameter" vs "optimized force distance"); existential phrasing "for one fixed cell on one fixed dyadic partition"; implicit global box confinement when passing to tails $I=[T,\infty)$.
- **ES-6** (`main.tex` L296, L305): Constant $C_m$ in $\|h_0\|_{C^1}\le C_m\delta(1+T)$ is not listed alongside $K_m,c_m,\delta_m$ in L296.
- **ES-7** (`main.tex` L347, L565–579): Countable added-packet tolerance also depends on $\delta$ (and $A(0)$) as well as $T$; preserving exact launch positive set $\{f_*>0\}$ relies on keeping the countable sequence on a compact interior patch away from $E=e_c$ and smallness of $\delta_m$ at L347.
- **ES-8** (`main.tex` L444–445, L468–477, L576): Implicit smooth extension of $P_0(s)$ across $s=0$ for IFT at $(u,v_1^2)=(0,0)$; minor wording ("essential supremum" at L444–445; implicit Lipschitz $\nabla U_f$ at L576).
- **ES-9** (`main.tex` L710–711): "For raw data the same bound, with a larger constant, holds for $\int_{t_0}^{t_1}|V|^2\,dt$" refers to the same RHS $C(G(t_0)^{3/2}+G(t_1)^{3/2})$, not $|V|^{3/2}$ at endpoints.
- **ES-10** (`main.tex` L865–866): In \eqref{eq:interp}, the $v_*=u$ branch uses $D_0^2\le\eps^2$ from $\|g\|_{C^{1,3/4}(\mathcal D)}\le\eps$, left unstated alongside $u\le A_1$.
- **ES-11** (`main.tex` L995–1025): Lemma 8 weak-limit passage leaves $Nu(0)=u(0)$ (from uniform-in-time $\Pi_{U_n}\to\Pi$ at $t=0$) and $\HH\hookrightarrow L^2(\text{band},dz)$ strong convergence of $Z_n$ implicit.
- **ES-12** (`main.tex` L1175–1195, L1278–1283): Proof of \eqref{eq:staticcontrol} uses equal mass $\int f=\int f_*$ (from raw data) implicitly for $D_A\to 0$ and zero exterior field; launch compatibility compresses rotational invariance of $\Pi_U$ in $y\in\RR^2$ and Morrey $W^{2,6}\hookrightarrow C^{1,1/2}$ + Hölder interpolation to $C^{1,3/4}$.
- **ES-13** (`variation.tex` L47–48): $|v|+|v'|\le CG$ cites \eqref{eq:projected} for both terms, whereas $|v'|\le j\le CG$ uses Section 5.2 (L731).

---

## 4. Blind-vs-Unblinded Diff

Comparing the frozen Phase A verdict file (`blind/BLIND_VERDICTS.md`, SHA-256 `6e84fcfd77c2324c257df75e32e8f6b88c87e6e5235174afc21227e1ede8ada5`) against Phase B unblinded inspection:

1. **Zero verdict reversals or count changes:** Blind counts `(F=0, SG=0, LRG=3, FS=0, ES=13)` remained 100% unchanged after unblinding.
2. **Corroboration of LRG-1 from 17A input:** Unblinding `verify/INPUTS.sha256` and inspecting the pinned 17A manuscript (`frontier_c_infinite_echo_train_cneg/paper/transfer.tex` L228) showed that 17A explicitly wrote $t_i < s_i < t_{i+1}$ for its Theorem 4 disjoint pairs, confirming that 18B's Theorem 2 (`spatial.tex` L44) inadvertently omitted the disjoint-interval ordering clause.
3. **17A Cross-Reference Audit:** Every citation to `\cite{train}` in 18B (`Lemma 3`, `Section 2.2`, `(2.3)`, `Theorem 4`, `Theorem 5`) matches the exact theorem/equation numbering and mathematical statements of the pinned 17A manuscript (`transfer.tex`).
4. **Honesty & Scope Alignment:** `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` accurately mirror the manuscript's conditional scope, list `"unfiled": true` and `"review": {"status": "pending"}`, include the exact verbatim Contract Line 3, match all PDF page anchors (`pages 3, 5, 10, 11, 15, 18`), and consistently declare **Rung 7 remains open**.
5. **Diagnostics vs. Blind Independent Checks:** The package's 4 stdlib Python diagnostics (`exact.py`, `spatial.py`, `passage.py`, `windows.py`) are genuine, non-tautological rational/numerical formula checks with meaningful `REJECT` controls. Our independent blind suite (`blind/blind_verify.py` + `blind/blind_symbolic.py`) substantially extended coverage by numerically integrating the full 3D $k=2$ Lane--Emden polytrope, explicitly constructing and diagonalizing $\mathcal M$ ($\lambda_{\max}\approx 0.5867 \le 0.75$ vs $3.4813$ without $N$), testing central passages \eqref{eq:passage} and static scaling $f_\lambda$ on the actual polytrope, checking the $v_*=u$ branch of \eqref{eq:interp}, and checking fixed-$\ell$ rearrangement & moving-cutoff free boundary on discretized phase grids.

---

## 5. Independent Blind Verification & Isolated Phase B Replay Summary

### Phase A Blind Verification (`blind/`)
- `blind/blind_verify.py` (single-threaded, `python3 -B`): **42/42 PASS** (`logs/blind_verify.log`).
- `blind/blind_symbolic.py` (SymPy 1.14.0, single-threaded, `python3 -B`): **13/13 PASS** (`logs/blind_symbolic.log`).

### Phase B Isolated Replay (`replay/`)
- Mirrored `frontier_c_17a_virial_recurrence_test/` plus all 10 read-only sibling files pinned in `verify/INPUTS.sha256` into `replay/` preserving relative paths.
- Executed `sh verify/reproduce.sh --with-inputs` inside `replay/frontier_c_17a_virial_recurrence_test/` (`logs/phaseB_reproduce.log`):
  - `PASS 20 package hashes and 19 evidence bindings` (pre- and post-build)
  - `PASS 10 read-only input hashes and verbatim contract` (pre- and post-build)
  - All 4 diagnostics (`exact.py`, `passage.py`, `spatial.py`, `windows.py`) reproduced paired `.log` outputs byte-for-byte with all `PASS` and `REJECT` assertions passing
  - Two disjoint clean 3-pass `pdflatex` builds (`first`, `second`) both matched archived `paper/main.pdf` byte-for-byte
  - `PASS final TeX log with zero warnings, bad boxes or missing characters`
  - `PASS 20 pages with text, raster ink and clear trim margins`
  - `PASS 66 distinct TeX labels and 2 bibliography entries`
  - `PASS serial offline replay`
- Independent 3-pass `pdflatex` + direct `cmp` check (`logs/phaseB_manual_cmp.log`):
  - `CMP_PDF=BYTE_IDENTICAL`
  - `SHA256 = 6f94f5bde97a927d730168d77b21a5873f20b7d720dee43cc44f2c1c77d73192`
  - `FINAL_TEX_WARNINGS=0`

---

## 6. UTC Timeline

| UTC Timestamp | Phase | Event |
|---|---|---|
| `2026-12-20T06:09:10Z` | Setup | Pinned START SHA-256 and `stat` of all 21 target files into `hashes/START_SHA256.txt` and `hashes/START_STAT.txt`. |
| `2026-12-20T06:09:10Z`–`06:39:41Z` | Phase A (Blind) | Read every line of `paper/main.tex` (1348 L), `paper/spatial.tex` (80 L), `paper/variation.tex` (82 L); ran parallel hostile subagents (Sec 1–3 returned `06:23:17Z`, Sec 4 returned `06:27:47Z`, Sec 5–7 returned `06:39:41Z`) plus independent blind Python verification (`blind_verify.py` 42/42 PASS, `blind_symbolic.py` 13/13 PASS). |
| `2026-12-20T06:41:25Z` | Phase A Freeze | Wrote `blind/BLIND_VERDICTS.md`, set `blind/*` to `0444`, froze and SHA-256 hashed `blind/` into `hashes/BLIND_FREEZE_SHA256.txt` prior to unblinding. |
| `2026-12-20T06:42:14Z`–`06:42:20Z` | Phase B (Unblinded) | Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`, `diagnostics/*`; mirrored target + 10 sibling inputs into `replay/`; ran `sh verify/reproduce.sh --with-inputs` (100% PASS). |
| `2026-12-20T06:42:20Z`–`06:43:31Z` | Phase B Extra Checks | Ran direct 3-pass `pdflatex` + `cmp` (`BYTE_IDENTICAL`, 0 warnings), verified 17A `transfer.tex` cross-references and `STATUS.md` PDF page anchors. |
| `2026-12-20T06:43:31Z` | END Pin & Invariance | Pinned END SHA-256 and `stat` of all 21 target files (`hashes/END_*.txt`); confirmed 100% byte-identical match to START and 100% invariance of frozen `blind/` hashes. |
| `2026-12-20T06:44:00Z` | Completion | Wrote final audit report `REVIEW_FRONTIER_C_18B_VIRIAL.md`. |

---

## 7. Hash & Stat Invariance Confirmation

All 21 files in `recurrence/frontier_c_17a_virial_recurrence_test/` remained **100% byte-identical and metadata-identical** (`size`, `mtime_ns`, `mode`, `type`) from START to END, and the frozen Phase A `blind/` directory remained **100% unchanged** post-freeze:

| Manifest File | SHA-256 | Comparison |
|---|---|---|
| `hashes/START_SHA256.txt` | `a00417660b9698151f2813b57db0bcdbe1e6ff61ca3c01c5534876461e5b5753` | — |
| `hashes/END_SHA256.txt` | `a00417660b9698151f2813b57db0bcdbe1e6ff61ca3c01c5534876461e5b5753` | **`cmp`: IDENTICAL** |
| `hashes/START_STAT.txt` | `5f59e82f1e15bfa61892ddbce9205385cb0b1c9fd20ea639e5823a298fc0ffcf` | — |
| `hashes/END_STAT.txt` | `5f59e82f1e15bfa61892ddbce9205385cb0b1c9fd20ea639e5823a298fc0ffcf` | **`cmp`: IDENTICAL** |
| `hashes/BLIND_FREEZE_SHA256.txt` | `55da3c2491f35126414535d1872aa2d3fe7b2f4f634d2c0e74761fb0faaf35a9` | **`cmp` vs post-Phase-B check: IDENTICAL** |

Frozen `blind/` file digests (recorded `2026-12-20T06:41:25Z` before unblinding):
- `6e84fcfd77c2324c257df75e32e8f6b88c87e6e5235174afc21227e1ede8ada5  blind/BLIND_VERDICTS.md`
- `413b2993c07de985885816cdbb42c8005bf4f7013839a871e613fefce83bcdcc  blind/blind_symbolic.py`
- `c85963813d568648a1be68f933c0427c31e1d282596dee746121958960903345  blind/blind_verify.py`
