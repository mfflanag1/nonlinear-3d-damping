# Re-audit of `recurrence/track_b_slow_drift_v2/` against `REVIEW_SLOW_DRIFT.md` (Audit A)

**Object:** `recurrence/track_b_slow_drift_v2/`, release #29 v2 ("Precession and deformation of the slow field of a star"). It contains `paper/main.tex` (2510 lines), `paper/main.pdf` (32 pp.) and 30 manifest entries. The reference is the v1 report `independent_audit_general_k_and_slow_drift_20261218/REVIEW_SLOW_DRIFT.md`, which found **0 F / 0 SG / 3 LRG / 0 FS + 8 ES**.
**Date:** 18 Dec 2026. Start pin 16:56:42Z, end pin 17:17:13Z.
**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`), as an independent cross-model hostile referee of a Codex GPT-6.3-Astra package. I wrote no part of the package.

**Isolation:**
- I wrote only inside `recurrence/independent_audit_slow_drift_v2_and_low_beta_20261218/`.
- Every other directory was read-only. The replay ran on `scratch/snapshot_slow_drift_v2/`.
- I ran no git, GitHub, network, registry or external-model commands.
- All scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1`).

This was a re-audit, not a blind audit: I read the reference report and `DIFF_V1_TO_V2.md` first, as instructed. All derivations and scripts below are my own. None imports package code.

---

## 0. Verdict

**v2 achieves 0 F / 0 SG / 0 LRG / 0 FS.**
- All three v1 LRG are closed by correct, complete arguments.
- All eight v1 ES items are addressed.
- I found three new exposition items, all minor. None affects a proof.

| Class | v1 report | **v2 (this audit)** | Items |
|---|---|---|---|
| Fatal (F) | 0 | **0** | none |
| Substantial gap (SG) | 0 | **0** | none |
| Locally repairable gap (LRG) | 3 | **0** | LRG-1, LRG-2, LRG-3 closed (§3) |
| Formula/sign slip (FS) | 0 | **0** | none in the new text or the new `verify/` scripts |
| Exposition/scope (ES) | 8 | **3 new** (ES-v2-1…3); all 8 earlier items resolved | §4 |

**Checks run:**

| Check | Result |
|---|---|
| Exact checks (`audit_a/a_symbolic.py`) | **61/61 PASS** |
| Polytrope numerics, corrected harness (`a_numeric.py`) | 42/49 |
| Converged re-run of the 7 failures (`a_concentrated.py` 20/20, `a_binet_tight.py` 4/4) | **24/24 PASS** |
| Independent rebuilds of v1 and v2 | byte-identical |
| Replay (`verify/reproduce.sh`) | PASS |
| Manifest | 30/30 |
| Numbering | 62/62 equations and 16/16 results preserved |
| Line map | 26/26 claimed ranges land on the stated content |

The 7 failures in the corrected harness are all quadrature artefacts of my own code, explained in §5. The first harness is also kept, with its diagnosis.

---

## 1. Integrity (task item 1)

| Object | SHA-256 | Start 16:56:42Z | End 17:17:13Z |
|---|---|---|---|
| v2 `PACKAGE.sha256` (30 entries) | `b47b6f616fbfd48935bfb0167c88d1c97d3b8ed7a96bf859ddafd2ce66fbc16d` | 30/30 OK | 30/30 OK |
| v2 `paper/main.tex` | `dde346e9333d30fdeae5195df0c4ae02fd62b79ff0366898671c8dc83b153bf6` (= DIFF claim) | match | match |
| v2 `paper/main.pdf` | `64e0cdfff1ad52b0711ff2c706c4a991be2885f512657f460c42674f31afff6b` (= DIFF claim) | match | match |
| v1 `PACKAGE.sha256` | `4d105485ed57e071c8c917ac4937bf08a7a83def55ce9cf14ffaa998c266caae` (= v1-required) | 19/19 OK | 19/19 OK |
| v1 `paper/main.tex` | `7853ffc311b63291a47b37cda60e716081f138cbacacada5eb0ce0dd5541a000` (= v1-required) | match | match |
| v1 `paper/main.pdf` | `52b2f80fbb48ca1645cccc5aa7b74a569fffe9e56339f30b9794bd3b334e6751` (= v1-required) | match | match |
| Reference `REVIEW_SLOW_DRIFT.md` | `8199ba1462fb8bc7dccba4d480979104b5b69ecf7a7858e2272da0b81f9daebf` (= DIFF claim) | match | match |

Further integrity results:
- Per-file pins (`pins/start_*.sha256` and `pins/end_audit_a_*.sha256`): all 20 v1 files and all 31 v2 files are byte-identical from start to end.
- No package file is newer than the start pin.
- Unlisted files: none besides `PACKAGE.sha256` itself, in both packages.

**v1 is unchanged.**

## 2. Preservation of numbering (task item 2)

I compiled v1 and v2 myself (`audit_a/build_v{1,2}/`), with three passes, `-no-shell-escape` and the package's `SOURCE_DATE_EPOCH`. **Both PDFs are byte-identical to the pinned ones:** v1 has 28 pp. and v2 has 32 pp.

Comparison of the two `.aux` label tables (`audit_a/labels_compare.out`):
- **62/62 equation labels and 16/16 result labels have identical numbers.** So do all 10 section and 3 subsection labels.
- No numbered label is new in v2. v1 equations are contiguous 1–62.
- Lemmas A and B are unnumbered (`\newtheorem*`), so they shift nothing.

Comparison of content (`audit_a/content_compare.out`):
- 17 labels sit in 15 statement groups whose text changed.
- Every change is either a documented rename or an explicit exponent replacing an existential one:
  - renames: $b\to\varphi$, $m\to\bar A$, $c\to\psi_3$, $L\to\mathcal L$, $L\to L_{\rm b}$, $\beta\to\beta_{\rm out}$, $\kappa\to\kappa_{\rm tail}$;
  - explicit exponents: $m_0'=13$, $m\to m_{\rm pr}$, $\kappa=1/q_*=1$ in (44), and $\delta^c\to\delta^\alpha,\delta^{2r_{\rm clip}/3},\delta^{r_B/2}$.
- No other numbered statement changed.
- The package's `continuity.py` claims the same 15 groups, and its replay matches.

## 3. The three LRG repairs (task item 3)

### LRG-1: chart and primitive losses. **Closed.**
Lemma A (lines 1183–1281), the cost paragraph (1306–1316), Lemma 8.1 (1318–1338), (costprim) (1477–1514), §9.1 (1562–1598) and (50) (1874–2019).

**Algebra, checked exactly with a non-polynomial $B_0$ with $B_0(0)=0$:**
- the factorization $2Ey-B_0-J^2=(y-a)(d-y)C_0$;
- $J^2=adC_0(0)$;
- $\partial(2E,J^2)/\partial(a,d)=\begin{pmatrix}C_a&C_d\\ dC_a&aC_d\end{pmatrix}$, with determinant $-g_TC_aC_d$;
- $\det\partial(a,d)/\partial(m_0,l^2)=1/l$, so $\det d\mathcal A=-2C_aC_d$;
- root slopes $g_TC_a$ and $-g_TC_d$;
- $|\partial(E,J)/\partial(p,d)|=pg_TC_aC_d/(2J)$;
- the midpoint test giving $C_0(m_0)g_T^2/4\le J_c^2-J^2\le(\max C_0)g_T^2/4$.

**Stratum table, on true Lane–Emden polytropes $k=1.2,\,3/2,\,3,\,3.4$ on $E\le e_b=0.75e_0$:**
- Each sample has 177–255 orbits, of which 25–41 cross the surface.
- $(\Delta-\pi)/J$, $T$, $(J_c^2-J^2)/g_T^2$ and $|e^{2i\Delta}-1|/J$ are all bounded above and below.
- The lower constants depend on the star, as ES-1 now says: the divisor ratio is $\ge0.48,\,0.29,\,5.8\times10^{-4},\,2.4\times10^{-6}$ for the four stars.
- "No power of distance to $R^2$" holds. Surface crossers stay away from circularity because $E_c(R)=e_0/2>e_b$.

**Cost calculus, re-derived independently and encoded as $(u_0,u_1,u_2)$ arithmetic:**

| Quantity | Cost |
|---|---|
| roots | $(0,1,3)$: slope $g_T^{-1}$, quadratic divided by slope |
| $1/y$ | $(2,5,8)$, from $a\ge cJ^2$ |
| $\Delta$ | $(0,5,8)$ |
| $e^{\pm2i\Delta}-1$ | $5,10$ |
| $1/F$ | $(1,7,13)$ |
| $\sqrt a$ | $(0,2,5)$ |
| $J/\sqrt a$ | $(0,4,7)$ |
| flow composition | $(0,4,8)$ |
| after rotation | $(0,5,10)$ |
| $(dZ)^{-1}$ | $5\cdot5+1=26$ (needs $\lvert\det dZ\rvert\asymp JT$, consistent with $d\mu$) |
| second derivative of the inverse | $3\cdot26+10=88$ |
| $V$ at the flowed point | $(0,1,4)$, using $\lvert\nabla^2V\rvert\le C\lvert x\rvert^{-2}$ |
| $W_0$ | $(1,7,13)\Rightarrow$ **$m_0'=13$** ✓ |
| bracket $\{P_\eta,W_0\}$ | $1+7$, then $\max(4+7,1+13)=14$ |
| $\zeta'$ term | $2+1+7=10\le14$ |
| exponent in (costprim) | $\xi=\eta^6$ gives **$m_{\rm pr}=84=6(m_0'+1)$** ✓ |
| $b_j$ coefficient row | $62+26=88$ |
| §9.1 bullets | $\le88<100$, so $\Lambda_\rho=\rho^{-100}$ |
| (50) | **$m=10\cdot100=1000$** ✓ |

Two remarks on the table:
- The bound $\lvert\nabla^2V\rvert\le C\lvert x\rvert^{-2}$ is correct and in fact generous. From the radial ODE with a Lipschitz coefficient and $v_2(0)=0$, the Hessian is $O(1/\lvert x\rvert)$ near the center.
- The `geometry.py` cost tuples coincide with mine.

**Exponents in (49)–(59), all exact:**
- $\Lambda^3N^3\omega^{-2}=\upsilon^{-1411}$, and $\tfrac12-1411/4000>0$.
- Both frequency errors are $O(\upsilon)$ with $\kappa=1$.
- $\upsilon^{1/3}=\delta^{1/12000}$.
- At $q=16$ the four block terms are $\upsilon^2,\upsilon^4,\upsilon^2,\upsilon^2$.
- (commcost) gives $\delta^{1/2}\upsilon^{-19}+\delta\upsilon^{-87}=o(\delta^{1/200})$.
- $1100b_*<a_1/2$.
- $2b_*<1/200$, so $\upsilon=o(\rho^2)$ and every convolution stays inside the margins $c\rho^2$.
- $\alpha=b_*/4<b_*/3$ absorbs $\sqrt{\log}$.
- $r_{\rm clip}$ matches the $L^1$ bound $\xi^{1/2}+\delta\xi^{-k-1}+\delta^{\beta_{\rm out}}$ with the $L^1$ weight $2/3$ for $L^{6/5}$.
- $r_B$ includes the $C\xi=C\delta^\epsilon$ of (clip).
- $c_{\rm tr}=r_P-\beta_*$ uses $r_P\le1/8<1/2$.
- $\nu<\min(k-1,1/4)$ matches $\nu<\min(\theta_0,1/4)$ in the proof of Lemma 8.2.

**Bookkeeping.** I checked each "factor of $\Lambda_\rho$" count in (50) for plausibility against the proof text, and each is an upper bound. Examples:
- zero mode $\le4$;
- (moll) $3$;
- high modes, strips and (swap) $\le5$ each;
- pairing with $R_j$ $3+3+1$;
- endpoint $3+1+1$.

The allowance of ten covers all of them. The counts are generous upper bounds, not sharp, as the paper says.

### LRG-2: uniform sublevel bound (44), $q_*=\kappa=1$. **Closed.**
Lemma B (lines 1600–1693).

*Corners and radial edge.*
- Exact: $\Delta_p/\sqrt d=F+2p^2F_a$.
- $F\ge c>0$ follows from $-\partial_yC_0\asymp1$, via $(C_0(y)^{-1/2}-C_0(0)^{-1/2})/y=\int_0^1\partial_yC_0^{-1/2}(ty)\,dt$.
- $F$ is $C^1$ from the three-node $C^2$ bound with $B_0\in C^4$.
- So $\Delta_p\ge(c/2)\sqrt d$ on $p\le p_0$. That single neighborhood contains the central wedge and the unique surface point $(0,R^2)$ of $E\le e_0$.
- Strip length $\le C\omega/\sqrt d$ and Jacobian $\le C\sqrt d$ give $O(\omega)$.
- Numerically, on $0<d\le R^2$ including $d=R^2$:
  - $\min F=0.156,\,0.139,\,1.2\times10^{-2},\,4.3\times10^{-4}$;
  - $\min\Delta_p/\sqrt d=0.146,\,0.119,\,7.0\times10^{-4},\,4.8\times10^{-7}$;
  - in both lists the four values are for $k=1.2,\,3/2,\,3,\,3.4$.
- These lower constants are positive but tiny for concentrated stars, consistent with the new ES-1 paragraph.

*Monotonicity of $H_M=rM'/M$*, the step milestone.json flags as "especially the scale derivative":
- Exact:
  - $\frac{d}{dr}[\,r^3(\psi'^2/2+A_s\psi^{\gamma+1}/(\gamma+1))+r^2\psi\psi'/2\,]=A_sr^2\psi^{\gamma+1}(3/(\gamma+1)-1/2)$, which is positive iff $\gamma<5$;
  - dividing by $-r^2\psi\psi'/2$ gives $v_s-1+2H_M/(\gamma+1)$;
  - $rv_s'=v_s(H_M+v_s-1)$, which is positive because $H_M>2H_M/(\gamma+1)$;
  - $1/H_M=\int_0^1t^2(\psi(rt)/\psi(r))^\gamma dt$.
- Numerically, $H_M$ is strictly decreasing on $(0,R)$ for all four stars, from $3$ at the center to $10^{-11}$–$10^{-23}$ at $R^-$.

*Dilation at fixed $u_+$:*
- Exact: the Binet first integral fixes $K_\lambda$ with $K_\lambda(1)=K_\lambda(u_+)=0$.
- The identity (numerator of $\lambda\partial_\lambda\Phi$) $=\iint M(\lambda/z)M(\lambda/t)[H_M(\lambda/z)-H_M(\lambda/t)]\,dt\,dz$ holds to $10^{-20}$ (mpmath).
- At the circle, $\partial_H[2\pi(1+H)^{-1/2}]<0$.
- The Binet representation of $\Delta$ equals the chord formula (angle) to $\le2\times10^{-9}$ on all four stars (`a_binet_tight.out`).
- $\partial_\lambda\Delta>0$ at fixed $u_+\in\{1.0005,\dots,20\}$, $\lambda\in[0.05,0.98]R$, by Richardson differences:
  - resolved positive at 120/120 points ($k=1.2$ and $3/2$);
  - 119/120 at $k=3$;
  - 117/120 at $k=3.4$.
- The unresolved points are near-circular orbits at $\lambda\ge0.93R$, where $H_M\le10^{-15}$ and $\lvert\partial_\lambda\Delta\rvert\sim10^{-9}$ sits at the noise floor. None is significantly negative: min derivative/noise is $-1.6$.
- Near-circle $\Delta=2\pi(1+H_M)^{-1/2}$ holds to $5\times10^{-7}$ or better.

*Compact remainder.*
- On $\{p\ge p_0/2,\ E\le e_0\}$ one has $\max d<R^2$ by compactness, so the rectangles stay in $\lambda<R$, where $H_M'<0$ applies.
- $\partial(p,d)/\partial(\lambda,u_+)=2\lambda^2/u_+^2$.
- Continuity of $\partial_\lambda\Delta$ through $u_+=1$ follows from $\Delta\in C^1(p,d)$.

*$\kappa=1$ directly.* The $(E,J)$-measure of $\{\lvert\Delta-\Delta_0\rvert\le\omega\}$, halved twice in $\omega$, gives fitted exponents:

| Star | Fitted exponents |
|---|---|
| $k=1.2$ | 1.005, 1.040 |
| $k=3/2$ | 1.015, 0.998 |
| $k=3$ | 1.024, 0.956 |
| $k=3.4$ | 0.859, 0.931 (coarse grid, star concentrated) |

### LRG-3: the angular $C^2$ bound (17). **Closed.**
Lines 537–584.

Exact checks:
- $d^2=(r-r')^2+rr'\lvert n-n'\rvert^2$.
- The cap with chord $a$ has area $\pi a^2$, so the azimuthal density is $2\pi a$, and $dx'\le Cr^3a\,da\,db$.
- $d\ge r(a+b)/2$ on $r'\ge r/2$.
- $\int_0^\infty(a+b)^{-3}db=1/(2a^2)$.
- The subtracted near integral is $\int_0^2\!\int_0^{1/2}a^{3/2}(a+b)^{-3}\,db\,da=\tfrac{3\sqrt2}{4}\arctan2-\tfrac{\sqrt2}{10}\approx1.033\le\sqrt2$.
- The unsubtracted integrand $a(a+b)^{-3}$ diverges logarithmically, so the subtraction is necessary.
- Far field: $\int_{r/2}^{2R}(r^2/d^3+r/d^2)4\pi d^2\,dd=4\pi(r^2\log(4R/r)+r(2R-r/2))$, bounded on $0<r\le R$.

Numerical check: $\lvert\partial_\phi^2K_\varepsilon(rn(\phi))\rvert\le C(r^2/d^3+r/d^2)$ uniformly in $\varepsilon\in[10^{-6},1]$, with maximum ratio $1.70$ over $2\times10^4$ random configurations.

The two remaining steps are correct:
- Holding the subtracted direction fixed makes the subtracted potential radial, so its angular Hessian is exactly zero.
- The regularized limit is justified by the uniform integrable majorant.

## 4. The eight v1 ES items, and the new ones

| v1 item | v2 response | Verdict |
|---|---|---|
| ES-1 constants | ¶ "Size of the constants" (154–161): $c_1$ depends on the star and $e_b$, tends to 0 as $e_b\uparrow e_0/2$, horizons qualitative | **Resolved** |
| ES-2 dependency table | "How the exponents depend on one another" (p. 32, lines 2431–2481) | **Resolved**; every entry checked in §3 |
| ES-3 $8\pi^2$ | polar integration (181–192) is exact: $4\pi r^2\cdot2\pi u\,du=8\pi^2J\,dr\,dJ$, two signs of $v_r$ give $T$. Conditional uniformity is credited to [B, L. 3.1] | **Resolved** |
| ES-4 (MS) on sectors | separate remark (1032–1038) with the weak-closedness proof | **Resolved** |
| ES-5 overloading | the six families are renamed (table in DIFF verified against the source) | **Resolved**, see ES-v2-1 |
| ES-6 replay regex | `(?i)\bwarnings?\b\|overfull\|underfull\|missing character\|\bundefined\b\|^!` catches 11/11 of my adversarial lines (pdfTeX `warning (dest)`, `WaRnInG`, Font/Class/Package warnings, `! ` errors) and excludes the infwarerr banner | **Resolved**, see ES-v2-2 |
| ES-7 receipt | `milestone.json` 2–5 "Unfiled local proposal … historical base … Rebase", 73–75 `"pending"`; HANDOFF 32; replay checks both | **Resolved** |
| ES-8 citations | DiPerna–Lions, Invent. Math. 98 (1989) 511–547 at the $(2,2)$ step; Osgood, Monatsh. Math. Phys. 9 (1898) 331–345 with $\int_{0^+}du/(u\log(4M_1/u))=\infty$. Both bibliographic data are correct | **Resolved** |

**New ES items (v2-specific, minor; none touches a proof):**
- **ES-v2-1: new symbol collisions created by the repair text.** Each is defined at its point of use, so no argument is ambiguous. One line of disambiguation would finish ES-5.
  - **$\lambda$:** the eigenvalue in (18) and at line 1284; $\lambda=\sqrt d$ in Lemma B (1658–1683); the partition $\lambda(n)$ in §9.4 (1908–1911).
  - **$u$:** $u=\lvert v_\perp\rvert$ in §2 (new, line 182); $u=\lambda/r$ in Lemma B; the profile $u$ in (18); $t=uT$ in Lemma 8.1.
  - **$F$:** the VP density $F$; the divisor $e^{\pm2i\Delta}-1$ in the proof of Lemma A; the profile $F(p^2,d)$ in Lemma B.
  - **$a,b$:** $a=\lvert n-n'\rvert$ and $b=\lvert r'-r\rvert/r$ in the proof of (17), against the squared turn $a$ and the bump $b$.
- **ES-v2-2: the warning filter is per line.**
  - TeX wraps log lines at 79 columns. A token split across a wrap is missed, which I demonstrated on a synthetic line.
  - The real v2 log has 45 lines of exactly 79 characters. My joined-log scan finds 0 hits beyond the banner, so this has no consequence here.
  - Suggestion: also scan the log with newlines removed.
- **ES-v2-3: the explicit exponents are very small.**
  - With the table's sufficient choices at $k=3/2$: $a_0=a_1=1/12000$, $b_*\approx3.5\times10^{-8}$, $\alpha=b_*/4\approx8.7\times10^{-9}$, $b_0<4.3\times10^{-9}$ and $\beta_*<4.3\times10^{-9}$.
  - This is legitimate. The paper calls the choices "sufficient" and "deliberately conservative".
  - One sentence giving this magnitude would stop anyone from quoting "explicit" exponents as physics.
  - The axial $\beta<1/32$ is unaffected.

## 5. Numerical harness record

Every failing first-pass check was diagnosed before any conclusion. All of them are artefacts of my scripts, not of the paper.

| Run | Failure | Cause | Fix and result |
|---|---|---|---|
| `a_numeric_v1_harness` | corner $F$, divisor | I used the unsubtracted $\int J C_0^{-1/2}dm/y$, whose $1/y$ peak is unresolved for near-radial orbits. The paper subtracts via $\int dm/y=\pi/\sqrt{ad}$. | subtracted form, PASS |
| same | divisor, $T$ | Grid not restricted to $E\le e_b$: it included circular orbits near $R$ with $E\approx e_0/2$. The $T$ threshold was arbitrary; the $k=3$ Kepler period at $R$ is 855. | restricted to $E\le e_b$, PASS |
| same | $k=3.4$ crash | Lane–Emden range too short for $n=4.9$ ($R=171.4$) | range extended |
| `a_numeric` (corrected) | 7 checks at $k=3/2$, 3, 3.4 | 10-point simplex rule for $C_0$ cannot resolve $B_0''$ concentrated at $y\lesssim10$ on orbits reaching $y\sim10^3$; relaxed `quad` tolerance | graded Peano-kernel $C_0$, converged to $\le4\times10^{-11}$ under rule doubling, chord and $\sqrt{adC_0(0)}$ agree to $10^{-10}$: **20/20** (`a_concentrated`) and **4/4** (`a_binet_tight`) |

## 6. Replay (task item 4)

`sh verify/reproduce.sh` on `scratch/snapshot_slow_drift_v2/`, 17:08:40–17:08:56Z, exit 0, 16.7 s. Log: `scratch/replay_slow_drift_v2.log`.
- Integrity: 30 file digests, exact inventory and 9 unfiled receipt references, before and after.
- Warning-filter self-test: PASS.
- All 10 jobs **MATCH** their logs byte for byte: `continuity`, `algebra`, `controls`, `invariants`, `windows`, `response`, `geometry`, `strips`, `kernel`, `exponents`.
- 62 equation and 16 result destinations: PASS.
- Three passes with shell escape disabled, **0 warnings or box issues**.
- **32 pages, all rendered.** PDF and `build.log` are **byte-identical**: `64e0cdff…ff6b` and `823bbcaa…a2`.
- No `.replay*` residue. The snapshot is 30/30 afterwards.
- Toolchain: Python 3.10.14, SymPy 1.14.0, pdfTeX 1.40.29 (TeX Live 2026), Poppler 26.02.0.

The v2 `verify/` scripts are SymPy-only. That agrees with HANDOFF ("no numerical orbit integration"). My polytrope numerics in §3 supply the numerical side independently.

## 7. Artefacts
- `pins/`: start, end and per-file pins.
- `audit_a/`:
  - `v1_v2_tex.diff`;
  - `a_symbolic.{py,out}`;
  - `a_numeric_v1_harness.{py,out}`, `a_numeric.{py,out}`, `a_numeric_lib.py`;
  - `a_concentrated.{py,out}`;
  - `a_binet_tight.{py,out}`, `a_binet_tight_simplex_chord.out`;
  - `labels_compare.out`, `content_compare.out`, `regex_es6.out`;
  - `build_v1/`, `build_v2/`;
  - `timeline_a.log`.
- `scratch/`: `snapshot_slow_drift_v2/`, `snapshot_slow_drift_v1/`, `replay_slow_drift_v2.log`.
