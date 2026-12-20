# INDEPENDENT BLIND HOSTILE CROSS-MODEL AUDIT REPORT
## Target: `recurrence/frontier_c_primal_gamma_and_d5_cert/`

- **Audit Model Family:** Google Gemini (3rd independent model family auditing Codex)
- **Audit Mode:** Strict Two-Phase Protocol — Phase A Strictly Blind (`paper/main.tex` only, frozen & SHA-256 pinned before unblinding) + Phase B Full Unblinded Native C FLINT/Arb Audit, Upstream Compatibility Cross-Check & Isolated Offline Replay
- **Target Path (Read-Only):** `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_primal_gamma_and_d5_cert/`
- **Audit Directory:** `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_primal_gamma_d5_gemini_20261219/`
- **Isolation Compliance:** ZERO git commands run; ZERO `/tmp` writes (`TMPDIR` confined to audit dir); ZERO edits to target, sibling packages, shared registries, or handoffs; START vs END SHA-256 and `stat` (size + nanosecond mtime) **100% IDENTICAL** across all 34 target files.

---

## 1. Executive Verdict & Severity Counts

### Overall Verdict: **VALIDATED (PASS WITH LOCAL REPAIRS RECOMMENDED)**

The flagship breakthrough claims of Theorem 1 in `frontier_c_primal_gamma_and_d5_cert` — **unconditional** full-space coercivity $\operatorname{Re}(A_2 V, V)_X \ge 0.22 \|V\|_X^2$, primal residual $< 0.060$, full radial energy distance $\|W_{\rm u} - W_{\rm app}\|_X < 0.300 < 0.350$ to 16B's fixed center (completely bypassing v8's two unfinished dual tests), and the resulting **unconditional** physical signs
$$G \in [0.1085302,\, 0.3378723] > 0 \implies \Gamma(h) = \lambda G / N > 0, \qquad D_5 \in [-0.0008846904,\, -0.0000099602] < 0$$
throughout $1 < k \le 1 + 10^{-14}$ (relative to the explicitly pinned Release 42, v1, v3, v8, 15B, and 16B premises) — **withstand full hostile mathematical, native C FLINT/Arb, upstream-compatibility, and isolated replay audit**.

**Zero Fatal flaws and zero Serious Gaps were found.** Our hostile audit uncovered **8 genuine Local Repairable Gaps** (3 caught strictly blind in Phase A + 5 caught unblinded in Phase B — notably a dropped factor of 3 in the Section 5 frozen-period bound copied/transcribed from v8, an omitted $n \ge 2$ higher-harmonic residue term in Section 6.1, a too-weak Markov ceiling for $W'/r$, an uncited/unchecked $|H_0'| \le 0.545$ core bound, two runtime-safe C interval-hygiene defects in `proj.h:33` and `thresholds.h:18,22`, an uncoded 43,880-cell rational grid, and omitted collar checks in `native/proj.h`), plus **10 Formal Slips** and **17 Editorial Slips**. **Every single LRG has been independently verified to hold cleanly and/or repair without changing Theorem 1, any downstream rational cap, or any binary assertion.**

### Explicit Severity Counts (`F / SG / LRG / FS / ES`)

| Severity | Code | Phase A (Strictly Blind) | Phase B (New Unblinded) | **Final Consolidated Total** | Breaks Theorem 1? |
|---|---:|---:|---:|---:|---|
| **Fatal** | **F** | 0 | 0 | **0** | No |
| **Serious Gap** | **SG** | 0 | 0 | **0** | No |
| **Local Repairable Gap** | **LRG** | 3 | 5 | **8** | No (all 8 verified true/repaired with zero impact on Theorem 1) |
| **Formal Slip** | **FS** | 5 | 5 | **10** | No |
| **Editorial Slip** | **ES** | 12 | 5 | **17** | No |

---

## 2. Detailed Catalog of Local Repairable Gaps (LRG-1 through LRG-8)

All 8 LRGs are concrete, non-trivial defects that should be patched in a clean revision, yet every one is mathematically sound and independently verified:

1. **LRG-1 (Phase A Blind — Math, Sec 6.1 lines 809–811): Omitted $n \ge 2$ higher harmonics in imaginary residue comparison.**
   - *Issue:* The imaginary residue of $\int w \frac{\sigma V}{\tilde d - i0} \overline{Dg}\,dz_{\rm ph}$ at $\tilde d = 0$ includes ALL sine harmonics $n \ge 1$ of $\sigma V$, whereas the exact imaginary part of $\M^+(F,g)$ involves only $n = 1$. Since $(-D^2-\lambda^2)(\sigma V) = \sigma D_r \ne 0$ at $\tilde d = 0$, the $n \ge 2$ terms $L_n(V) = L_n(D_r)/((n^2-1)\lambda^2)$ are nonzero and omitted in prose.
   - *Verified Repair:* Using $(-D^2-\lambda^2)^{-1}P_{\ge 2}(\sigma D_r)$ on $x = 0$ with $b < 1.252$, $(3\lambda^2)^{-1} < .957$, $|\sigma| < 1.7$, $|D_r| < 8\cdot 10^{-10}$, $m_0 \le 12$, $\|Dg\|_{w,x=0} \le \sqrt{86}\|g\|_X$ bounds the omitted sum by $2.36\cdot 10^{-7}$. Adding to the $n=1$ bound $3.872\cdot 10^{-5}$ yields $3.896\cdot 10^{-5} < .00004$, preserving the stated cap verbatim.

2. **LRG-2 (Phase A Blind + Phase B Confirmed — Math/C, Sec 6.1 lines 625–626, 675–680; `jets.h:74`): Markov bound for $|Q_s| \le 150$ fails for degree-18 $W'/r$ from C-checked ceiling `< 6`.**
   - *Issue:* For $X(s) = \frac{2s(30+L_*)}{L_*(30+s)} - 1$, $X'(0) = \frac{2(30+L_*)}{30 L_*} = 0.136404$. `jets.h:74` only checks $\sum |c_j| < 6$, from which pure Markov yields $|Q_s| \le 0.136404 \times 18^2 \times 6 = 265.17 > 150$.
   - *Verified Repairs (two independent):* (a) Direct exact evaluation on `native/field.dat` (`scripts/phase_b_independent_checks.py`) gives $X'(0)\sum j^2|c_j| = 1.8722$ (Col 0) and $1.7384$ (Col 1) $\ll 150$ (and $\sum |c_j| = 2.5975, 1.8140$); (b) Even purely from text with $|Q_s| \le 265.17$, using $Q_u=Q_l=0$ and $|Q| \le 6$ for $W'/r$ still yields Eq. (6) $\le 1.986\cdot 10^{-6} < 2.1\cdot 10^{-6}$.

3. **LRG-3 (Phase A Blind + Phase B Traced/Verified — Math/C, Sec 5 line 551; `thresholds.h`): Uncited & C-unchecked pointwise bound $|H_0'| \le .545$ in deleted core $|x| < 10^{-16}$.**
   - *Issue:* Line 551 asserts $|H_0'| \le .545$ without proof or citation, and C never asserts it (only $|H| < .66, |H_s| < .25$, giving $|rH| \le 2.53$ on $s \le 12 \implies |B_Z| \le 51.8 > 40$). (Note: `.501` at lines 518 & 536 is $\frac12 \|H_0\|_X$, which *is* certified by `assemble.h:94`.)
   - *Verified Repairs (three independent):* (a) Upstream trace: v8 Sec 2 proves $|h'| < .49$ on $|x|\le .005$, and Target Sec 5 proves $|V_0'| < .055$, so $|H_0'| \le |h'| + |V_0'| < .545$; (b) Independent Arb check (`scripts/audit_probe.c` at 128 & 192 bits): $\max_{1260\text{ roots}}|r H| = 0.4729737$, times factor $1.1$ is $0.5203 < .545$; (c) Pure-prose repair keeping $|(B_h)_1| \le 7$ from v8 gives $7 + 52 = 59 < 80 = 40+40$, strictly improving the core bound $< .001$.

4. **LRG-4 (Phase B Unblinded — Upstream Constant Transcription, Sec 5 lines 470 & 497 vs v8 Sec 11 & 12.4): Dropped factor of 3 in frozen-period bound.**
   - *Issue:* In v8 Sec 11 (line 1152), $|\delta X(t)| \le 3\exp(|t|/3)$ integrated over $[-\T/2, \T/2]$ ($\T \le 20.01$) gave $18(\exp(3.335)-1)\sqrt{2.501} = 6(\exp(3.335)-1)\cdot (3\sqrt{2.501})$, written as $6(\exp(3.335)-1)\cdot 4.77$. Target line 470 transcribed this as $165\sqrt{2.501}$, dropping the factor of 3 (correct constant: $488\sqrt{2.501}$). Similarly, v8 Sec 12.4 (line 1666) dropped the factor of 3 in $6(\exp(3.335)-1)\sqrt{S}$, copied by Target line 497 as $165\sqrt{S}$. With Target's loose $\|DS_{V_0}\|_w < 8.5\cdot 10^{-7}$, the corrected bound gives $\|D_{V_0}\|_w \le .001211 > .0011$ (globally) and $\le .000412 > .00034$ (row 4), raising the Sec 5 subtotal from $.02101$ to $.02134 > .0211$.
   - *Verified Repairs (two independent):* (a) Even with the loose $8.5\cdot 10^{-7}$, the final primal residual in Sec 8 rises only from $.05024$ to $.05048 \ll .060$, preserving Theorem 1 and all binary checks verbatim; (b) Target's *own* proof of $\|DS_{V_0}\|_w$ already establishes $\|DS_{V_0}\|_w \le 6.11\cdot 10^{-7}$, which restores $\|D_{V_0}\|_w \le .000979 < .0011$ globally and $\le .000333 < .00034$ on row 4 (and independently, on row 4 $\T \le 13.58 \implies 18(\exp(\T/6)-1) = 155.0 < 165$). At line 497, restoring $488\sqrt{S}$ keeps all three bounds intact: global $.0001327 < .00014$, row 4 $7.87\cdot 10^{-8} < 8\cdot 10^{-8}$, strip ($\T < 11 \implies 18(\exp(11/6)-1)=94.6 < 165$) $1.26\cdot 10^{-8} < 1.5\cdot 10^{-8}$.

5. **LRG-5 (Phase B Unblinded — C Interval Hygiene, `native/proj.h:33`): `eval()` guards midpoint `t = mid(x)` instead of full ball `x`.**
   - *Issue:* Line 33 checks `absb(t) - 1 < 1e-17` on the midpoint `t = mid(x)` rather than on the full ball `x` (contrast `speed.h:69,81`, which check `absb(x)`). As a standalone primitive, a wide ball `x` with $\text{rad}(x) > 10^{-4}$ could exceed the domain of $|T_j'| \le 2j^2$.
   - *Verified Runtime Soundness:* Audited all 12 call sites across `native/`: every caller passes $\text{rad}(x) \le 10^{-25}$ (and `audit_probe.c` confirmed `radii[10]^2 = L_* - 2.18\cdot 10^{-13} < L_*`), so $|x| \le 1 + 1.001\cdot 10^{-17}$ holds everywhere at runtime. Fix: change `absb(t)` to `absb(x)` at `proj.h:33`.

6. **LRG-6 (Phase B Unblinded — C Interval Branching, `native/thresholds.h:18,22`): Non-conservative branching on `arb_is_positive` / `arb_gt` in `tail_test()`.**
   - *Issue:* Line 18 (`if(!arb_is_positive(x)) break;`) and line 22 (`if(arb_gt(y, d(".2339")))`) would silently drop a positive contribution if an Arb ball straddled `0` or `.2339`.
   - *Verified Runtime Soundness:* Exact Python `Fraction` arithmetic (`scripts/phase_b_independent_checks.py`) across all 384 cells proves $\min|y - j/640| = 9.710\cdot 10^{-8}$ and $\min|y - .2339| = 4.600\cdot 10^{-5}$, both $\gg 2^{-127}$, so zero cells straddle at 128 or 192 bits. Fix: use `if(arb_is_nonpositive(x)) break;` + `positive_part(x)` and `if(!arb_le(y, d(".2339")))` + `positive_part(...)`.

7. **LRG-7 (Phase B Unblinded — Uncoded Rational Check, Sec 4 lines 283–294; `balls.h`, `curve.h`): 43,880-cell `+10^{-12}` support grid not executed in C.**
   - *Issue:* Sec 4 describes the 43,880-cell (`0 <= i <= 43879`) rational support verification with `+10^{-12}` across all 7 boxes plus $u_1 = .22, .25$, but neither Target's C binary nor v8's `support.c`/`fixed.c` executes this exact `+10^{-12}` test for all 9 levels. (Similarly, `curve.h` bounds on $[0, 3.7]$ and $|l| \le 6$ are inherited rather than re-asserted in C.)
   - *Verified True:* Exact Python `Fraction` execution across all 43,880 cells (`scripts/phase_b_independent_checks.py`) confirms **0 violations** on all 9 cases (e.g., Row 1: $28.6915 < 29$, $5.5227 < 5.55$; $u_1=.22$: $11.9587 < 12$, $2.7331 < 2.8$; $u_1=.25$: $10.8179 < 10.82$, $2.4710 < 2.48$), and exact monomial expansion of `curve.h` confirms all $F', F''$ coefficients $< 0$ and every claimed bound holds strictly.

8. **LRG-8 (Phase B Unblinded — Cross-Binary Coupling, `native/proj.h` vs `v8/verify/proj.h`): Omitted collar verification on runtime `dct()` midpoints `Yc, Qc, Dc`.**
   - *Issue:* Target's `proj.h` reconstructs `Yc, Qc, Dc` identically to `v8/verify/proj.h` and checks the 600-root comparison on $[0, r_e]$, but drops v8 `proj.h`'s collar checks (second derivatives $< 10$, endpoint slopes at $r_e^2$ within $10^{-8}, 10^{-8}, 10^{-6}$, $|Y_c(r_e^2)| < 1.1\cdot 10^{-10}$), implicitly relying on identical midpoints to v8.
   - *Verified True:* Independent Arb probe (`scripts/audit_probe.c`) ran all v8 collar checks directly on Target's `Yc, Qc, Dc` at both **128 bits** and **192 bits** — **PASS** at both precisions.

---

## 3. Summary of Formal Slips (FS-1..FS-10) & Editorial Slips (ES-1..ES-17)

- **Formal Slips (10):**
  - **FS-1** (`main.tex` L246, 262, 429): Collar upper endpoint $(r_e+2\cdot 10^{-9})^2 > L_*$ pushes $2s/L_*-1$ to $1+7.39\cdot 10^{-10}$; C (`jets.h:69`) already guards this via `bound_series(seeds, 64, 1.001) < 5`, and `radii[10]^2 < L_*`.
  - **FS-2** (`main.tex` L116, 531, 553, 647, 676, 797): Notational collision of $m_s$ (slice density $2\gamma/(\pi^2 a)$ vs $\partial_s m = t$) and locally undefined $L_\mu$.
  - **FS-3** (`main.tex` L296–308, 593): Box table leaves mode-count vs max-degree convention implicit (`25^2(.151)/2.775 < 35` requires mode count); confirmed mode counts in `pencil.h`.
  - **FS-4** (`main.tex` L617): Unstated 4-step bootstrap establishing $l \le 2.8$ on $|d| \le .014$ (needed to apply $|f-F| < 5\cdot 10^{-15}$ for $|D_r| < 8\cdot 10^{-10}$).
  - **FS-5** (`main.tex` L970–971; `speed.h:47`): Newton prose omits residual guard; C checks `lt(absb(e), "1e-6")`, which together with `domains.h:64,73` (`ss < 12.49`) guarantees $|\kappa T_{\rm ball}| < 5.900075 < 6$.
  - **FS-6** (`main.tex` L878 vs `v8/verify/quotient.h`): Invariant Markov $l$-degree for $R_{o,c}$ is `57^2/1.85`, not `40^2/1.85` (negligible: $7\cdot 10^{-11}$ vs $.001$ budget).
  - **FS-7** (`balls.h:31`, `proj.h:23`): `upper(x)` / `note(i,x)` do not assert `arb_is_finite(x)` (unreachable at runtime under guarded ops).
  - **FS-8** (`speed.h:101`): Missing local `_Static_assert((-1L>>1)==-1)` for arithmetic right shift in `prod60` (present in `arc/orbits.h:13`; specified in `AUDIT.md` & `main.tex`).
  - **FS-9** (`speed.h:137` vs `main.tex:391`): Box-6 lower speed cutoff tests `y > 1` instead of extending to `y_0(0)` (effect $< 10^{-60}$, identically $0$ at all GL nodes).
  - **FS-10** (`speed.h:230`): `boundary()` does `used += N-1` without immediate `CHECK(used < CAP)` (checked on next line L231 before `dvec` write at L233).
- **Editorial Slips (17):** Phase A ES-1..ES-12 (Theorem 1 quantifier/pre-statement definitions, complex spatial $\mathbb C$-linearity wording in Eq. (1), implicit $F$ monotonicity & v1/v8 rational-depth citation, omitted 1260 root count for $H, H_s$, unstated $S=12$ for strip $1.5\cdot 10^{-8}$, $|x|>.1$ citation at $u=.35$, omitted $O(10^{-12})$ $n\ne +1$ core harmonics, uncited $A<5$ & $B_o\ge 4$, unstated case split for $D_*>.58$, implicit $\pi^2 a/2 < 20$, conservative headroom on $|\eta|<23.98$ & Bullet 3 $3\cdot 10^{-13}$, terse $|t_s| \le 7/6$ identity) + Phase B ES-13..ES-17 (redundant `!(k==1&&j==0)` at `domains.h:55`; cosmetic older 16B summary string at `arc/sign.c:392`; unused macros/vars in `profile.h`/`proj.h`/`pencil.h`/`balls.h`/`disks.h`; derived upstream citations `\|DS_h\|_w < 2` & 6 fixed-$(a,\psi)$ derivatives & $u^{k-1}\le w/w_0$; conservative `8e-9` inner-core transfer).

---

## 4. Full Result-by-Result Verdict Table (`paper/main.tex`)

| Section / Result | Lines | Final Verdict | Verification Summary |
|---|---:|---|---|
| **Sec 1: Theorem 1 & Premises** | 47–90 | **CONFIRMED** *(ES-1)* | All signs, complex coercivity $\implies \|A_2^{-1}\| \le 1/.22$, $N=2\lambda^2$, $\Gamma=\lambda G/N>0$, and scope caveats confirmed. Zero overclaiming (explicitly leaves nonlinear radiation decay, $D_9$, late turnover, Rung 7 open). All 397 upstream inputs match verbatim. |
| **Sec 2: Weights, $L_z$, Eq. (1) $\M^+$** | 91–161 | **CONFIRMED** *(FS-2, ES-2, ES-16)* | $w_0=15/(64\pi^2\sqrt2)$, $u^{k-1}\le w/w_0\le 1+1.68\cdot 10^{-14}<1+4\cdot 10^{-14}$. All signs, factors of $2,\pi,4\pi$, $(x-i0)^{-1}$, $(-D^2-\lambda^2-i0)^{-1}$, pullback $+C(h,g)$, and $\|Dg\|_w\le\|g\|_X$ confirmed symbolically & to 40+ digits in mpmath. |
| **Sec 3: Jacobi basis & Poincaré $1/132$** | 162–188 | **CONFIRMED** | 10x10 orthonormality verified to $10^{-51}$; sharp eigenvalue $n=11 \implies 132$ verified; $C_c^\infty$ density and boundary terms airtight. |
| **Sec 3: Tail bound & $2\times 2$ coercivity** | 189–244 | **CONFIRMED** *(LRG-6, ES-3, ES-17)* | Strip $.01937<.021$; band $.15\le u\le .35$ gives $d>1.111\cdot 10^{-7}$, excess $\le .3356/d$, $4.704\sqrt{(y-.2339)_+}/(1-.0244s)$; $73/132+.021=.5740<.58$; $\det(.78I-M)=+.005641>0 \implies \operatorname{Re}(A_2 V,V)_X\ge .22\|V\|_X^2$ on complex $X$. `tail_test()` separation $\ge 9.71\cdot 10^{-8}$ verified. |
| **Sec 4: Profiles, coverage, $I, B_Z, Q_Z$** | 245–334 | **CONFIRMED w/ LRG-7, LRG-8** *(FS-1, FS-3)* | $I, \partial_{p_r}\widetilde S, B_Z, Q_Z$ and $D\operatorname{Re} B_Z-\lambda\operatorname{Im} B_Z=\sigma Q_Z$ verified to $10^{-40}$ (with sign-flip negative control). 43,880-cell grid (0 violations) and v8 collar checks on Target `Yc/Qc/Dc` (128 & 192 bits) independently verified. |
| **Sec 4: Fractional-linear Bernstein extension** | 335–386 | **CONFIRMED** *(ES-4)* | Blaschke/half-angle denominator-clearing proof confirmed rigorously & numerically (extremal ratio $=1.0000000$; omitting lift factor fails negative control). Exact $1260\to 420$ subsampling ($k=3m+1$) and all sample factors ($1.4, 3.3, 1.004, 1.03, 1.1$) verified. |
| **Sec 4: Eq. (3) error table** | 387–415 | **CONFIRMED** | All 12 entries ($|E|, |E_u|, |R_V|$ spatial/phase across rows 1–7) independently recomputed and confirmed. |
| **Sec 5: Eq. (4) & gap projection** | 416–472 | **CONFIRMED w/ LRG-4** *(FS-1)* | $|\|H_0\|_X-1|<5.5\cdot 10^{-11}$, $\|\J j_t-H_0\|_X<2.34\cdot 10^{-10}$, $\|(\mathcal A-\beta)j_t\|_w<1.638\cdot 10^{-9}$, $\|V_0\|_X<1.687\cdot 10^{-7}$, $\|DS_{V_0}\|_w<6.11\cdot 10^{-7}$. With LRG-4 factor-of-3 repair using $6.11\cdot 10^{-7}$, $\|D_{V_0}\|_w \le .000979<.0011$ (and $\le .000333<.00034$ on row 4). |
| **Sec 5: Phase replacement & polarization** | 473–564 | **CONFIRMED w/ LRG-3, LRG-4** *(ES-5, ES-6, ES-7)* | Peak bound $|V_0'|<.0514<.055$; polarization with common invariant deletion exact (zero boundary term on $\{|x|=h_*\}$); velocity $L^2$ of $D_{H_0}$ is $1872.7<1900$ in quadrature; pullback $.001616<.0017$; off-strip $.00934<.0094$; $B_{H_0}-B_Z$ $.001837<.0019$; strip $.00680<.0069$; core $.000888<.001$ (LRG-3 verified in Arb & v8); total $.02101<.0211$ (or $.02134$ under loose LRG-4, still $\ll .060$). |
| **Sec 5: Pressure & Beta tail** | 565–598 | **CONFIRMED** *(FS-3)* | IBP $C(H_0,g)=\frac12\int p_r\overline{g'}jDj\,d\tau$ exact; pressure error $.000308<.00032$; $\mathrm{Beta}(k-1,5/2)$ tail above $10^{-11}$ is $2.40\cdot 10^{-13}$ (analytic bd $3.90\cdot 10^{-13}<6\cdot 10^{-13}$); $u=0$ replacement $7.51\cdot 10^{-6}<.00002$. |
| **Sec 6 (intro): Non-pole transfer** | 599–611 | **CONFIRMED** | Inverse $21.58<23$; spatial $4.01\cdot 10^{-6}<.00001$; phase $5.56\cdot 10^{-4}<.00059$; law change $2.40\cdot 10^{-8}\ll .00001$. |
| **Sec 6.1: Resonant cancellation & orbit costs** | 612–813 | **CONFIRMED w/ LRG-1, LRG-2** *(FS-4, ES-8, ES-10, ES-12)* | Jacobi Lyapunov $L'(z)=2(3z-2)P_z^2/(j(j+3))$ exact, max $14.5515\le 14.56$; Eq. (5) self-adjointness exact; Eq. (6) $<1.674\cdot 10^{-6}<2.1\cdot 10^{-6}$ (and LRG-2 exact $|Q_s|\le 1.872\ll 150$); orbit costs $.002164, .0000493, .0002265, .0001511$; imaginary residue $3.896\cdot 10^{-5}<.00004$ after LRG-1 repair. |
| **Sec 6.2: Restoring velocity pole** | 814–920 | **CONFIRMED** *(FS-6, ES-9)* | Moving cut $a_*\in(5.566,6.701)\cdot 10^{-12}$, $|d|\le 8.027|d+e_*|\le 8.1|d+e_*|$; 16 two-sided & one-sided cutoff tests passed; Jacobian $|e_d|<10^{-9}$ (FS-6 $57^2$ vs $40^2$ negligible); depth change $<10^{-7}$; total ray $<6.88\cdot 10^{-5}<.00008$; spatial $.002901<.0030$, phase $.003481<.0037$. |
| **Sec 7: Quadrature, continuation, Gauss, $2^{-60}$** | 921–1152 | **CONFIRMED** *(LRG-5, FS-5, FS-8..10, ES-11)* | Moment recurrence exact to $10^{-39}$; Row 4 primitive verified vs complex contour to $10^{-45}$; Noshiro-Warschawski univalence & square-map branch exclusion verified; $E_2$ bounds & $|\eta|\le 12.21<23.98$ confirmed; Gauss constant $8M\rho^{-2n}$ exact on $[0,1]$ for $\rho\ge 2$ (with negative control); radial $1.49\cdot 10^{-36}<10^{-34}$, velocity $4.18\cdot 10^{-19}<10^{-18}$; $2^{-60}$ error budget $1.81\cdot 10^{-14}<4\cdot 10^{-14}$. |
| **Sec 8: Assembly & physical signs** | 1153–1259 | **CONFIRMED** | Defect $\sqrt{.00036}+.000014+10^{-7}=.01899<.0191$; residual $.05024<.060$ ($.05048$ even under loose LRG-4); distance $.060/.22+.020=.29273<.300$ (margin $.0573>.050$ inside $.350$); $\chi=4\|H_*\|_X^2/\|g_*\|_w^2\in(.3012,.3015)$, $G=\chi^2 G_{\rm u}\in[.1085302,.3378723]$, $D_5=\chi^4 D_{5,\rm u}\in[-.0008846904,-.0000099602]$. |

---

## 5. Native C FLINT/Arb Line-by-Line Code Audit Table (`native/*`)

- **Binary Symbol & Library Verification (Independent + Replay):**
  - `otool -L` direct libraries: **ONLY** `libflint.24.0.dylib` and `libSystem.B.dylib`.
  - `nm -u` direct undefined symbols: **81** symbols — exclusively FLINT/Arb/Arf/Fmpz + compiler runtime (`___chkstk_darwin`, `___divti3`, `___udivti3`, `___stack_chk_*`) + C stdio/memory (`fopen/fscanf/fclose/printf/puts/putchar/fprintf/fflush/setbuf/exit/bzero/memcpy/___stderrp/___stdoutp`). **ZERO direct libm symbols. ZERO `double` or `float` declarations anywhere in `native/`.**
  - **Single-thread enforcement:** `flint_set_num_threads(1); CHECK(flint_get_num_threads()==1);` enforced at start and end of **both** translation units (`main.c` via `balls.h:57` & `main.c:38`; `arc/sign.c:334` & `arc/sign.c:382`).
  - **16B / v8 byte-identity checks:** `native/cheb84.dat` (`c3b28024...`), `native/f.dat` (`a1564f8c...`), `native/arc/balls.h` (`92cefe0a...`), `native/arc/orbits.h` (`d9ca8403...`) are **100% byte-identical** to 16B; `native/curve.h` (`fea26597...`) is **100% byte-identical** to v8.

| File | Lines | Audit Verdict | Specific Findings |
|---|---:|---|---|
| `native/balls.h` | 61 | **CONFIRMED** *(FS-7, LRG-7, ES-15)* | Outward Arb ops, 64-bit `long` static assert, `flint_set_num_threads(1)` checked. `upper`/`lower` omit `arb_is_finite` check (FS-7, unreachable). 43,880-cell grid not coded here (LRG-7, verified 0 violations). |
| `native/curve.h` | 5 | **CONFIRMED** *(LRG-7)* | Byte-identical to `v8/verify/curve.h`. All $[0,3.7]$ and $|l|\le 6$ bounds verified exact by rational monomial expansion. |
| `native/profile.h` | 57 | **CONFIRMED** *(ES-15)* | Lane-Emden $n=5/2$ Taylor recurrence (order 114), Cauchy tail $2^{7-114}$, and complex disk `safe()` test verified exact. Unused macros `I,J,K,NR,NX`. |
| `native/disks.h` | 61 | **CONFIRMED** *(ES-15)* | 62 Taylor disks through $r_e=5.355275458$, binary search with explicit ball-in-panel `CHECK`, exact $q(0)=1/3$. |
| `native/proj.h` | 62 | **CONFIRMED w/ LRG-5, LRG-8** *(FS-7, ES-15)* | 144-root `profiles()` and 62$\times$600-root `profile_check()` match v8. **LRG-5:** `eval()` L33 checks `absb(t)` instead of `absb(x)` (runtime-safe: all 12 callers have $\text{rad}(x)\le 10^{-25}$). **LRG-8:** omits v8 collar checks (independently passed in `audit_probe.c` at 128 & 192 bits). |
| `native/fields.h` | 45 | **CONFIRMED** | Loads `seed.dat` (64, $10^{-17}$), `field.dat` (19 pairs, $10^{-16}$), `cheb84.dat` (84 pairs, $10^{-15}$) with strict EOF check. Exact rational Jacobi orthonormal gradients $V_0\dots V_9$. |
| `native/pencil.h` | 181 | **CONFIRMED** *(FS-3, ES-15)* | All 7 box rows match paper table verbatim; confirmed `N, NU, NZ` are mode counts (`0..N-1`). Candidate solves (`arb_mat_approx_solve`, `arb_get_mid_arb`) are never trusted directly — validated anew in `residual.h`/`jets.h`/`major.h`. |
| `native/residual.h` | 128 | **CONFIRMED** | Exact Chebyshev product/shift/reflection rules (`ne=NU+5, nl=NZ+PL+1`), zero silent truncation, exact $Q_Z$ signs, exact $1260\to 420$ subsampling (`i%3==1`), all 1260 roots used for $H, H_s$ and phase forcing. |
| `native/jets.h` | 78 | **CONFIRMED** *(LRG-2, FS-1)* | 1600-root profile identities, exact Faà di Bruno derivatives, unaliased 20-root `F-f` ball transforms, all 16 pole jets, `seeds` at `1.001 < 5` (resolves FS-1!), collar checks. `< 6` on `field.dat` alone is too weak for pure Markov (LRG-2, actual $|Q_s|\le 1.872$). |
| `native/major.h` | 42 | **CONFIRMED** | All 4 exponential weight rows, pressure row 1 sum, derivative sums, `Qc` & `Dc*seeds` at `2.7`, and `Qc` tail `48..143 < 2e-14` match paper verbatim. |
| `native/thresholds.h` | 51 | **CONFIRMED w/ LRG-3, LRG-6** | All 640$\times$384 tail constants (`j=224`, `.2339`, `4.704`, `3.751`, `73`, `1.45`, `18`, `73/132+.021<.58`) and Eq. (3) sample ceilings match paper. **LRG-6:** L18/22 non-conservative branching (runtime-safe: separations $\ge 9.71\cdot 10^{-8}, 4.60\cdot 10^{-5} \gg 2^{-127}$). **LRG-3:** $|H_0'|\le .545$ not checked here (verified $.5203<.545$ in `audit_probe.c`). |
| `native/domains.h` | 96 | **CONFIRMED** *(ES-13)* | 40-coeff $y_0$ monotonicity on 512 intervals, exact Taylor disk `depthdisk()`, Noshiro-Warschawski univalence, 11 cuts, linear vs square map, all row-4 & box-`l` disk bounds verified. Redundant `!(k==1&&j==0)` at L55. |
| `native/speed.h` | 251 | **CONFIRMED** *(FS-5, FS-8..10)* | Exact moment recurrence, exact Row 4 primitive (`T>0, T<0, |T/b^2|<.001` + `arb_sqrtpos`), Newton guard `|e|<1e-6` + `domains.h` `ss<12.49` ensures $|\kappa T_{\rm ball}|<5.9001<6$ (FS-5). Fixed-point $2^{-60}$ branch verified overflow-free (`-ftrapv`), all unit error bounds confirmed ($1.81\cdot 10^{-14}<4\cdot 10^{-14}$, $1.56\cdot 10^{-14}\ll 3\cdot 10^{-13}$). |
| `native/assemble.h` | 110 | **CONFIRMED** | Exact IVT `locate()`, 70 panels ($\le 90$), exact signs in `re` (`+im[11]`) and `im` (`-im[10]-im[12]`), `cheb84` $10^{-15}$ full-constant eval, `tail-fro < .00385`, Sylvester positive interval pivots on `.70I-(G+G^T)/2`. |
| `native/main.c` | 41 | **CONFIRMED** | Exact $2\times 2$ determinant test for $.78I-M>0$, `.060/.22+.020<.300`, 7 box loops, exact cap stdout, single-thread recheck, tail-call to `signed_arc()`. |
| `native/arc/balls.h` | 61 | **CONFIRMED** | Byte-identical to 16B `native/balls.h`. |
| `native/arc/orbits.h` | 168 | **CONFIRMED** | Byte-identical to 16B `native/orbits.h`. Includes `_Static_assert((-1L>>1)==-1)`, outward $2^{-40}$ geometry, exact `isqrt` check. |
| `native/arc/sign.c` | 406 | **CONFIRMED** *(ES-14)* | Identical kernel to 16B `native/sign.c` with single-thread rechecks and tightened Theorem 1 `bound()` gates (`[.1085302, .3378723]`, `[-.0008846904, -.0000099602]`); outward `hull` for negative $D_5$ and directed-rounding `emit()` verified; all 5 arc sign/mutant controls enforced. Cosmetic older 16B prose string at L392. |
| `native/{cheb84,f,field,seed}.dat` | 4 files | **CONFIRMED** | `cheb84.dat` and `f.dat` byte-identical to 16B; `seed.dat` (64 ints) and `field.dat` (19 pairs) sums & derivatives independently verified. |

---

## 6. Isolated Replay & Verification Results

Staged 34 target files + 397 read-only pinned sibling inputs into isolated `replay/` mirroring relative paths, and executed `sh verify/reproduce.sh --higher --with-inputs` (`logs/isolated_replay.log`, exit code **0**, wall time **23m 52s**):

- **Pinned Inputs:** `PASS verify/INPUTS.sha256 397` (verified pre- and post-build) + byte-identical `cheb84.dat` and `f.dat` vs 16B.
- **128-bit Native Run:** 81 `nm -u` imports, `['libflint.24.0.dylib', 'libSystem.B.dylib']` via `otool -L`, zero direct libm; passed in **471.3 s**; **byte-identical** to archived `verify/caps.log`.
- **192-bit Native Run:** 81 `nm -u` imports, `['libflint.24.0.dylib', 'libSystem.B.dylib']` via `otool -L`, zero direct libm; passed in **913.8 s**; **byte-identical** to 128-bit stdout and `verify/caps.log`.
- **All 6 Mutation Controls Rejected (exit 2):**
  1. `tail`: `d("3.751") -> d("7.502")` (exit 2)
  2. `tail`: `c=d(".22") -> c=d(".12")` (exit 2)
  3. `arc`: `plus(v.re,v.bare) -> minus(v.re,v.bare)` (exit 2)
  4. `arc`: `eps=dec(".35") -> eps=dec(".40")` (exit 2)
  5. `fit`: `g[i][NCOL-1]=q; -> g[i][NCOL-1]=neg(q);` (exit 2)
  6. `fit`: `scale(3,times(h,terms[3])) -> scale(2,times(h,terms[3]))` (exit 2)
- **PDF Reproducibility:** Two independent 3-pass `pdflatex` builds stabilized `.aux`, produced **0 final warnings/overfull/underfull/missing-char diagnostics**, and matched archived `paper/main.pdf` **byte-for-byte via `cmp`**.
- **Package & Receipt Integrity:** `PASS PACKAGE.sha256 33`, `milestone.json` unfiled/pending & all 32 evidence hashes matched.

---

## 7. Blind-vs-Unblinded Diff

Frozen blind verdict hash: `e8b78f7b73a405e6211ffdc455819f3e750f127275c5a5e682cae3e13fc9641c  blind/BLIND_VERDICTS.md` (UTC `2026-12-20T03:52:09.594841+00:00`).

| Item | Phase A (Strictly Blind) Prediction / Finding | Phase B (Unblinded) Outcome | Status |
|---|---|---|---|
| Overall Verdict | PASS conditionally on C/replay/upstream (0 F, 0 SG) | Confirmed PASS (0 F, 0 SG) across full C, upstream, and isolated replay | **MATCH** |
| LRG-1 ($n\ge 2$ imag residue) | Genuine math omission in Sec 6.1, repairs to $3.896\cdot 10^{-5} < .00004$ | Unchanged (pure analytic transfer step) | **CONFIRMED** |
| LRG-2 ($W'/r$ Markov $> 150$) | Pure Markov on `< 6` gives $265.2 > 150$; check `field.dat` in Phase B | `jets.h:74` indeed checks only `< 6`; direct `field.dat` check gives $|Q_s|\le 1.872 \ll 150$ | **CONFIRMED & REPAIRED** |
| LRG-3 ($|H_0'|\le .545$) | Uncited in `main.tex`; check C/v8 in Phase B | Unchecked in C; traced to v8 Sec 2 ($|h'|<.49$) + $|V_0'|<.055$, AND directly verified $.5203 < .545$ in Arb | **CONFIRMED & TRACED** |
| FS-1 (collar $2s/L_*-1 > 1$) | Technically exceeds $1$ on upper half of collar | `jets.h:69` ALREADY checks `bound_series(seeds, 64, 1.001) < 5`, and `radii[10]^2 < L_*`! | **RESOLVED IN C** |
| FS-3 ($N, N_u, N_l$ mode count) | Required to be mode counts (`deg = N-1`) | Confirmed mode counts throughout `pencil.h`/`residual.h`/`jets.h`/`major.h` | **CONFIRMED IN C** |
| FS-5 (Newton guard) | Prose omits residual guard for $|\kappa T_{\rm ball}|\le 6$ | `speed.h:47` ALREADY checks `lt(absb(e), "1e-6")`; coupled with `domains.h` `ss<12.49` gives $< 5.9001 < 6$ | **RESOLVED IN C** |
| ES-4 ($H, H_s$ root count) | Must be 1260 roots (420 would fail) | Confirmed `residual.h:72` notes `p.h, p.hs` at all 1260 roots | **CONFIRMED IN C** |
| **NEW Phase B:** LRG-4 | Invisible blind (depended on v8 Sec 11 & 12.4 formula!) | Caught dropped factor of 3 in frozen-period bound (`165` vs `488`); repaired two ways without affecting Theorem 1 | **PHASE B DISCOVERY** |
| **NEW Phase B:** LRG-5,6,7,8 | Code/upstream structure invisible blind | Caught `proj.h:33` midpoint guard, `thresholds.h:18,22` branching, uncoded 43,880-cell grid, omitted `proj.h` collar checks — all verified sound at runtime / in independent scripts | **PHASE B DISCOVERIES** |

---

## 8. UTC Timeline

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T03:27:17Z` | Pinned START SHA-256 and `stat` of all 34 target files (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`). |
| `2026-12-20T03:27:18Z` | Entered **Phase A (Strictly Blind)** — read ONLY `paper/main.tex` (1259 lines); launched 2 parallel blind read-only math subagents + ran `blind_verify_all.py`, `blind_adversarial_tests.py`, `blind_verify_gaps.py`. |
| `2026-12-20T03:49:18Z` | Blind Math Subagent 1 (Sec 1–5) completed. |
| `2026-12-20T03:50:19Z` | Blind Math Subagent 2 (Sec 6–8) completed. |
| `2026-12-20T03:52:09Z` | **Phase A FROZEN** — wrote read-only `blind/BLIND_VERDICTS.md` and pinned SHA-256 into `hashes/BLIND_FREEZE_SHA256.txt`. |
| `2026-12-20T03:52:10Z` | Entered **Phase B (Unblinded)** — audited metadata, verify scripts, core C headers, and launched 3 parallel read-only subagents (Core/Transport C, Quad/Arc C, Upstream Compatibility). |
| `2026-12-20T04:04:13Z` | Upstream Compatibility Subagent completed (uncovered LRG-4, verified 397 inputs & 16B byte-identity). |
| `2026-12-20T04:08:02Z` | Quad/Arc Native C Subagent completed. |
| `2026-12-20T04:12:25Z` | Core/Transport Native C Subagent completed. |
| `2026-12-20T04:13:29Z` | Staged isolated `replay/` (34 target + 397 read-only pinned inputs), launched `sh verify/reproduce.sh --higher --with-inputs`, and ran `phase_b_independent_checks.py` (exact `Fraction` 43,880-cell + `curve.h` + `seed.dat`/`field.dat` + LRG-4 checks). |
| `2026-12-20T04:37:21Z` | Isolated replay completed cleanly (**exit 0**, 128-bit 471.3 s + 192-bit 913.8 s + 6 mutations + 2$\times$3-pass PDF byte match + 397 inputs + 33 package files). |
| `2026-12-20T04:37:50Z` | Executed independent Arb probe (`audit_probe.c` at 128 & 192 bits: v8 collar checks, $|H_0'|$ bound, `radii[10]^2 < L_*`) and independent `nm -u` / `otool -L` dump (`logs/nm_otool_independent.log`). |
| `2026-12-20T04:38:14Z` | Pinned END SHA-256 and `stat` (`hashes/END_SHA256.txt`, `hashes/END_STAT.txt`); confirmed **100% IDENTICAL** via `cmp`, and confirmed `blind/BLIND_VERDICTS.md` freeze hash intact. |

---

## 9. Target Immutability Verification (START vs END SHA-256 & Stat Table)

Confirmed via `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` (exit 0) and `cmp hashes/START_STAT.txt hashes/END_STAT.txt` (exit 0). Every file below was **100% identical** in SHA-256, byte size, and nanosecond mtime between `2026-12-20T03:27:17Z` (START) and `2026-12-20T04:38:14Z` (END):

| Relative Path | Size (B) | UTC mtime (START = END) | SHA-256 (START = END) |
|---|---:|---|---|
| `HANDOFF.md` | 2659 | `2026-12-20T02:54:59.596467Z` | `3c54890acb0e1a6dcf0bfdef54c65352577cc1a8a4eeb843fbb3fe9200874694` |
| `PACKAGE.sha256` | 2710 | `2026-12-20T02:57:27.089931Z` | `b29cd3f38cffc74ec691f49e4fd9bc2f47421b65752fdc870992b321e37aa6ac` |
| `STATUS.md` | 2212 | `2026-12-20T02:54:59.594121Z` | `35552dbe88b772afd541fd09e002b7ade8b2bbd7066bdf705cecfdf50a105db5` |
| `milestone.json` | 11613 | `2026-12-20T02:57:27.089056Z` | `0eb9c1d706789699715d0cd0b885c8cfd9b2933f2eb3cc4ce126f4b203902d07` |
| `native/arc/balls.h` | 2852 | `2026-12-20T02:07:38.154353Z` | `92cefe0ab3238f0fe6021c30fb7b1f41bc392f0355695051e4559c5b7187f837` |
| `native/arc/orbits.h` | 6657 | `2026-12-20T02:07:38.154818Z` | `d9ca840311f5606431f3c888ebf0fef52c2ec219dcd1667afff949b22234a219` |
| `native/arc/sign.c` | 18038 | `2026-12-20T02:33:28.083857Z` | `db630bf3712d85585f59c5ba0170c761e43d733304b24acb737a57aeef29de1a` |
| `native/assemble.h` | 4577 | `2026-12-20T02:33:28.084270Z` | `7ffb6b4281e970b7c57d7653aabb7af9da226d2e47747c388dbdf987f2e63a9a` |
| `native/balls.h` | 2852 | `2026-12-20T02:10:41.876838Z` | `c1b4f467a135776b928e7576ff3c358015fe0b8539f6af06120c4dadafd01b39` |
| `native/cheb84.dat` | 2276 | `2026-12-20T02:07:38.148559Z` | `c3b2802417c580f3d9bb4d52914775c1d9e60b708c02b558b1800c3341a7ca58` |
| `native/curve.h` | 352 | `2026-12-20T02:07:38.144136Z` | `fea26597cc9ba62b52712bbb594d07670a025114c59f3eca00603f5fa2d94b95` |
| `native/disks.h` | 2455 | `2026-12-20T02:10:41.877323Z` | `be9d4c58922e09923612ff7a8dabe0d759fd08d86d47bcf422a98d03f4beb577` |
| `native/domains.h` | 4117 | `2026-12-20T02:22:04.408452Z` | `4ee5b6b6d4b50b5d9647eed74c892aaf42bcf0242a3574276465ca067b685702` |
| `native/f.dat` | 112 | `2026-12-20T02:07:38.148968Z` | `a1564f8cdf7b001d01befa3c28c0f79d965065fa0c502129476ecbe5177a20cf` |
| `native/field.dat` | 605 | `2026-12-20T02:09:37.728366Z` | `73511f33524e0afd12f7faccf3ec1707b8f7b35a6d04ea714b0c9b7319a17494` |
| `native/fields.h` | 1862 | `2026-12-20T02:11:49.469924Z` | `36bd61808446ca898a0cae86294a2903a80ad19d6cd98fb2b8e4236a2aafe559` |
| `native/jets.h` | 3051 | `2026-12-20T02:33:28.083648Z` | `f41004eec187a725995cce5e2e62e3f06d97331612943c9e209d164dfff7e034` |
| `native/main.c` | 1872 | `2026-12-20T02:33:28.083978Z` | `64c93c66fd6e4d4c919eceb2802c2d6b42f9ded24521dd048fc6627c67a8cc71` |
| `native/major.h` | 1663 | `2026-12-20T02:23:57.603633Z` | `1917d65f2ba2ad6471cf9a9e24bc768cc283b8f5249a69ca518e99878864125b` |
| `native/pencil.h` | 7692 | `2026-12-20T02:16:38.837905Z` | `1f10fa68e363bd555789380124bfdc1610d6ae492be143e0de12bfa8fd0c8b25` |
| `native/profile.h` | 2092 | `2026-12-20T02:10:41.877042Z` | `bccdea49a10f98beffb8b596f297679e58c4511ff0d571153bd13cc5d4f9137e` |
| `native/proj.h` | 2655 | `2026-12-20T02:10:41.877867Z` | `9423c78fbb585b3c2b70e6dea444b6937bf0880b9e49e39500d840edfb64bae5` |
| `native/residual.h` | 4702 | `2026-12-20T02:21:24.370686Z` | `7cc70472e6d9af710ef53a554fbbd712cd92594346272407c6b829494382447b` |
| `native/seed.dat` | 636 | `2026-12-20T02:09:37.727350Z` | `40751aff4c4df846e1ef961307539d0558794bfe1326f3eec6b2ab98600a90e4` |
| `native/speed.h` | 10477 | `2026-12-20T02:33:28.084558Z` | `8426ea91ddba5a3eeb0681f6ad7d84b4927825b0e3aa2c59c239274ad4d4b314` |
| `native/thresholds.h` | 2333 | `2026-12-20T02:33:28.084430Z` | `391c7bcc90f8130c2a34c967be75691a934f8077b6c7d7691673b90b5b40e415` |
| `paper/main.pdf` | 376809 | `2026-12-20T02:57:27.062019Z` | `b5b95735bd2511e8b56d5f44070b8ff44c32fe6f1a05dbb1e5c13a8039734038` |
| `paper/main.tex` | 57095 | `2026-12-20T02:57:25.320635Z` | `cc8767b25b43c5214a19d44666cb235af15b1fac7d02c78666e547399b654693` |
| `verify/AUDIT.md` | 3910 | `2026-12-20T02:54:59.598702Z` | `8df031318b6ee0779ed793524a155fd3c4dbb9c1253d21830d3f9ebd8f82a7e0` |
| `verify/INPUTS.sha256` | 47208 | `2026-12-20T02:33:37.073616Z` | `53b9f0d8ac9b99b7fa71cf96ecd4b87d22a580dd0c27b196dea9863a2006a91f` |
| `verify/caps.log` | 2238 | `2026-12-20T02:33:28.093425Z` | `621d6a9c3ef424036c925ba025c228561d4a08d215c99236dc53136c1785b36f` |
| `verify/check.py` | 2009 | `2026-12-20T02:39:39.025480Z` | `3bbfee853393617a29428631c01f3eb53e3c7dd8db82fd00ba93259d964ecff7` |
| `verify/native.py` | 4880 | `2026-12-20T02:39:39.017931Z` | `528411838d5fa54a67550c65da83a580a1e48e3103b0be6a2c2a256b43f2080d` |
| `verify/reproduce.sh` | 2321 | `2026-12-20T02:53:50.058501Z` | `7ebb193650e42fad5b2fbf2366a35d88d345fbec9c4dbc9cccb1ca10d6e773b5` |

---

## 10. Audit Evidence Artifacts (All Inside Audit Directory)

- `hashes/START_SHA256.txt`, `hashes/START_STAT.txt`, `hashes/END_SHA256.txt`, `hashes/END_STAT.txt`
- `blind/BLIND_VERDICTS.md` (read-only) & `hashes/BLIND_FREEZE_SHA256.txt` (read-only)
- `scripts/blind_verify_all.py`, `scripts/blind_adversarial_tests.py`, `scripts/blind_verify_gaps.py`, `scripts/phase_b_independent_checks.py`, `scripts/audit_probe.c`, `scripts/pin_hashes.py`, `scripts/freeze_blind.py`, `scripts/setup_replay.py`
- `logs/start_pin.log`, `logs/blind_verify_all.log`, `logs/blind_adversarial_tests.log`, `logs/blind_verify_gaps.log`, `logs/blind_freeze.log`, `logs/phase_b_independent_checks.log`, `logs/setup_replay.log`, `logs/isolated_replay.log`, `logs/audit_probe.log`, `logs/nm_otool_independent.log`, `logs/end_pin.log`
