# Independent Blind Hostile Cross-Model Audit — Frontier C Package 15C (`frontier_c_whole_star_c1_beating_and_kam`)

- **Auditor:** Independent 3rd Model Family (Gemini), strictly blind hostile audit of Codex Frontier C package 15C
- **Target Package (Strictly Read-Only):** `recurrence/frontier_c_whole_star_c1_beating_and_kam/` (23 files; 6 TeX sources, 2,678 lines; 32-page PDF; 14 numbered results; 60 labeled equations)
- **Audit Workspace (Sole Write Location):** `recurrence/independent_audit_frontier_c_whole_star_kam_gemini_20261220/`
- **Overall Verdict:** **PASS (MATHEMATICALLY SOUND MODULO DECLARED PROVISIONAL INPUTS; REPLAY & PACKAGING VERIFIED; ZERO RUNG 7 OVERCLAIMING)**

---

## 1. Executive Summary & Explicit Finding Counts (Blind vs. Final)

All 2,678 lines of `paper/*.tex` (`main.tex`, `extension.tex`, `refined.tex`, `kato.tex`, `resonance.tex`, `gradient.tex`) were audited line-by-line during strictly blind Phase A (coordinator full pass + 3 parallel read-only blind hostile subagents + 3 independent single-threaded blind Python symbolic/numerical scripts) and frozen in `blind/BLIND_VERDICTS.md` (`hashes/BLIND_FREEZE_SHA256.txt`) **before** any non-TeX file was opened.

### Severity Taxonomy
- **F (Fatal):** Statement false, counterexample exists, or main proof irreparably broken.
- **SG (Serious Gap):** Major missing non-trivial proof obligation or unjustified crucial step.
- **LRG (Locally Repairable Gap):** Localized logical gap or missing edge case requiring a mathematical repair.
- **FS (Formal / Self-Containment / Framing Slip):** Minor formal precision, measurability, cross-reference, or implicit parameter-constraint slip whose mathematical truth already follows from the stated setup.
- **ES (Editorial Slip):** Purely typographical, notational, unused macro, or minor prose-compression issue with zero mathematical defect.

### Blind vs. Final Counts

| Category | Phase A (Frozen Blind) | Phase B (Unblinded Final) | Delta (Final − Blind) |
|---|---:|---:|---:|
| **F** (Fatal) | **0** | **0** | `0` |
| **SG** (Serious Gap) | **0** | **0** | `0` |
| **LRG** (Locally Repairable Gap) | **0** | **0** | `0` |
| **FS** (Formal / Self-Containment Slip) | **3** | **3** | `0` |
| **ES** (Editorial Slip) | **8** | **8** | `0` |

**Scope & Provisional Inputs Boundary:** All internal derivations in 15C are sound modulo the explicitly declared provisional local analytic inputs (`\cite{ten,eleven,thirteen}` — 10B, 11A, 13B, plus Pfaffelmoser `\cite{pf}`, pinned in `verify/INPUTS.sha256`). Every interface condition and compatibility hypothesis for those imports was checked internally; independent verification of the predecessor drafts themselves is outside this audit's scope.

**Rung 7 / Contract Compliance:** **ZERO overclaiming.** Every layer of the package (`paper/main.tex` Abstract, Section 7 closing, Section 10 closing, Section 11 "The seven checks"; `STATUS.md`; `HANDOFF.md`; `milestone.json`; `verify/AUDIT.md`) explicitly states that the clock is finite per launch, the common box holds only through $T_\delta$, the cycle count diverges only across launches, no open-set convergence theorem is proved, and **C-NEG and Rung 7 remain open**.

---

## 2. Full Result-by-Result Verification Table (All 14 Numbered Results & 60 Labeled Equations)

| # | Label | Page | Result | File | Labeled Eqs Covered | Blind Verdict | Final Verdict | Detailed Verification Summary |
|---:|---|---:|---|---|---|---|---|---|
| 1 | `ext:clock` | 2 | Theorem: Two moving quadrupoles ($m = 701/100$) | `extension.tex` | `2.1`–`2.9`, `5.1`–`5.2` | **SOUND** *(provisional on `\cite{ten,eleven,thirteen,pf}`; FS-1, ES-1, ES-3)* | **SOUND** *(unchanged)* | Small divisors `ext:div` verified analytically & numerically over $0<|p|\le 1130$; transverse reduction (`S(1+\varepsilon^2 S)^4 \le C\varepsilon^{-32}`, `208/4=52`), launch `ext:initial`, stopping times, Casimir/energy budget ($\delta^{(k-1)/(k+1)}$), smoothed block induction, `ext:full`, characteristic work bound (`8 - m = 99/100`), and rigid-fit lower bound (`\mathcal M_i, \mathcal F`, translations/rotations) all verified. |
| 2 | `ext:isolate` | 5 | Proposition: Isolation of the original tail | `extension.tex` | `3.1`–`3.5` | **SOUND** *(ES-2, ES-4)* | **SOUND** *(unchanged)* | Fixed iteration $C_0\dots C_7$: support $(2^7-1)P_* = 127P_* < 0.013(100N)$, gap $> 3.8 L_0 > 2.8 L_0$, order-$\varepsilon^1$ opposite-sign vanishing confirmed (`0.0e+00`), fixed residual $O(\varepsilon^9)$. Rough iteration `ext:iter` ($3+h_*(2-\beta)=8$), `ext:topshell`, $\|Y'\|_{\mathcal L\to H^1_n}\le C'\varepsilon^{1-\beta}$, and $\chi_{cK}$ split all verified. |
| 3 | `ext:tt` | 7 | Lemma: A degree band away from the poles | `extension.tex` | `4.1`–`4.7` | **SOUND** *(ES-5)* | **SOUND** *(unchanged)* | Leading latitude shift sign, pole fixing, $V_t$ commutator, removal of input projection, `ext:radial` ($U_d$ scalings numerically verified), `ext:shift`, quartic sublevel measure $C\gamma^{1/4}$ (exact sharpness verified numerically), `ext:bad` ($\varepsilon^{3/80}$), spherical Laplacian identity (`sympy` exact `0`), $D_{\rm dil}$ IBP + boundary terms, and `ext:good` ($147/1000, 449/1000, 1/10 > 3/80$) all verified. |
| 4 | `ext:mean` | 9 | Proposition: A bound on short phase averages | `extension.tex` | `4.8`–`4.9` | **SOUND** | **SOUND** *(unchanged)* | All three regimes verified in exact rationals: $x_B < \varepsilon^{1/1000}$ ($22/1000$), outside-cap ($3/160 - 3/1000 = 63/4000$), and inside-cap pole-fixing derivative ($1/20 - 2/1000 = 48/1000$). |
| 5 | `ext:graphfull` | 10 | Theorem: Full transverse graph at the new accuracy | `extension.tex` | (uses `2.6`–`2.8`, `3.1`, `4.8`) | **SOUND** | **SOUND** *(unchanged)* | Sign of $D_\nu Z_{\rm g}$ (`sympy` exact `0`), commutator $[S_0+L+A, Z_{\rm g}]$ ($\varepsilon^2 K = c_*'\varepsilon^{1/500}\ll 1$), exponents $7.01175$ and $7.021 > 7.01$, moving metric $M=1-C_{\rm g}^2$ (matrix identity verified to `6.32e-14`), and $Y$ absorption ($\varepsilon^{-23}\cdot\varepsilon^{52}$) all verified. |
| 6 | `res:refined` | 14 | Lemma: The error after two more angular derivatives | `refined.tex` | `6.1`–`6.4` | **SOUND** *(ES-1, ES-6)* | **SOUND** *(unchanged)* | 8 fixed steps ($255P_* < 0.026(100N)$, $O(\varepsilon^{10})$), $u=2$ shift, 4th-order `res:four`, $\|C\|_{\mathcal L\to H^2_n}\le C'\varepsilon^{-\beta}$, $\|CX_{\rm tail}\|+\|X_{\rm tail}C\|\le C'\varepsilon^{4+3\beta}$, `res:pen` ($4+4\beta, 7+2\beta, 8+\beta \ge 4+3\beta$), and final tail split verified across $m\in(7,10)$. |
| 7 | `kato:clock` | 15 | Theorem: An interval of exponents ($7 < m < 10$) | `kato.tex` | `7.1`, `7.19`–`7.20` | **SOUND** *(provisional on `\cite{ten,eleven,thirteen,pf}`)* | **SOUND** *(unchanged)* | $F=\varepsilon^N+\varepsilon^{49}Y$ ($198/4=49.5>49$), low-low double IBP ($3+4\beta=11-4\omega>m$), high-high & high-low opposite-sign cap discard, noncommutative moving-metric difference (`sympy` exact `0` & matrix test `6.32e-14`), $Y$ absorption ($\varepsilon^{-28}\cdot\varepsilon^{49}$), and physical lift ($\xi/2-18b$, $-(18d_1+10)b$, $10-m>0$) verified across $m\in(7,10)$. |
| 8 | `kato:free` | 16 | Lemma: Time smoothing of the stellar factors | `kato.tex` | `7.2`–`7.7` | **SOUND** *(FS-2)* | **SOUND** *(unchanged)* | 3-zone pushforward density of $W(z)d\mu\,dz/2$, $G_l$ diagonal $O(l^{-3}\log(2l))$, latitude mean-square trace bound $M(z)\le C W(z)\|g\|_{L^2}\|g\|_{H^1}$ (proved & numerically confirmed max ratio `1.7615`), `kato:bessel`, Plancherel cancellation of $W$ and $|u|$, overlap count `kato:group`, and all 3 maps (`all`, `band`, `mid`) verified. |
| 9 | `kato:descent` | 19 | Lemma: From low input to high output | `kato.tex` | `7.8`–`7.15` | **SOUND** | **SOUND** *(unchanged)* | Dyadic bisection time-ordering `kato:ret` (exact decomposition verified numerically, `err=0.00e+00`), `kato:source` ($|p|>M/4$, $(1+\varepsilon L')/M\le C\varepsilon^\omega$), finite descent $n_*=\lceil 6/p_*\rceil$, and $(n_*-1/2)a'>5$ verified for both $a'=p_*$ and $a'=\kappa$. |
| 10 | `kato:actual` | 20 | Lemma: High orders of the actual solution | `kato.tex` | `7.16`–`7.18` | **SOUND** | **SOUND** *(unchanged)* | Exact rational sweep across $m\in(7,10)$ confirms $\xi_*, \psi_{\rm M}, \xi_{\rm R}$, $\rho_{\rm band}(\kappa)=\rho_*$, $\rho_*+\xi_{\rm R}=42\omega>0$, $\rho_*+\psi_{\rm M}-\xi_{\rm R}=2p_*+\omega>0$, and $\rho_*-\xi_{\rm R}=(m-6+p_*+6\omega)/2>0$. |
| 11 | `res:th` | 24 | Theorem: The equatorial label threshold ($\gamma = 1/4$) | `resonance.tex` | `8.1`–`8.2` | **SOUND** *(FS-3)* | **SOUND** *(unchanged)* | Compactness of $B_1, B_2$, `res:normal` up to both poles, sharp $\gamma=1/4$ pushforward integral & $I_\rho/\rho$ divergence (confirmed numerically), single sectoral harmonic $Y_{|c|}^c$, $Q$-projection error $O(\rho_j)\ll j^{-2}I_{\rho_j}^{1/2}$, and 4-partner ($T, T^*, \bar T, \bar T^*$) orthogonality via $a\ne -b', p\ne 0$ (confirmed numerically) all verified. |
| 12 | `g:cusp` | 26 | Corollary: A non-Dini launch with the same contrast | `gradient.tex` | (uses `5.1`, `5.2`) | **SOUND** | **SOUND** *(unchanged)* | $C^1$ norm $O(\delta)$, exact azimuth average $-Q_0(\omega)/2$ (verified to `2.22e-16`), Casimir/energy error $O(\delta)$ absorbed into $O(\sqrt{h_{\rm launch}})$, strict concavity of $1/\log(\mathrm e+1/s)$ (`sympy`), and $C^{1,\alpha}$ finite-time persistence verified. |
| 13 | `g:cost` | 27 | Theorem: A slow change of quadrupole strength | `gradient.tex` | `10.1`–`10.9` | **SOUND** *(ES-7, ES-8)* | **SOUND** *(unchanged)* | Canonical chart $(\theta,I,q,p)$, reversal symmetry, weak Vlasov equation `g:weak` (all signs verified), 3D $L^6\to L^1_{\rm chart}$ bound `g:err`, oscillatory pairing `g:osc` across simple central crossings, odd fiber test `g:odd`/`g:proj` ($\int\{b,K\}_a dy = \alpha\operatorname{div}X$ verified to `6.66e-16`), even fiber test ($\int b\,dy=\chi W$ to `7.38e-7`, reversal cancellation to `1.02e-16`), `g:even`, $\tau$-IBP (`sympy` exact `0`), and absorption of $\eta e_h = o(\eta)$ all verified. |
| 14 | `g:apply` | 30 | Corollary: Radial-band lower bound on actual trains | `gradient.tex` | (uses `5.2`, `10.1`–`10.2`) | **SOUND** *(FS-1)* | **SOUND** *(unchanged)* | $V=\mathcal R B/\varepsilon$, radial harmonic Hessian $C(1+|\log r|)$, Sobolev+CZ $e_h\le C\varepsilon^{241}+h\log(2/h)$, nonzero central log for both $v_1, v_2$ via diagonal comparison and outer mass fraction, uniform cross term across beat periods, and $\eta=o(\varepsilon^{241}) \implies c\delta\varepsilon^{-241}$ verified. |

*(All 60 labeled equations `2.1`–`2.9`, `3.1`–`3.5`, `4.1`–`4.9`, `5.1`–`5.2`, `6.1`–`6.4`, `7.1`–`7.20`, `8.1`–`8.2`, `10.1`–`10.9` were individually verified and match `verify/build.log` 60/60.)*

---

## 3. Detailed Inventory of Findings (0 F, 0 SG, 0 LRG, 3 FS, 8 ES)

### Formal / Self-Containment Slips (FS: 3)
1. **FS-1 (`paper/extension.tex:808-810` & `paper/gradient.tex:372`):** `gradient.tex:372` asserts that the launch cutoff $h_{\rm launch}=\delta^{a_*}$ is wider than $C_1 h = C_1 \delta^{(1+b)/2}$ in $J$, requiring $a_* < (1+b)/2$. While the circular-orbit cutoff $r_+^2 - r_-^2 < h_{\rm launch}$ in `extension.tex:804-810` already forces $|\nabla \chi_{h_{\rm launch}}| \gtrsim h_{\rm launch}^{-2}$ and hence $a_* < 1/2 < (1+b)/2$ from phase $C^1$ smallness, `extension.tex:808` states only "a fixed power of $h^{-1}$". Explicitly writing $a_* \in (0, 1/2)$ in `extension.tex:810` makes `gradient.tex:372` self-contained.
2. **FS-2 (`paper/kato.tex:115-116` & `paper/extension.tex:78-85`):** The pushforward density argument on $1/4 \le |z| \le 3/4$ using $z$ as coordinate requires $|\partial_z(s_0/\varepsilon^2)| = |-6z\sum_i \lambda_i b_i^2 + O(\varepsilon)| \ge c' > 0$, hence $\sum_i \lambda_i b_i^2 \ge c_0 > 0$ on $D_0$. This positivity holds from `extension.tex:78-84` (and is explicitly recorded as $A_* > c$ in `resonance.tex:71`), but is omitted from the display `\eqref{ext:label}` cited on `kato.tex:115`.
3. **FS-3 (`paper/resonance.tex:31-34`):** The definition of a bounded weak solution $Y(\theta)$ to `\eqref{res:lin}` omits the explicit words "weakly measurable" (equivalent to strong measurability on separable $Q\mathcal L$ by Pettis), leaving measurability of $\theta \mapsto \langle B_1^* h_{a,j}, Y(\theta) h_{b',j}\rangle$ implicit in "solving (8.1) weakly on the phase torus".

### Editorial Slips (ES: 8)
1. **ES-1 (`paper/extension.tex:61`, `paper/refined.tex:12`):** Constant $M_1 = 240$ is declared in `\eqref{ext:param}` and `\eqref{res:params}` while `240` and `242` are written explicitly throughout the text.
2. **ES-2 (`paper/extension.tex:222, 243`):** Bound dummy index $d'$ is reused inside the definition of $|T|_{j,u}$ and as summation index in `\eqref{ext:weak}`.
3. **ES-3 (`paper/extension.tex:127, 956`):** `\eqref{ext:prep}` records $G B_2 = 0$, whereas line 956 invokes oddness of $B_2$ to deduce $\mathcal R B_2 = 0$ (immediate by parity of $[B_1, G B_1]$).
4. **ES-4 (`paper/extension.tex:344-345`):** Bounding $[A^h, C_{\rm f}]$ inside $\|Y'\|_{\mathcal L\to H^1_n}\le C'\varepsilon^{1-\beta}$ relies implicitly on $\|C_{\rm f}\|_{H^s_n\to H^s_n}=O(\varepsilon^2)$ from line 278.
5. **ES-5 (`paper/extension.tex:452, 508, 538-543`):** Secondary exponents $\sqrt d = \varepsilon^{1/2}$, $(B\eta)^{-1}$, and $\eta^{-2}(M'/B)^2$ (all $\ll \varepsilon^{3/80}$) are left unprinted while the three main terms of `\eqref{ext:good}` are printed explicitly.
6. **ES-6 (`paper/refined.tex:122-124`):** Taking adjoints for the reverse orders $Y'_{\rm lo} A_{\rm hi}$ and $C_{\rm f} A_{\rm hi}$ is left implicit (explicitly stated on lines 79 and 121).
7. **ES-7 (`paper/gradient.tex:278-283`):** Applying `\eqref{g:weak}` to $b_1$ writes $h\{b_1, K\}_a$ directly, eliding the trivial $O(h^2 A)$ replacement of $K_h$ by $K$ (already shown on line 262).
8. **ES-8 (`paper/gradient.tex:127`):** Phrasing "its coefficients and their first two slow derivatives are uniformly $C^1_x$" slightly compresses harmonic components $v_{l,m}(\tau,r)Y_l^m(\hat x)$ versus $V$ itself.

*(Non-slip algebraic observation: in `paper/kato.tex:595-605`, the $2\operatorname{Re}(v, C E_C v)$ terms cancel algebraically between $\dot M+(D')^*M+MD'$ and $2\operatorname{Re}(v,(1-C)E_C v)$; bounding both pieces separately as written is valid and slightly conservative.)*

---

## 4. Blind-vs.-Unblinded Diff

- **Severity Count Diff:** `0` changes across all five categories (`F: 0→0`, `SG: 0→0`, `LRG: 0→0`, `FS: 3→3`, `ES: 8→8`).
- **Frozen Phase A Integrity:** `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` passed `7/7 OK` at audit end, proving `blind/BLIND_VERDICTS.md` (`212b10e02f1c6d258e677b2a05dce82ee7d17ac77a5c1db0258950fe55437635`) and all blind Python scripts/logs were never modified after Phase A freeze.
- **What Phase B Unblinding Confirmed (Zero New Defects):**
  1. **Metadata & Framing (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`):** Page citations in `STATUS.md` match `verify/build.log` 1-for-1; `milestone.json` is explicitly `"unfiled": true` with `"review": {"status": "pending"}` and binds 21/21 non-self local hashes; `PACKAGE.sha256` binds 22/22 non-self local hashes; `verify/INPUTS.sha256` pins 29/29 read-only sibling inputs; zero Rung 7 overclaiming anywhere.
  2. **Package Diagnostics (`verify/beat_checks.py`, `kato_checks.py`, `radial_checks.py`):** Audited line-by-line; all failing controls are genuine, non-rigged stress tests (doubled support, $\beta=2$, unaveraged order, colliding/zero speeds, reversed Riccati/metric signs, wrong $TT^*$ shift sign, flat primitive, 6 medium descents, $m=10$, missing second threshold/primitive/refined graph above $m=9$, input cancellation, omitted source, zero shear width, unpaired Fourier terms, omitted dyadic leaves, corrupted resonance sign, linear turn exponent, lost fiber tail, symmetric time-pairing control, $\gamma=1/8$ strip control, constant-strength control).
  3. **Complementary Coverage by Blind Python Suite:** Our blind scripts (`blind/blind_symbolic_audit.py`, `blind/blind_numerical_audit.py`, `blind/blind_mechanism_tests.py`) additionally tested analytical mechanisms not numerically modeled in `verify/*_checks.py` — including the sphere latitude trace inequality $M(z)\le C W(z)\|g\|_{L^2}\|g\|_{H^1}$ (max observed ratio `1.7615`), truncated turning-point kernel $U_d$ scalings `ext:radial`, quartic sublevel sharpness $C\gamma^{1/4}$, `ext:div` small divisors over $0<|p|\le 1130$, exact order-$\varepsilon^1$ opposite-sign vanishing (`0.0e+00`), exact azimuth average $-Q_0(\omega)/2$ (`err=2.22e-16`), and 4-partner resonance orthogonality — all passing 100%.

---

## 5. Isolated Replay Verification (`logs/isolated_replay.log`)

The target package and all 29 pinned read-only sibling inputs from `verify/INPUTS.sha256` were staged via regular file copies (zero symlinks) into `replay/`, preserving exact relative paths (`replay/frontier_c_whole_star_c1_beating_and_kam/` and `replay/<sibling>/...`), with `TMPDIR` strictly inside the audit directory and single-threaded env vars (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`).

- **Command:** `sh verify/reproduce.sh --with-inputs` (exit code `0`, duration `14s`):
  - `PASS closed inventory of 22 hashes, pending local evidence and 29 input hashes with verbatim contract` (before and after rebuilds)
  - `PASS beat_checks and failing controls` (stdout byte-identical to `verify/beat_checks.log`, empty stderr)
  - `PASS kato_checks and failing controls` (stdout byte-identical to `verify/kato_checks.log`, empty stderr)
  - `PASS radial_checks and failing controls` (stdout byte-identical to `verify/radial_checks.log`, empty stderr)
  - `PASS rebuild one PDF and build record byte-identical` (32 pages, `612 x 792 pts`, stable aux, 0 warnings/bad boxes/missing glyphs)
  - `PASS rebuild two PDF and build record byte-identical`
  - `PASS serial offline replay. No independent mathematical review claimed.`
- **Independent Standalone `verify/build.sh` + `cmp` Verification:**
  - Fresh 3-pass pdfLaTeX build in `replay/frontier_c_whole_star_c1_beating_and_kam/.build/` produced `TeX warning grep count = 0`.
  - `cmp` against the read-only target `paper/main.pdf`: **100% byte-identical** (`exit 0`).
  - SHA-256 (rebuilt & target `paper/main.pdf`): `bb249739347f90b52f5470b92cdaaba22777ca51be5e5cd1700911df5328abe5`.

---

## 6. UTC Timeline

| UTC Timestamp | Audit Phase / Milestone |
|---|---|
| `2026-12-20T17:46:55Z` | Step 1: Pinned START SHA-256 (`hashes/START_SHA256.txt`) and stat (`hashes/START_STAT.txt`) for all 23 target files; listed `paper/*.tex` only (2,678 lines across 6 files). |
| `2026-12-20T17:47Z`–`18:43Z` | Step 2: Phase A strictly blind line-by-line read of all 6 `paper/*.tex` files by coordinator + 3 parallel read-only blind subagents. Subagent 1 (`extension.tex`) reported at `18:42:22Z`; Subagent 2 (`refined.tex` + `kato.tex`) reported at `18:43:41Z`. |
| `2026-12-20T18:46:18Z`–`18:48:01Z` | Step 3: Executed fresh single-threaded blind Python verification suite (`blind_symbolic_audit.py`, `blind_numerical_audit.py`, `blind_mechanism_tests.py`); all symbolic and numerical checks passed cleanly (`18:48:01Z`). |
| `2026-12-20T18:51:58Z` | Step 2 completed: Subagent 3 (`resonance.tex` + `gradient.tex` + `main.tex`) reported back. |
| `2026-12-20T18:53:15Z` | Step 4: Froze `blind/BLIND_VERDICTS.md` (`212b10e0...`) and pinned all 7 Phase A files into `hashes/BLIND_FREEZE_SHA256.txt` prior to unblinding. |
| `2026-12-20T18:53Z`–`18:57Z` | Step 5: Phase B unblinded audit of `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, `verify/AUDIT.md`, `verify/reproduce.sh`, `verify/build.sh`, `verify/replay.py`, and all `verify/*_checks.{py,log}` and `verify/build.log`. |
| `2026-12-20T18:57:27Z`–`18:57:40Z` | Step 6: Staged target + 29 read-only sibling inputs into isolated `replay/` and ran `sh verify/reproduce.sh --with-inputs` + standalone `verify/build.sh` + `cmp` against read-only target `paper/main.pdf` (all PASS, 0 TeX warnings, byte-identical PDF). |
| `2026-12-20T18:57:57Z` | Step 7: Pinned END SHA-256 (`hashes/END_SHA256.txt`) and stat (`hashes/END_STAT.txt`) for all 23 target files; confirmed `START == END` byte-for-byte via `cmp` and verified `BLIND_FREEZE_SHA256.txt` (`7/7 OK`). |

---

## 7. Hash Invariance & Isolation Proof

### Isolation Attestation
- **ZERO** git commands executed anywhere in this session.
- **ZERO** writes to `/tmp`, target directory, sibling directories, registries, or shared handoffs (`TMPDIR` set inside audit directory; scripts written via `write_file`; no shell here-docs).
- All audit outputs confined strictly to `recurrence/independent_audit_frontier_c_whole_star_kam_gemini_20261220/`.

### Target File Invariance (`23 / 23` Files, Content + Metadata)

| Snapshot File | SHA-256 Digest | `cmp` Verification |
|---|---|---|
| `hashes/START_SHA256.txt` | `f020e39a3ef8f5648a5cfc34980ccc87187ecb0f63c87711e82352f42ff4b2b7` | `cmp START_SHA256.txt END_SHA256.txt` -> **IDENTICAL (exit 0)** |
| `hashes/END_SHA256.txt` | `f020e39a3ef8f5648a5cfc34980ccc87187ecb0f63c87711e82352f42ff4b2b7` | **23/23 target file SHA-256 digests unchanged** |
| `hashes/START_STAT.txt` | `5824e9dd826f8f7965a5ebc5c809bf2d302d878bc89bc0e83abccb7eab10dea3` | `cmp START_STAT.txt END_STAT.txt` -> **IDENTICAL (exit 0)** |
| `hashes/END_STAT.txt` | `5824e9dd826f8f7965a5ebc5c809bf2d302d878bc89bc0e83abccb7eab10dea3` | **23/23 target file `(size, mtime_ns, mode)` tuples unchanged** |

### Frozen Phase A Verification (`hashes/BLIND_FREEZE_SHA256.txt`)
All 7 frozen Phase A artifacts verified `OK` by `shasum -a 256 -c` at `2026-12-20T18:57:57Z`:
- `212b10e02f1c6d258e677b2a05dce82ee7d17ac77a5c1db0258950fe55437635  blind/BLIND_VERDICTS.md`
- `297648fdf4f1bbb15071c3028ed81b96fc999d7abefc885ada2e588648406bd0  blind/blind_symbolic_audit.py`
- `b3b8334330b1fdc6037a5c8b56fc500e35ea48e60faafbfb67258d4ec4abe32e  blind/blind_numerical_audit.py`
- `64e326b32e9046b40829898760227d7f35f2de087b72e528f4ee6fc183ddff43  blind/blind_mechanism_tests.py`
- `bacff95ae7c76a2f8c8fa74ec531686b4104bc6b7e3a2cf5f1dfe06cae0ce209  logs/blind_symbolic_audit.log`
- `b5336bffac7cda503edcf4ea8baf20ae85bcb56a21ff8f44ea9b2d90d6620048  logs/blind_numerical_audit.log`
- `959a48c390134a5dbd5cd51004a12ddadeb1f6ad05ce34b253f47e0c9c814399  logs/blind_mechanism_tests.log`
