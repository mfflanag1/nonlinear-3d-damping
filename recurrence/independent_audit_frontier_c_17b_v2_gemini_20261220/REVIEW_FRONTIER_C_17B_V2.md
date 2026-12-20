# Independent Cross-Model Hostile Closure Audit: Frontier C · `17B v2` (`frontier_c_16b_multibounce_closure_v2`)

- **Target Package (Strictly Read-Only):** `recurrence/frontier_c_16b_multibounce_closure_v2/`
- **Audit Workspace (Exclusive Write Location):** `recurrence/independent_audit_frontier_c_17b_v2_gemini_20261220/`
- **Auditor:** Independent 3rd model family (Gemini Neon, XHigh) auditing Codex `17B v2` (REPAIR B, re-pinned to `16B v2`), combining a complete line-by-line lead audit of all 2,119 TeX lines, 2 parallel strictly blind read-only peer subagent audits (`waves.tex`+`feedback.tex`+`main.tex`; `spectrum.tex`+`main.tex`), and 3 fresh single-threaded blind Python verification suites (`blind/verify_blind.py`, `blind/verify_blind_extra.py`, `blind/check_tex_refs.py`).
- **Audit Protocol & Isolation:** Strict two-phase blind-then-unblinded protocol. Phase A opened **only** `paper/{main,waves,spectrum,feedback}.tex` of v2 and froze + SHA-256 hashed `blind/BLIND_VERDICTS.md` (`4c944bc53c1fdba84f2eca249d4dc49bed7199f262c12003bccbfe9671861580`) into `hashes/BLIND_FREEZE_SHA256.txt` at `2026-12-20T15:43:26Z` **before** opening any non-TeX v2 file, v1 file, or prior review. Zero `git` commands executed; zero `/tmp` writes (`TMPDIR` kept inside audit dir, zero shell here-docs); target and all sibling directories kept strictly read-only with 100% START-to-END SHA-256 and `stat` (`size`, `mtime_ns`, `mode`) invariance verified across all 18 files.

---

## Executive Verdict & Severity Counts

| Code | Severity Category | Phase A (Strictly Blind) | Phase B (Final Unblinded) |
|---|---|---:|---:|
| **F** | Fatal flaw (unfixable mathematical falsehood) | **0** | **0** |
| **SG** | Serious gap (major unverified pillar / non-local repair) | **0** | **0** |
| **LRG** | Local repairable gap (false intermediate inequality / wrong exponent) | **0** | **0** |
| **FS** | Formal / minor slip (missing hypothesis / unclosed local technical step) | **0** | **0** |
| **ES** | Editorial / clarity suggestion (pure exposition or notation polish) | **9** | **9** |

**Final Mathematical & Verification Verdict: SPOTLESS PASS (`0 F / 0 SG / 0 LRG / 0 FS`, `9 ES`).**

1. **v1 `LRG-1` Genuinely Closed (Repair B, Zero Regressions):** The false `7/10` / `A^{3/5} D_F^{2/5}` radial force interpolation and `H^{9/5} A = o_c(1)` window factor flagged in Gemini's v1 audit (`REVIEW_FRONTIER_C_17B_MULTIBOUNCE.md`) are cleanly repaired in `spectrum.tex` (`(3.9)` `\eqref{sp:velocity}`, lines 596–614, and `(3.13)` `\eqref{sp:fourier}`, lines 724–741) via the exact `(3/10, 7/10)` interpolation `(r')^{7/20}|F| \lesssim A^{9/10}` and `(r')^{17/20}|F| \lesssim A^{13/20} D_F^{7/20}` with `H^{73/40} A = c^{73/40} \varepsilon^{7/40-\delta} = o_c(1)` (`7/40 = 0.175 > 1/10`). Every affected exponent (weight transfer `101/60 - 2\delta/3 > 3/2` and `131/60 - 2\delta/3 > 2`, internal `\varepsilon^{7/20} A = o(\varepsilon^2)`, time Hölder `p=20/7`, adjoint-resolvent integrability `\overline{r^{-7/10}} \lesssim b^{-7/20} \lesssim |v|^{-7/10} \in L^1_{\rm loc}(\mathbb{R}^3_v)` and `\overline{r^{-17/10}}(a')^{-1/2} \asymp (a')^{-17/20} b^{-1/2}` with `17/20 < 1` and `O(b^{13/20}) \to 0` as `b \to 0`, and uniform-in-`\mu` frequency-slice sum `O(H)`) is verified analytically and numerically. This cleanly closes the single upstream `LRG` inherited by `18A` Corollary 5 while keeping `16B v2` Lemma 4 and Theorem 5's statement intact.
2. **All 23 v1 Findings Closed (`1 LRG + 13 FS + 9 ES = 23/23 CLOSED`):** Line-by-line read-only diff (`logs/diff_v1_v2_paper.patch`, 520 lines) confirms that every single one of v1's `LRG-1`, `FS-1..FS-13`, and `ES-1..ES-9` was directly, accurately, and completely closed with zero regressions.
3. **Complete Reproduction, Packaging & Honesty Verification:** Isolated `sh verify/reproduce.sh --with-inputs` inside `replay/` exited `0` (`17/17` package hashes, `16/16` evidence bindings, `148/148` read-only input hashes spanning `16B v2`, `17B v1`, their upstream input closures, and the v1 review; exact verbatim contract line 3 in `paper/main.tex`, `STATUS.md`, `HANDOFF.md`; verified agreement with `16B v2` `paper/bounce.tex`; all 14 rational checks + altered controls and all synthetic flux checks + reversed-jump rejection byte-identical to archived logs; 2 clean 3-pass `pdflatex -no-shell-escape` builds + independent direct 3-pass `pdflatex` + explicit `cmp` byte-identical to `paper/main.pdf`, `0` final TeX warnings/bad boxes/missing characters, `0` stray `.replay.*` directories). **Zero Rung 7 or turnover overclaiming** anywhere (`Rung 7 remains open`; `(E)` retained as hypothesis; `S < \infty` fixed; note the manuscript nonlinear range is `1 < k \le 1 + 10^{-4}`, consistent with `5/2 \le p \le 5/2 + 10^{-4}` in `spectrum.tex`).

---

## Full Result-by-Result Verdict Table

| # | Result | Compiled Ref & Source | Blind Verdict | Final Verdict | Key Adversarial & Independent Verification Notes |
|---|---|---|---|---|---|
| 1 | **Theorem 1** (Continuation on every finite interval — `(W)` discharge) | Thm. 1, eq. `(2.1)`, p. 3 (`waves.tex:10–667`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | Discharges `(W)` uniquely on every `[0,S]` without `(G)` or `G>0`. Verified `wv:div` sums, rescaled PDE `wv:eq` signs & jump `f_p(0+)-f_p(0-)=2\pi i q_p`, Parseval `\mathcal H=\omega E_1/(4\pi^2)`, smooth real-index interpolation of `b_n(\eta)` across `n=0`, `J < 2\vartheta` bootstrap (`K^{1/2}\log(2R)<K\log(2R)`), short-interval `(2R)^{1/3}` induction `(2.16)`, capped exponential subadditivity & `\delta`-restart `(2.17)–(2.19)`, exact `b=e^\tau` dilation symmetry & centered 2nd difference, `H^{7/4}\hookrightarrow C^{1,1/4}\hookrightarrow C^{1,1/8}`, separable Bochner joint representatives, weak lower semicontinuity limit passage, and uniqueness in `(W)`. |
| 2 | **Lemma 2** (Two bounds for a row of the response) | Lem. 2, eqs. `(2.2)–(2.5)`, pp. 3–4 (`waves.tex:55–141`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | Exact sine formula `r^2(J_j^*)' = -\sin(j\theta(r))/(\pi j)` on `[\sqrt a,\sqrt b]`; `\ker A_p=\ker A_p^*=\ker P_p\cap\ker T_p` + Neumann/Fredholm `\sup_p\|A_p^\dagger\|<\infty`; `p^{-3/8}` (`L^2_1\to L^2_L`) and `p^{-2}\sqrt{D(p)}` (`L^2_L\to L^\infty`) via variation dual weight `a^{-3/4}`, `h^{1/8}` cutoff (`h^{1/32}`), common-slice integrals (`h^{29/32}, h^{15/32}`), one-sided circular/surface exits, pole-free `j<0`, zero-extension `C^\beta` across both band edges `\Sigma,\Omega_{\max}`, and `|r_*|_{2,\infty}+|r_*|_{2,L}<\infty`. |
| 3 | **Corollary 3** (Temporal approximation of the work) | Cor. 3, p. 11 (`waves.tex:668–707`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | Unitarity of `1+2iQ_p` isolates `\mathcal H'` to `M_2`; interpolating `wv:diff` with `wv:h2` yields exponential `C^1_s(Y_2)` convergence for `M_2^{D_0}-M_2`, hence `\|\mathcal H^{D_0}-\mathcal H\|_{C^2[0,S]}\le Ce^{-cD_0}`; prescribed-wave `wv:diff` with `F=f-f^{D_0}`, `f^*=f^{D_0}` + geometric mean yields exponential `C^1_s C^1_{x,v}` convergence for `H_p^{D_0}-H_p`. |
| 4 | **Proposition 4** (Continuity in trace norm at radial edge) | Prop. 4, eq. `(3.1)`, pp. 12–13 (`spectrum.tex:47–179`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | Exact Lane–Emden identities `-2Y_k'(s)=\int_0^1 u^2 Y_{k,+}(su^2)^{k+3/2}du` (verified numerically to `4.03e-9`), `-2B_k''=Y_{k,+}^{k+3/2}-2Y_k'>0` (verified to `1.27e-10`), `R_1=5.355275` (`R_1^2=28.679<29`), `\Omega_{\max}=2/\sqrt 3 > 2\Sigma_1`; divided differences `h_k=B_k[a,b]/2`, `l_k=ab(-B_k)[0,a,b]`; `j\ge 2` (and separated `j=1`) trace-norm sum `j^{-2}\cdot j^{-1}\cdot j=j^{-2}` summable; corner `j=1` integrals `O(t\log(2/t))`; cutoff diameter `\|G_{r_k}-G_{r_1}\|_X=O(\sqrt t\sin(\gamma/2)^{-1/2})\implies O(\sqrt t)`. |
| 5 | **Theorem 5** (One endpoint suffices for comparison — **v2 `9/10` / `7/20` / `17/20` fix**) | Thm. 5, `(E)`, eqs. `(3.2)–(3.14)`, pp. 14–21 (`spectrum.tex:181–866`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | Point cutoffs `(3.2)` verified across all 4 regions (including non-singular central harmonics & exterior radial wedge `e_i^\eta=i(1-\chi)\tau_i(V_i)_n=O(\eta)` on volume `O(\eta^2)`); `sp:modes` exact; `sp:signed` (`d^{3/32}, d^{15/32}`, angle-dependent `\psi_r(\theta,t)`, FTC); 3D radial ball averaging `\varepsilon^{2/5}m`; non-symplectic clock pushforward `(3.7)–(3.8)`; **Repair B `(3.9)` & `(3.13)`**: exact `(3/10,7/10)` interpolation `(r')^{7/20}|F|\lesssim A^{9/10}` & `(r')^{17/20}|F|\lesssim A^{13/20}D_F^{7/20}`, transfer `101/60-2\delta/3>3/2` & `131/60-2\delta/3>2`, `\varepsilon^{7/20}A=o(\varepsilon^2)`, adjoint-resolvent integrability verified (`b^{-7/20}\lesssim|v|^{-7/10}` & `(a')^{-17/20}b^{-1/2}` with `17/20<1`, uniform-in-`\mu` sum `O(H)`), Young `H^{73/40}A=c^{73/40}\varepsilon^{7/40-\delta}=o_c(1)` (`\delta<1/10`), point recovery `(3.14)`, exact `\mathcal E'` cancellation & endpoint transfer. |
| 6 | **Proposition 6** (Interval of strict loss) | Prop. 6, eqs. `(4.1)–(4.2)`, p. 22 (`feedback.tex:34–59`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | Unitarity `S_2=1+2iQ_2`, velocity-reversal reality `S_2\overline{r_*}=r_*`, work identity `(4.1)`, `[14A]` uniform twist `|\nu|\ge c>0 \implies \alpha>0`; incoming-detuning bound `|M_2(s)|\le\frac{|\nu|}{2}\int_0^s E_u` independently re-derived via `M_1(s)=-i\nu\int_0^s\int\langle u^2\int_0^1 a e^{-i(\psi+(s-v)(y-a\nu u))}da\rangle dy\,dv` and verified on nonlinear cylinder PDE (`diff 9.96e-4`); Picard bound `2\lambda G\sinh(\alpha s)/\alpha` and `\alpha s=\log(2+\sqrt 3)` exact. |
| 7 | **Theorem 7** (Comparison error exceeds every imposed drop) | Thm. 7, eq. `(4.3)`, pp. 22–23 (`feedback.tex:84–128`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | Overtone generation at row `2n` (`P_{2n}\ge 1/2`), leading source `\propto T_{2n,n}^*(\nu^{n+1}|r_*|^2 r_*^n)` (1 backward + `n+1` forward steps from `f_{-1}^{\rm lin}` on `\eta>0`); `\nu\ne 0` on `D`; Plancherel bounds `2\sqrt\pi\|q_1-r_*\|_{L^2}` & `2\sqrt\pi n^{3/2}(v-t_0)\|q_n\|_{L^2(0,t_0)}` (both `\pm` signs); piecewise-affine minimum `|r_*|\sqrt l\min(1,k_0\sqrt l)`; Fatou weight `\frac{\lambda}{2\pi}d\sigma_\lambda \implies 2\lambda\int_D |r_*|^2 d\sigma_\lambda`. |
| 8 | **Theorem 8** (A converging feedback test) | Thm. 8, eqs. `(4.4)–(4.5)`, pp. 24–25 (`feedback.tex:180–277`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | **Every explicit constant verified analytically and on exhaustive grids**: boundary `\ge 2T^2-8\pi^2\rho^2\ge T^2-16\pi^2\rho^2`; piecewise-linear `b_n` truncation/cutoff justification & absolute continuity of `y`; `|n\partial_\eta(b_n\Lambda_n^4)|\le 5\Lambda_n^4` (grid max `2.996`); `|\eta(b_n-b_{n-l})|\le |l|<2|l|` (max `0.936`); `|\eta||\Lambda_n^2-\Lambda_{n-l}^2|\le(|l|+l^2)\Lambda_{n-l}^2` (max `0.559`) `\implies 24\sup|c_r|\mathcal C_2(q)x^2`; `|\eta|\Lambda_n^2\le 4l^2\Lambda_{n-l}^3` (max `0.311`) `\implies 32\sup|c_r|\mathcal C_2(e)xJ`; `C=64(1+\sup_r\|c_r\|_\infty)`; Young inequalities reproduce `b_*^{\rm err}(s)` and `(16\pi^2+1)\rho^2` verbatim; `R_{ab}=\pi^{-1}\sqrt{2G(b-a)\mathcal D(S)}`; physical rebound `\lambda(\tilde D_{ab}-R_{ab})\varepsilon^3/N` exact. |
| 9 | **Section 5 & Packaging** (Finite checks, shell scale test, scope, contract) | Sec. 5, pp. 25–26 (`main.tex:139–263`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `diagnostics/*`) | **PASS** (0 F/SG/LRG/FS) | **PASS** (0 F/SG/LRG/FS) | `(3+4i)/5`, `293/77`, artificial-ray discrete flux (`4.839649, 4.834870, 4.828614`, error `<10^{-9}`, reversed jump fails), and signed zero-mass shell scale test (`\|r^{17/20}F\|_\infty\asymp \varepsilon^{2-\delta/8}` vs false `O(\varepsilon^2)`) verified symbolically & numerically. Full `reproduce.sh --with-inputs` + direct `cmp` passed with `0` warnings and zero Rung 7 overclaiming. |

---

## Complete v1-to-v2 Closure Verification Table (23 / 23 Closed, 0 Regressions)

Cross-checked directly against `independent_audit_frontier_c_17b_multibounce_gemini_20261219/REVIEW_FRONTIER_C_17B_MULTIBOUNCE.md` and the read-only unified diff `logs/diff_v1_v2_paper.patch`:

| v1 Finding | v1 Location | v2 Patch Location (`logs/diff_v1_v2_paper.patch`) | Verification of Closure | Status |
|---|---|---|---|---|
| **LRG-1** | `spectrum.tex:554–556, 583–585, 692–699` | `spectrum.tex:567–614, 724–741`; `main.tex:164–179`; `diagnostics/exact.py:84–130`; `verify/check.py:56–81` | Exact `(3/10,7/10)` interpolation `(r')^{7/20}|F|\lesssim A^{9/10}` and `(r')^{17/20}|F|\lesssim A^{13/20}D_F^{7/20}`; `(3.9)` & `(3.13)` updated; explicit Young step `H^{73/40}A=c^{73/40}\varepsilon^{7/40-\delta}=o_c(1)`; radial shell scale test + 4 stale-variant regression guards + `16B v2` agreement check. | **CLOSED** |
| **FS-1** | `waves.tex:25–26, 77, 125–126` | `waves.tex:72–78` | Explicitly proves `\ker A_p=\ker A_p^*=\ker P_p\cap\ker T_p` from imaginary part of quadratic form, compactness + `\|K(p\omega)\|\to 0`, Neumann series for large `p`, and Fredholm inversion on kernel complement for finitely many low rows `\implies \sup_p\|A_p^\dagger\|<\infty`. | **CLOSED** |
| **FS-2** | `waves.tex:102–120` | `waves.tex:119–128` | Explicitly handles one-sided surface exit (`E_0-E=O(h)` via `w`) and circular exit (`b-a=O(h)` via `L_\mu`), upper band edge collapse at central circle, and pole-free `j<0` giving `O(j^{-2})`. | **CLOSED** |
| **FS-3** | `waves.tex:206, 263, 350, 465` | `waves.tex:134–141` | Explicitly proves kernel-projection invariance of `r_*` and `|r_*|_{2,\infty}+|r_*|_{2,L}<\infty` via carrier regularity of `b_*`, `\lambda<\Omega_{\max}` keeping outer turn away from zero, and integrability of `L` on row `2`. | **CLOSED** |
| **FS-4** | `waves.tex:244, 249, 325` | `waves.tex:272–284` | Sets `K\ge 1` explicitly and proves a priori finiteness of `\int_0^S T^2\,ds` (including `p>D_0` on finitely many active rays) and continuity of `E` and `\int T^2` before stopping via `M_p(s)=\int_0^s G_p(v,p(s-v))\,dv`. | **CLOSED** |
| **FS-5** | `waves.tex:520–523, 561–576` | `waves.tex:563–572, 627–629` | Explicitly establishes separability of row Hilbert spaces and closed images of `Q_p` + forcing in slice `L^\infty`, strong measurability, commutation with weak differentiation, Bochner simple-function joint representatives outside one common null set, and separable limiting ranges. | **CLOSED** |
| **FS-6** | `waves.tex:533–543, 555–557` | `waves.tex:582–594` | Fixes `d\ge 2`, tracks `r'=-C_{S,d}r`, uses fixed `d` for polynomial bounds and `d=2` for one common radius `r_1 e^{-C_{S,2}S}>0` independent of label and cutoff. | **CLOSED** |
| **FS-7** | `waves.tex:598, 637–641` | `waves.tex:623–626, 660–663, 695–697` | Passes labelwise `H^2_s` and polynomial transport bounds to the limit by weak lower semicontinuity; sums `O(P)` rays with `\int L\,d\sigma_x\lesssim P^{5/4}` to prove `\int_0^S\mathcal I_d(M)^2\,ds<\infty` in uniqueness; sets `F=f-f^{D_0}, f^*=f^{D_0}` in Corollary 3. | **CLOSED** |
| **FS-8** | `spectrum.tex:404–409` | `spectrum.tex:413–425, 448–455` | Fixes `s,t,y`, retains `\psi_r(\theta,t)=J_0\theta-P\omega t` inside orbital integral, bounds `O(J_0 d)` variation at fixed sine parameter by angular derivatives after reducing exponential rate, and renames `c_r\to C_r`. | **CLOSED** |
| **FS-9** | `spectrum.tex:686–687` | `spectrum.tex:709–720` | Explicitly factors `\sum_j|j\Omega-\zeta|^{-2}\lesssim H^2` via Cauchy–Schwarz before multiplying by `\nabla\Omega`, displaying `CH^2\sum_{j\ne 0}\int r_x^{-17/10}(a')^{-1/2}|j\Omega-\zeta|^{-2}\,d\xi\lesssim H^3`. | **CLOSED** |
| **FS-10** | `spectrum.tex:278–280` | `spectrum.tex:261–266` | Explicitly bounds non-singular central harmonics of `p_i` in gradient via `O((1+|j|)^{-1})` multipliers/derivatives, Cauchy–Schwarz in `j`, and Parseval on the one-period flow formula for `V_i` and its phase gradient. | **CLOSED** |
| **FS-11** | `feedback.tex:24, 39, 94–101, 117` | `feedback.tex:30–32, 107–108` | Explicitly invokes `[14A]` uniform twist `|\nu|=-\lambda(\partial_E\Omega)_J\ge c>0` on the principal slice, ensuring `\alpha>0` in Prop. 6 (`G>0`) and `\nu\ne 0` on `D` in Thm. 7. | **CLOSED** |
| **FS-12** | `feedback.tex:18` | `feedback.tex:18–26` | Explicitly derives `Q_2-Q_2^*=2iQ_2^*Q_2=2iQ_2Q_2^*`, pericenter reality of `P_2,T`, velocity reversal `S_1\mapsto -\bar S_1, e\mapsto\bar e, B\mapsto\bar B, C\mapsto\bar C \implies c,b_*` real, and `A_2(W-\bar W)=2iT^*\bar r_* \implies S_2\bar r_*=r_*`. | **CLOSED** |
| **FS-13** | `feedback.tex:199–236` | `feedback.tex:214–226` | Explicitly justifies piecewise differentiation of `b_n`, zero boundary term at `|\eta|=|n|` by continuity, truncation in `n` + smooth outer `\eta` cutoff, domination by `E_{L,3}(f)` and integrated `\mathcal I_2` norms, and absolute continuity of `y` on `[0,S]`. | **CLOSED** |
| **ES-1** | `waves.tex:94–95` | `waves.tex:95–97` | Explicitly writes `"after factoring out j^{-2}\asymp p^{-2}"`. | **CLOSED** |
| **ES-2** | `waves.tex:101` | `waves.tex:105, 119` | Tightened to `"O(h^\beta) uniformly in j"` and notes `|j|^{-1}` absorbs the angular loss. | **CLOSED** |
| **ES-3** | `waves.tex:229–234` | `waves.tex:259–261` | Explicitly notes `"Since L\ge 1, T_1\le T_L, so this also bounds its square by C(1+T_1)(1+T_L)."` | **CLOSED** |
| **ES-4** | `spectrum.tex:136–150` | `spectrum.tex:143–145` | Explicitly notes `"These estimates include j=1 off the corner neighborhood, where its divisor stays uniformly separated from zero."` | **CLOSED** |
| **ES-5** | `spectrum.tex:23–25` | `spectrum.tex:23–26` | Clarified cleanly to `"On real potentials the codimension of \ker A(\Sigma)\cap\ker\mathcal L in \ker A(\Sigma) is at most one, whatever the multiplicity of the edge."` | **CLOSED** |
| **ES-6** | `feedback.tex:66` | `feedback.tex:72–73` | Explicitly introduces `"At a label on ray r=(P,J_0)"`. | **CLOSED** |
| **ES-7** | `feedback.tex:208–209` | `feedback.tex:214–215` | Changed `"direct differentiation"` to `"differentiation on each piece"`. | **CLOSED** |
| **ES-8** | `main.tex:189` | `main.tex:144` | Explicitly states `"On the forced row use P_2=2, T_2=1, r_*=2+i and M/\pi=2/7+5i/11."` | **CLOSED** |
| **ES-9** | `feedback.tex:171, 187–190` | `feedback.tex:199–202` | Quantifier scope made explicit: `"for each fixed S>0 a strict decrease of the work between two times in [0,S] is equivalent to the existence of a finite temporal truncation with \mathcal D(S)<1 and rational 0\le a<b\le S for which \tilde D_{ab}>R_{ab}."` | **CLOSED** |

---

## Remaining Pure Editorial Suggestions (ES = 9, FS = 0)

Frozen in `blind/BLIND_VERDICTS.md` prior to unblinding. None affects mathematical correctness or formal completeness; all are optional expositional clarifications for future polish:

1. **ES-1 (`waves.tex:452–466`):** Repeating the admissibility conditions ($E_{L,d+1}(F)\in L^1_s$, $\mathcal I_d(m)\in L^2_s$) inside the `wv:diff` paragraph (already guaranteed by the fixed-cutoff convention at L26 and explicitly established prior to every post-limit use at L642–664, L693).
2. **ES-2 (`feedback.tex:144–147`):** Spelling out the exact trial-wave spaces ($E_{L,3}(\tilde f)\in L^1_s$, $E_{L,2}(\tilde f)\in L^\infty_s$, $\mathcal I_2(\tilde M)\in L^2_s$) already implied by finiteness of `(4.4)` and validity of the half-line energy identities.
3. **ES-3 (`waves.tex:669–682`):** Repeating the section-wide convention $D_0 \ge 2$ (L27) in Corollary 3's statement (inequality also trivially holds at $D_0=1$ by enlarging $C$).
4. **ES-4 (`main.tex:101` & cross-section notation):** Explicitly writing $\gcd(P, J_0)=1$ at L101 (defined at `waves.tex:43`) and harmonizing minor notation variants ($\partial_E\Omega|_J$ vs. $(\partial_E\Omega)_J$; $\sup_r\|c_r\|_\infty$ vs. $\sup|c_r|$).
5. **ES-5 (`waves.tex:222` & `feedback.tex:228`):** Adding one phrase noting $b_u(\eta)\equiv 1$ on $[-\vartheta|\eta|,\vartheta|\eta|]$ immediately explains why real-index interpolation is smooth across $u=0$.
6. **ES-6 (`spectrum.tex:125, 48`):** Local variable reuse of $v$ in $G_r(v)=1/\max(r,v)$ and $t=k-1$ in Subsection 3.1 (unambiguous in scope).
7. **ES-7 (`spectrum.tex:287–306`):** Explicitly noting the collar width choice $h_{\rm collar} < (c_*/2)\delta_0$ so the exterior radial wedge transition stays strictly inside the radial threshold chart.
8. **ES-8 (`spectrum.tex:708–721`):** Spelling out the two orbit-average integrability facts behind `(3.13)` ($b^{-7/20}\lesssim |v|^{-7/10}\in L^1_{\rm loc}(\mathbb{R}^3_v)$ for $r_x^{-7/20}$; $(a')^{-7/20}b^{-1/2}\cdot (a')^{-1/2}=(a')^{-17/20}b^{-1/2}$ with $17/20<1$ and $O(b^{13/20})\to 0$ for $r_x^{-17/20}$).
9. **ES-9 (`main.tex:143–148`):** Noting that $r_*=2+i$ satisfies the time-reversal compatibility condition $S_2\overline{r_*}=r_*$ for $P_2=2, T_2=1$.

---

## Independent Blind Python Verification Summary (`blind/`)

Executed strictly single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir) during Phase A before unblinding:
- **`blind/verify_blind.py` (`blind/verify_blind.log`):**
  1. Scalar (`(3+4i)/5`, `293/77`, negative controls) & random $6\times 4$ matrix scattering unitarity (`8.16e-16`), time-reversal symmetry (`3.01e-16`), and flux identity (`1.11e-16`).
  2. Independent blind discrete artificial-ray simulation (`eta_offset=0.5`, budget error `<= 8.08e-14`, converging to the same `~4.82` limit; reversed-jump control fails with defect `2.71`; Phase B inspection of `diagnostics/flux.py` confirmed exact integer lattice `j in [0, n-1]` reproduces `4.839649, 4.834870, 4.828614` verbatim).
  3. Exact `fractions.Fraction` verification of ALL Repair B exponents (`9/10, 7/20, 13/20, 17/20, 101/60, 131/60, 47/20, 73/40, 7/40`) across `0 < \delta < 1/10` + numerical quadrature on a smooth $C_c^\infty((1/2,1))$ zero-mass shell confirming `actual/v2_rhs = 0.1320` constant while `actual/bad_rhs` grows as `\varepsilon^{-\delta/8}`.
  4. Numerical quadrature of orbit averages `\overline{r^{-17/10}} / ((a')^{-7/20}b^{-1/2}) \in [1.01, 1.29]` and `\overline{r^{-7/10}} / b^{-7/20} \in [1.02, 2.43]`, plus uniform-in-`\mu` bound `\max_{\mu\in[0,5000]} (\sum_{j\ne 0}\int_\Sigma^{\Omega_{\max}}|jx-\zeta|^{-2}dx)/H \le 4.70` at `H=100, 1000`.
  5. Exact Lane–Emden RK4 ODE solve at `k=1` (`R_1=5.355275`, `R_1^2=28.6790<29`, `\Sigma_1=0.316643`, `\Omega_{\max}=1.154701>2\Sigma_1=0.633285`, `-2Y'` err `4.03e-9`, `-2B''` err `1.27e-10`) and `k=1+10^{-4}` (`(R_k-R_1)/t=2.4334`, `(\Sigma_k-\Sigma_1)/t=-0.2283`).
  6. Exhaustive grid verification of all 4 explicit numerical bounds in Theorem 8: `(a) 2.996 <= 5.0`, `(b) 0.936 <= 1.0 < 2.0`, `(c) 0.559 <= 1.0`, `(d) 0.311 <= 1.0`.
  7. Nonlinear cylinder PDE verification of our independently re-derived Proposition 6 incoming-detuning identity (`diff = 9.96e-4`, `|M_1|/bound = 0.1571 <= 1.0`).
  8. Theorem 7 piecewise-affine lower envelope verification across all parameter combinations.
- **`blind/verify_blind_extra.py` (`blind/verify_blind_extra.log`):** Verified Lemma 2 variation exponents (`1/32, 29/32, 15/32, -3/8, -3/4`), `wv:div` sums up to `R=4000`, 15,000 random trials of capped exponential subadditivity & comparability, 1D Sobolev index `7/4 > 13/8`, exact `G_r - G_{r'}` norms (`<1e-6`), Prop. 4 corner `t\log(2/t)` integrals, all `sp:signed`/`sp:adj`/`sp:means`/`sp:push`/`sp:clock`/`J_1` `Fraction` margins, and centered second difference algebra.
- **`blind/check_tex_refs.py` (`blind/check_tex_refs.log`):** 58 labels, 142 refs (0 duplicate, 0 missing), 5 bibitems, 70 cites (0 missing, 0 unused).

---

## Phase B: Isolated Replay, Manifest & Honesty Audit

All replay work ran inside `replay/` mirroring `recurrence/frontier_c_16b_multibounce_closure_v2/` plus all 148 sibling files from `verify/INPUTS.sha256` (copied, zero symlinks, zero writes outside audit dir):
- **Isolated `sh verify/reproduce.sh --with-inputs` (`logs/reproduce.log`):** **EXIT CODE 0**:
  - `PASS 17 package hashes and 16 evidence bindings` (pre- and post-run)
  - `PASS 148 read-only input hashes and verbatim contract` (pre- and post-run; covers complete `17B v1`, complete `16B v2`, their input lists, and `REVIEW_FRONTIER_C_17B_MULTIBOUNCE.md`)
  - `PASS radial formulas in (3.9) and (3.13) | REJECT four stale variants`
  - `PASS agreement with the 16B v2 radial and window powers`
  - `diagnostics/exact.py`: all 14 rational checks PASS, all 14 altered controls REJECT (`293/77`, `24-shell singular lower sum = 9`, `radial powers = 17/20 13/20 7/20 | window = 73/40 | margin at delta=1/10 = 3/40`, `shell force exponent = 199/100 | old RHS exponent = 2 | deficit = 1/100`), byte-identical to `diagnostics/exact.log`
  - `diagnostics/flux.py`: all 3 lattice runs PASS (`4.839649, 4.834870, 4.828614`, error `< 1e-9`), reversed jump REJECT, byte-identical to `diagnostics/flux.log`
  - Two independent clean 3-pass `pdflatex -no-shell-escape` builds: auxiliary files stable between passes 2 and 3, **0 warnings, 0 bad boxes, 0 missing characters**, 26 pages with text, raster ink, and clear trim margins, 58 distinct TeX labels, 5 bibliography entries, both matching `paper/main.pdf` byte-for-byte (`65559ebfda74a4416368780e29bdf237f344eee76a51fb6e5cbe71ca4830e29c`)
  - `STRAY_REPLAY_DIRS=0` after completion.
- **Direct read-only manifest checks & explicit `cmp`:**
  - `shasum -a 256 -c PACKAGE.sha256` on target: **17/17 OK** (exit `0`, `logs/package_sha256_check.log`)
  - `shasum -a 256 -c verify/INPUTS.sha256` on target: **148/148 OK** (exit `0`, `logs/inputs_sha256_check.log`)
  - Independent direct 3-pass `pdflatex -no-shell-escape` into `replay/direct_pdf_cmp/` + explicit `cmp -s`: **`EXPLICIT_CMP_RC=0` (byte-identical PDF)**, **`FINAL_TEX_WARN_COUNT=0`**.
- **Blind-vs-Unblinded Consistency & Honesty:** Zero verdict changes between Phase A and Phase B (`0/0/0/0` blind and final). Verbatim Contract Line 3 appears identically in `paper/main.tex`, `STATUS.md`, and `HANDOFF.md`; `milestone.json` is `"unfiled": true` with `"review": {"status": "pending"}`; **Rung 7 remains open** and O'Neil physical turnover remains explicitly undecided everywhere.

---

## UTC Timeline (`logs/timeline_utc.log`)

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T15:15:12Z` | `START_AUDIT` — Audit directory initialized; START SHA-256 and `stat` pinned for all 18 files in `frontier_c_16b_multibounce_closure_v2/`. |
| `2026-12-20T15:15Z–15:43Z` | Phase A strictly blind: read all 2,119 lines of `paper/{main,waves,spectrum,feedback}.tex`; ran 2 parallel blind hostile peer subagents; wrote & ran `blind/verify_blind.py`, `blind/verify_blind_extra.py`, and `blind/check_tex_refs.py` (all checks passed). |
| `2026-12-20T15:43:26Z` | `BLIND_FREEZE_COMPLETE` — Froze `blind/BLIND_VERDICTS.md` and pinned SHA-256 digests of all blind verdicts/scripts/logs into `hashes/BLIND_FREEZE_SHA256.txt`. |
| `2026-12-20T15:43:35Z` | `PHASE_B_UNBLIND_START` — Unblinded `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`, `diagnostics/*`, v1 review, and generated read-only v1-vs-v2 diff `logs/diff_v1_v2_paper.patch`. |
| `2026-12-20T15:44:42Z` | `ISOLATED_REPLAY_START` — Copied target + all 148 read-only sibling inputs into `replay/` and ran `sh verify/reproduce.sh --with-inputs`. |
| `2026-12-20T15:44:48Z` | `ISOLATED_REPLAY_END_RC_0` — Full serial offline replay passed with exit code `0`, `0` stray `.replay.*` directories, direct `PACKAGE.sha256` (17/17) and `INPUTS.sha256` (148/148) OK. |
| `2026-12-20T15:44:59Z` | `DIRECT_CMP_AND_TEX_CHECK_DONE` — Direct 3-pass `pdflatex` + explicit `cmp` confirmed byte-identical PDF (`rc=0`) and `FINAL_TEX_WARN_COUNT=0`. |
| `2026-12-20T15:45:08Z` | `END_HASH_VERIFY_SHA0_STAT0_BLIND0` — END SHA-256 and `stat` pinned for all 18 target files and verified 100% identical to START; `BLIND_FREEZE_SHA256.txt` verified OK. |

---

## Cryptographic Integrity & Hash Invariance Proof

### Blind Freeze Digests (`hashes/BLIND_FREEZE_SHA256.txt`, re-verified OK post-audit)

| File (in audit dir) | SHA-256 | Post-Audit Check |
|---|---|---|
| `blind/BLIND_VERDICTS.md` | `4c944bc53c1fdba84f2eca249d4dc49bed7199f262c12003bccbfe9671861580` | `OK` |
| `blind/verify_blind.py` | `8540c3a96752df294d2015eb533ae0efce7912c3d37c0755cd615e324e2578b9` | `OK` |
| `blind/verify_blind.log` | `dfdc8dd91d080c702957f53810fd2c256c4db2e7a7ad7f274cc5c751b4090dae` | `OK` |
| `blind/verify_blind_extra.py` | `f6de6c786bda2cfda76236a95c8a6b767093d4eee9ec70ae0fc13b4a860f13e5` | `OK` |
| `blind/verify_blind_extra.log` | `c1b4bf799cc8958954088f30e2fea50f712a00f79a60c7ab4f518af2ae621b7f` | `OK` |
| `blind/check_tex_refs.py` | `8dd8a5626a9d7796794219a9dee1c22961dcbcc2ea011100a78506bd316e4cfa` | `OK` |
| `blind/check_tex_refs.log` | `8bf2e0188211a3df9d801ea6f05521268cd274c24f472f908bf0f72be8bb8fc9` | `OK` |

### Target Package START vs END SHA-256 & `stat` Table (18/18 Files 100% Identical)

`diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt` → exit `0` (empty); `diff -u hashes/START_STAT.txt hashes/END_STAT.txt` → exit `0` (empty).

| Relative Path (`frontier_c_16b_multibounce_closure_v2/`) | Size (bytes) | `mtime_ns` | Mode | START = END SHA-256 | Invariance |
|---|---:|---:|---|---|---|
| `HANDOFF.md` | 8712 | `1797743705877375616` | `0o644` | `e7e4fd36d91a5a0ac29ce8dd2e7ab7fc4395f81f1944c514456d2922faf8b06c` | IDENTICAL |
| `PACKAGE.sha256` | 1416 | `1797743749363637382` | `0o644` | `3e04a742cff518d9cf0a3aaa53266211aa59ec7bd1f33d841852bf39fccb1f97` | IDENTICAL |
| `STATUS.md` | 7026 | `1797743705775100259` | `0o644` | `1fbd99ea3a814396322bbd721bbc85d02ac23163fe3d800c09a1a7327b49ce3a` | IDENTICAL |
| `diagnostics/exact.log` | 1046 | `1797743615020584646` | `0o644` | `8e20fa8270e297e2c6cd0a83a010d006be02b89c9bd194ed9acbbca6cf2d3e64` | IDENTICAL |
| `diagnostics/exact.py` | 4815 | `1797743614987829615` | `0o644` | `3f0a51a87a88ad9e36155ee79426ec23531286622f3898176c17ef8e14127c3e` | IDENTICAL |
| `diagnostics/flux.log` | 287 | `1797743036178729405` | `0o644` | `459a50d5ddd58e971c95bd415deb0308af8c80491e1082fa754ea09b57edd294` | IDENTICAL |
| `diagnostics/flux.py` | 2658 | `1797743036178935868` | `0o644` | `bb4dfeefc7b527de226cc655e20285a912058f4adc51b98388f4255fca65ef28` | IDENTICAL |
| `milestone.json` | 9358 | `1797743749362587827` | `0o644` | `6d7f2d91b261fe8b3c1de13bb1732e01a3aa621227760f600a53f943d2aafde9` | IDENTICAL |
| `paper/feedback.tex` | 12441 | `1797743184089983538` | `0o644` | `beb0be4e805861e10504c9e566437a68c23c4dbac142c73ac7ac299a46aaa221` | IDENTICAL |
| `paper/main.pdf` | 515616 | `1797743669609343909` | `0o644` | `65559ebfda74a4416368780e29bdf237f344eee76a51fb6e5cbe71ca4830e29c` | IDENTICAL |
| `paper/main.tex` | 12630 | `1797743666998037225` | `0o644` | `68543227fc1a3e0b594b12537d1fee9eae0f372d6a526a53f03812c555d3587d` | IDENTICAL |
| `paper/spectrum.tex` | 39197 | `1797743614889931984` | `0o644` | `dd69a66069cf3db795c1e795c2cb8780700eb4ebf07565f6c2e735e275f20e1b` | IDENTICAL |
| `paper/waves.tex` | 31527 | `1797743158637167576` | `0o644` | `457439bdb7de8e6aa64f0758d707463c5dc0d06e62f2fee5384421dddd8a6cbc` | IDENTICAL |
| `verify/AUDIT.md` | 9757 | `1797743733994029555` | `0o644` | `b05dd5ca2694c4c1e3f3dd2c6e86ff553270bf717083dcd6b94e487f3b6911c9` | IDENTICAL |
| `verify/INPUTS.sha256` | 18327 | `1797743643975196420` | `0o644` | `7f221cbaab8d32765be096715d923d3c03e61e11f25ce94b2efe5072b176d772` | IDENTICAL |
| `verify/build.log` | 273 | `1797743669609126657` | `0o644` | `4c550715a1ce2425cc0aba8d830bd7494fb3b4e3a621decd7dc0a69bb8bc4e33` | IDENTICAL |
| `verify/check.py` | 10464 | `1797743643881970353` | `0o644` | `d1f29b40aff73b4c56a654b98997f16cfc2f5aa8a6403b13666004feb5e1ed0f` | IDENTICAL |
| `verify/reproduce.sh` | 298 | `1797743036178451524` | `0o644` | `55924912116f8a7c9dc9a8b554b2a05ff6d5d4a7c7cbb6bd946b31529cb70f0d` | IDENTICAL |
